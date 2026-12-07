"""Common M2 solver and independent semantic acceptance, promoted from M7."""

from __future__ import annotations


from copy import deepcopy
from dataclasses import dataclass, replace
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
from time import perf_counter
from typing import Any, Callable, Mapping
import uuid

from dotenv import load_dotenv

from experiment.shared.userlib import eval_wmx3_pipeline as shared_wmx3_pipeline
from experiment.shared.userlib import llm_connection
from experiment.shared.userlib import llm_api as model_adapter
from experiment.shared.userlib.llm_connection import ModelConnection
from .execution_events import (
    EXECUTION_EVENT_FILE,
    ExecutionEventStore,
    harness_provider_failure,
    load_execution_events,
    merge_metrics,
    summarize_harness_events,
)
from .policy import DOC_PATHS
from experiment.shared.userlib.vector_search_bridge import (
    DEFAULT_DATABASE_PATH,
    VectorSearchBridge,
    VectorSearcherFactory,
    create_vector_search_bridge,
)
from .wmx3_bridge import CORRECTABLE_WMX3_ERRORS, Wmx3SubmitBridge


M2_ROOT = Path(__file__).resolve().parents[2]
PROJECT_ROOT = next(
    root for root in Path(__file__).resolve().parents
    if (root / "eval_test.py").is_file() and (root / "experiment/shared").is_dir()
)
M2_HARNESS_ROOT = PROJECT_ROOT / "experiment/shared/deepseek_harness/harness_agent"
M2_SDK_SOURCE = M2_HARNESS_ROOT / "python" / "sdk" / "src"
M2_RUNTIME_ENTRY = (
    M2_HARNESS_ROOT
    / "packages"
    / "examples"
    / "jsonrpc-demo"
    / "src"
    / "packaged-bin.ts"
)
if str(M2_SDK_SOURCE) not in sys.path:
    sys.path.insert(0, str(M2_SDK_SOURCE))

from deepseek_harness import DeepSeekHarness  # noqa: E402


SendCode = Callable[..., tuple[dict[str, Any], str]]
HarnessFactory = Callable[..., Any]
WORKSPACE_PROTOCOL_VERSION = 2
TEMPLATE_SNAPSHOT_NAME = "ProgramTemplate.cpp"
PROGRAM_NAME = "Program.cpp"
METHOD_VERSION = "m2-semantic-v3-step-budget-20261116"


@dataclass(frozen=True, slots=True)
class HarnessExperimentSpec:
    agent_name: str
    experiment_label: str
    script_dir: Path
    doc_root: Path
    template_path: Path
    prompt_path: Path
    config_path: Path
    cordis_path: Path
    default_output_dir: Path
    model_name: str
    model_provider: str = "deepseek"
    generation_config_path: Path | None = None
    extra_fingerprint_paths: tuple[Path, ...] = ()
    semantic_review_root: Path | None = None
    semantic_review_config_path: Path | None = None
    semantic_review_prompt_path: Path | None = None

    @property
    def llm_name(self) -> str:
        return (
            f"{llm_connection.output_label(self.model_name, self.model_provider)}"
            f"-{self.experiment_label}"
        )


@dataclass(frozen=True, slots=True)
class HarnessSettings:
    max_tool_rounds_per_candidate: int
    max_correction_attempts: int | None
    context_window_tokens: int
    context_compaction_ratio: float
    context_retain_ratio: float
    main_model_max_tokens: int
    compaction_max_tokens: int

    @classmethod
    def load(cls, path: Path, *, agent_name: str | None = None) -> "HarnessSettings":
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError(f"M2 config must be an object: {path}")

        def integer(name: str, minimum: int = 1) -> int:
            value = payload.get(name)
            if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
                raise ValueError(f"{name} must be an integer >= {minimum}: {path}")
            return value

        def ratio(name: str) -> float:
            value = payload.get(name)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{name} must be numeric: {path}")
            result = float(value)
            if not 0 < result < 1:
                raise ValueError(f"{name} must be between 0 and 1: {path}")
            return result

        correction_limit = integer("max_correction_attempts", 0)
        overrides = payload.get("max_correction_attempts_by_agent", {})
        if not isinstance(overrides, dict) or any(
            not isinstance(key, str) or (value is not None and (type(value) is not int or value < 0))
            for key, value in overrides.items()
        ):
            raise ValueError("max_correction_attempts_by_agent must map agent names to null or nonnegative integers")
        if agent_name in overrides:
            correction_limit = overrides[agent_name]
        return cls(
            max_tool_rounds_per_candidate=integer("max_tool_rounds_per_candidate"),
            max_correction_attempts=correction_limit,
            context_window_tokens=integer("context_window_tokens"),
            context_compaction_ratio=ratio("context_compaction_ratio"),
            context_retain_ratio=ratio("context_retain_ratio"),
            main_model_max_tokens=integer("main_model_max_tokens"),
            compaction_max_tokens=integer("compaction_max_tokens"),
        )

    @property
    def max_submissions(self) -> int | None:
        return None if self.max_correction_attempts is None else self.max_correction_attempts + 1


@dataclass
class PreparedHarnessTask:
    spec: HarnessExperimentSpec
    settings: HarnessSettings
    task_id: int
    task_dir: Path
    template_snapshot_path: Path
    instruction: str
    difficulty: int | None
    template: str
    system_prompt: str
    task_prompt: str
    provider: str
    runtime_model: str
    event_store: ExecutionEventStore
    result: dict[str, Any]
    generated_code: str | None = None
    submitted_sha256: str | None = None
    llm_time: float = 0.0
    continuing: bool = False
    existing_session_id: str | None = None
    previous_model_calls: int = 0
    turn_step_limit: int | None = None
    prior_wmx3_attempts: list[dict[str, Any]] | None = None
    prior_llm_time: float = 0.0
    model_connection: ModelConnection | None = None


@dataclass(frozen=True, slots=True)
class _ContinuationState:
    session_id: str
    session_log: Path
    previous_model_calls: int
    remaining_steps: int
    prior_wmx3_attempts: tuple[dict[str, Any], ...]
    prior_metrics: Mapping[str, int]
    prior_finish_reasons: tuple[str, ...]
    prior_llm_time: float
    fingerprint_changes: Mapping[str, Mapping[str, str | None]]
    source_workspace_protocol_version: int
    migration_required: bool
    publish_template_snapshot: bool
    preseed_program: bool
    expected_program_sha256: str
    successful_mutation_count: int


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _load_template(path: Path) -> tuple[bytes, str]:
    try:
        raw = path.read_bytes()
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"WMX3 template not found: {path}") from exc
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ValueError(f"WMX3 template is not valid UTF-8: {path}") from exc
    if not text.strip():
        raise ValueError(f"WMX3 template is empty: {path}")
    return raw, text


def _atomic_write_bytes(
    path: Path,
    raw: bytes,
    *,
    replace_existing: bool = True,
) -> None:
    """Durably publish one exact byte sequence through an atomic rename."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(f".{target.name}.{uuid.uuid4().hex}.tmp")
    descriptor: int | None = None
    try:
        descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        view = memoryview(raw)
        written = 0
        while written < len(view):
            chunk = os.write(descriptor, view[written:])
            if chunk < 1:
                raise OSError("atomic workspace publication made no write progress")
            written += chunk
        os.fsync(descriptor)
        os.close(descriptor)
        descriptor = None
        if replace_existing:
            os.replace(temporary, target)
        else:
            os.link(temporary, target)
            temporary.unlink()
        directory = os.open(target.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    except Exception:
        if descriptor is not None:
            os.close(descriptor)
        try:
            temporary.unlink()
        except FileNotFoundError:
            pass
        raise


def _regular_file_bytes(path: Path, label: str) -> bytes:
    target = Path(path)
    if target.is_symlink():
        raise ValueError(f"M2 continuation {label} must not be a symbolic link")
    if not target.is_file():
        raise ValueError(f"M2 continuation {label} is not a regular file")
    return target.read_bytes()


def _load_nonempty(path: Path, label: str) -> str:
    try:
        value = path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"{label} not found: {path}") from exc
    if not value.strip():
        raise ValueError(f"{label} is empty: {path}")
    return value


def _task_prompt(instruction: str) -> str:
    docs = "\n".join(f"- {path}" for path in DOC_PATHS)
    return (
        f"Task:\n{instruction.strip()}\n\n"
        "Workspace policy:\n"
        "Program.cpp has already been initialized from the "
        "starter template, but its contents may be replaced or edited freely. "
        "ProgramTemplate.cpp is an optional read-only reference. Write/Edit may "
        "target only Program.cpp. Documentation search through grep or vector_search "
        "and source reads are optional.\n\n"
        "Completion policy:\n"
        "After Program.cpp is ready, call the native wmx3_submit tool. Its result "
        "is the authoritative WMX3 build/run result and it submits the exact current "
        "disk bytes. Repair a repairable failure inside this same Harness Turn and "
        "call wmx3_submit again.\n\n"
        "Optional searchable documentation: use vector_search, or grep with one of "
        "these paths (grep.path is required):\n"
        f"{docs}"
    )


def _continuation_prompt(
    previous_steps: int,
    total_steps: int,
    *,
    template_snapshot_migrated: bool,
    program_preseeded: bool,
) -> str:
    remaining = total_steps - previous_steps
    migration_note = ""
    if program_preseeded:
        migration_note = (
            " This legacy workspace had no Program.cpp and it has now been "
            "initialized to the task-local template state; no earlier model code "
            "was recovered."
        )
    elif template_snapshot_migrated:
        migration_note = (
            " ProgramTemplate.cpp was added as the read-only baseline while the "
            "existing Program.cpp was preserved."
        )
    return (
        "Continue the same unfinished task from the complete persistent Session "
        "history above. Do not restart the task or repeat retrieval that is already "
        "sufficient. Program.cpp may be replaced or edited freely; the task-local "
        "ProgramTemplate.cpp is only an optional read-only reference. Continue with the "
        "registered tools, and finish only through wmx3_submit. If an earlier "
        "wmx3_submit returned a repairable failure, inspect and repair Program.cpp "
        f"as needed before trying again.{migration_note} "
        f"The Session has used {previous_steps} of {total_steps} total model Steps; "
        f"this continuation permits at most {remaining} additional Steps."
    )


def _load_session_records(task_dir: Path) -> tuple[Path, list[dict[str, Any]]]:
    session_root = task_dir / "harness_sessions"
    paths = sorted(session_root.rglob("session.jsonl")) if session_root.is_dir() else []
    if len(paths) != 1:
        raise ValueError(
            "M2 continuation requires exactly one persisted Harness session; "
            f"found {len(paths)} in {session_root}"
        )
    path = paths[0]
    records: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            raise ValueError(
                f"Harness session contains a blank line at {line_number}: {path}"
            )
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"Harness session contains invalid JSON at line {line_number}: {path}"
            ) from exc
        if not isinstance(record, dict):
            raise ValueError(
                f"Harness session record {line_number} is not an object: {path}"
            )
        records.append(record)
    if not records or records[0].get("type") != "session":
        raise ValueError(f"Harness session header is missing: {path}")
    prior_seq: int | None = None
    for record in records[1:]:
        seq = record.get("seq")
        if isinstance(seq, bool) or not isinstance(seq, int):
            raise ValueError(f"Harness session event has no integer seq: {path}")
        if prior_seq is not None and seq != prior_seq + 1:
            raise ValueError(f"Harness session event sequence is not contiguous: {path}")
        prior_seq = seq
    return path, records


def _event_data(event: Mapping[str, Any]) -> Mapping[str, Any]:
    data = event.get("data")
    return data if isinstance(data, Mapping) else {}


def _assistant_tool_calls(event: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    if event.get("type") != "assistant/message":
        return []
    message = _event_data(event).get("message")
    if not isinstance(message, Mapping):
        return []
    content = message.get("content")
    if not isinstance(content, list):
        return []
    return [
        block
        for block in content
        if isinstance(block, Mapping) and block.get("type") == "tool-call"
    ]


def _tool_arguments(block: Mapping[str, Any]) -> Mapping[str, Any]:
    value = block.get("arguments")
    if isinstance(value, Mapping):
        return value
    if not isinstance(value, str):
        raise ValueError("M2 continuation found a Tool Call without arguments")
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError as exc:
        raise ValueError(
            "M2 continuation found a Tool Call with invalid JSON arguments"
        ) from exc
    if not isinstance(parsed, Mapping):
        raise ValueError("M2 continuation Tool Call arguments are not an object")
    return parsed


def _tool_result(event: Mapping[str, Any]) -> tuple[str, bool, str] | None:
    """Project one persisted Tool Result into call ID, success, and visible text."""
    if event.get("type") != "tool/result":
        return None
    data = _event_data(event)
    direct_id = data.get("callId")
    direct_error = data.get("isError")
    message = data.get("message")
    if not isinstance(message, Mapping):
        if isinstance(direct_id, str) and isinstance(direct_error, bool):
            return direct_id, not direct_error, ""
        return None
    source = message.get("source")
    call_id = source.get("callId") if isinstance(source, Mapping) else direct_id
    if not isinstance(call_id, str) or not call_id:
        return None
    content = message.get("content")
    if not isinstance(content, list):
        return None
    result_blocks = [
        block
        for block in content
        if isinstance(block, Mapping)
        and block.get("type") == "tool-result"
        and block.get("toolCallId") == call_id
    ]
    if len(result_blocks) != 1:
        return None
    result_block = result_blocks[0]
    is_error = result_block.get("isError")
    if not isinstance(is_error, bool):
        return None
    rendered: list[str] = []
    inner = result_block.get("content")
    if isinstance(inner, list):
        for block in inner:
            if isinstance(block, Mapping) and block.get("type") == "text":
                text = block.get("text")
                if isinstance(text, str):
                    rendered.append(text)
    return call_id, not is_error, "".join(rendered)


def _replay_program_mutations(
    session_records: list[dict[str, Any]],
    template: str,
    *,
    on_mutation: Callable[[str, str], None] | None = None,
) -> tuple[str, int]:
    """Replay successful native mutations to derive the expected workspace SHA."""
    calls: dict[str, Mapping[str, Any]] = {}
    current = template
    successful_mutations = 0
    completed_results: set[str] = set()
    for event in session_records[1:]:
        for block in _assistant_tool_calls(event):
            call_id = block.get("id")
            if not isinstance(call_id, str) or not call_id:
                raise ValueError("M2 continuation found a Tool Call without an ID")
            if call_id in calls:
                raise ValueError(
                    f"M2 continuation found duplicate Tool Call ID {call_id!r}"
                )
            calls[call_id] = block

        projected = _tool_result(event)
        if projected is None:
            continue
        call_id, succeeded, rendered = projected
        if call_id in completed_results:
            raise ValueError(
                f"M2 continuation found duplicate Tool Result ID {call_id!r}"
            )
        completed_results.add(call_id)
        if not succeeded:
            continue
        call = calls.get(call_id)
        if call is None:
            raise ValueError(
                f"M2 continuation found a successful Tool Result without Call {call_id!r}"
            )
        name = call.get("name")
        if name not in {"write", "edit"}:
            continue
        arguments = _tool_arguments(call)
        if arguments.get("file_path") != PROGRAM_NAME:
            raise ValueError(
                "M2 continuation found a successful source mutation outside Program.cpp"
            )
        if name == "write":
            content = arguments.get("content")
            if not isinstance(content, str):
                raise ValueError(
                    "M2 continuation found a successful Write without source content"
                )
            current = content
        else:
            old_string = arguments.get("old_string")
            new_string = arguments.get("new_string")
            if not isinstance(old_string, str) or not isinstance(new_string, str):
                raise ValueError(
                    "M2 continuation found a successful Edit with invalid strings"
                )
            replace_all = arguments.get("replace_all") is True
            occurrences = current.count(old_string) if old_string else 0
            if occurrences == 0:
                raise ValueError(
                    "M2 continuation cannot replay a successful Edit with no match"
                )
            if not replace_all and occurrences != 1:
                raise ValueError(
                    "M2 continuation cannot replay a non-replace_all Edit uniquely"
                )
            current = current.replace(
                old_string,
                new_string,
                -1 if replace_all else 1,
            )
        derived_sha = _sha256_bytes(current.encode("utf-8"))
        rendered_hashes = re.findall(r"\b[0-9a-f]{64}\b", rendered)
        if rendered_hashes and rendered_hashes[-1] != derived_sha:
            raise ValueError(
                "M2 continuation mutation arguments disagree with its Tool Result SHA"
            )
        if on_mutation is not None:
            on_mutation(derived_sha, current)
        successful_mutations += 1
    return _sha256_bytes(current.encode("utf-8")), successful_mutations


def _matching_source_code(task_dir: Path, digest: str) -> str | None:
    for name in (
        "Program.cpp",
        "snippet_final_failed.cpp",
        "snippet_final_success.cpp",
    ):
        path = task_dir / name
        if not path.is_file() or path.is_symlink():
            continue
        raw = path.read_bytes()
        if _sha256_bytes(raw) != digest:
            continue
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError:
            return None
    return None


def _restore_wmx3_attempts(
    task_dir: Path,
    host_events: list[dict[str, Any]],
) -> tuple[dict[str, Any], ...]:
    starts: dict[str, Mapping[str, Any]] = {}
    results: list[Mapping[str, Any]] = []
    for event in host_events:
        data = _event_data(event)
        if event.get("type") == "wmx3/attempt-start":
            attempt_id = data.get("attempt_id")
            if not isinstance(attempt_id, str) or not attempt_id:
                raise ValueError("M2 continuation found an invalid WMX3 attempt-start")
            if attempt_id in starts:
                raise ValueError(
                    f"M2 continuation found duplicate WMX3 attempt-start {attempt_id!r}"
                )
            starts[attempt_id] = data
        elif event.get("type") == "wmx3/result":
            results.append(data)
    result_ids = [result.get("attempt_id") for result in results]
    if len(result_ids) != len(set(result_ids)):
        raise ValueError("M2 continuation found duplicate WMX3 result IDs")
    if set(starts) != set(result_ids):
        raise ValueError(
            "M2 continuation refuses a task with an ambiguous WMX3 attempt"
        )

    attempts: list[dict[str, Any]] = []
    for expected_index, result in enumerate(results):
        attempt_id = result.get("attempt_id")
        start = starts[str(attempt_id)]
        candidate_index = start.get("candidate_index")
        if (
            candidate_index != expected_index
            or result.get("candidate_index") != expected_index
        ):
            raise ValueError(
                "M2 continuation requires contiguous WMX3 candidate indices"
            )
        digest = start.get("code_sha256")
        if (
            not isinstance(digest, str)
            or len(digest) != 64
            or result.get("code_sha256") != digest
        ):
            raise ValueError("M2 continuation found inconsistent WMX3 code hashes")
        byte_count = start.get("bytes")
        if (
            isinstance(byte_count, bool)
            or not isinstance(byte_count, int)
            or byte_count < 1
        ):
            raise ValueError("M2 continuation found an invalid WMX3 byte count")
        wmx3_run = result.get("wmx3_run")
        codereturn = result.get("codereturn")
        if not isinstance(wmx3_run, Mapping) or not isinstance(codereturn, str):
            raise ValueError("M2 continuation found an incomplete WMX3 result")
        if result.get("ok") is not False:
            raise ValueError("A successful WMX3 task must not be continued")
        error_kind = result.get("error_kind")
        if error_kind not in CORRECTABLE_WMX3_ERRORS:
            raise ValueError(
                "M2 continuation found a non-repairable prior WMX3 failure"
            )
        attempts.append(
            {
                "attempt_id": str(attempt_id),
                "candidate_index": expected_index,
                "code": _matching_source_code(task_dir, digest),
                "code_sha256": digest,
                "bytes": byte_count,
                "ok": False,
                "error_kind": error_kind,
                "wmx3_run": deepcopy(dict(wmx3_run)),
                "codereturn": codereturn,
            }
        )
    return tuple(attempts)


def _progress(spec: HarnessExperimentSpec, task_id: int, stage: str, message: str) -> None:
    try:
        from experiment.shared.userlib.eval_progress import report_progress

        report_progress(
            task_id,
            stage,
            message,
            agent=spec.agent_name,
            model=spec.llm_name,
        )
    except Exception:
        pass


def _runtime_fingerprint(spec: HarnessExperimentSpec) -> dict[str, str]:
    review_root = spec.semantic_review_root or Path(__file__).parent / "semantic_review"
    files = {
        "m2_package_json": M2_HARNESS_ROOT / "package.json",
        "m2_pnpm_lock": M2_HARNESS_ROOT / "pnpm-lock.yaml",
        "m2_runtime_entry": M2_RUNTIME_ENTRY,
        "cordis": spec.cordis_path,
        "cordis_compatible": spec.cordis_path.with_name("cordis_compatible.yml"),
        **model_adapter.source_files(),
        "tool_plugin": spec.cordis_path.parent / "m2_plugin.ts",
        "vector_search_bridge": PROJECT_ROOT / "experiment/shared/userlib" / "vector_search_bridge.py",
        "vector_search_tool": PROJECT_ROOT / "experiment/shared/userlib/vector_search_tool.ts",
        "shared_embedding_client": PROJECT_ROOT / "experiment/shared/userlib" / "embedding_api.py",
        "wmx3_bridge": Path(__file__).with_name("wmx3_bridge.py"),
        "semantic_submit_bridge": Path(__file__).with_name("semantic_wmx3_bridge.py"),
        "execution_engine": Path(__file__),
        "workspace_policy": Path(__file__).with_name("policy.py"),
        "execution_events": Path(__file__).with_name("execution_events.py"),
        "generation_config": spec.generation_config_path or spec.config_path,
        "tool_agent_prompt": spec.prompt_path,
        "template": spec.template_path,
        "knowledge_manifest": (spec.doc_root / "wmx3_kb/grep_docs/_meta/manifest.json"
                               if (spec.doc_root / "wmx3_kb/grep_docs/_meta/manifest.json").is_file()
                               else spec.doc_root / "COPY_MANIFEST.json"),
        "semantic_integration": review_root / "integration.py",
        "semantic_evidence": review_root / "evidence.py",
        "semantic_reader": review_root / "evidence_reader.py",
        "semantic_verifier": review_root / "verifier.py",
        "semantic_model_client": review_root / "model_client.py",
        "semantic_config": spec.semantic_review_config_path or PROJECT_ROOT / "experiment/M3/M3_base/review_config.json",
        "semantic_prompt": spec.semantic_review_prompt_path or PROJECT_ROOT / "experiment/M3/M3_base/prompts/reviewer.txt",
    }
    fingerprint = {name: _sha256_file(path) for name, path in files.items()}
    for index, path in enumerate(spec.extra_fingerprint_paths):
        fingerprint[f"experience_source_{index}"] = _sha256_file(path)
    vector_manifest = DEFAULT_DATABASE_PATH / "build_manifest.json"
    fingerprint["vector_database_manifest"] = (
        _sha256_file(vector_manifest)
        if not vector_manifest.is_symlink() and vector_manifest.is_file()
        else "missing"
    )
    return fingerprint


def _base_result(
    spec: HarnessExperimentSpec,
    settings: HarnessSettings,
    *,
    task_id: int,
    instruction: str,
    difficulty: int | None,
    task_dir: Path,
) -> dict[str, Any]:
    return {
        "task_id": task_id,
        "method_version": METHOD_VERSION,
        "instruction": instruction,
        "difficulty": difficulty,
        "retrieval_method": "deepseek_harness_native_grep_vector_read",
        "retrieval_tools": {
            "grep": "M2 Cordis Grep",
            "vector_search": "M2 Cordis Vector Search",
            "read": "M2 Cordis Read",
            "write": "M2 Cordis Write",
            "edit": "M2 Cordis Edit",
            "wmx3_submit": "M2 Cordis WMX3 Submit",
        },
        "agent_flow": [
            "grep",
            "vector_search",
            "read",
            "write",
            "edit",
            "wmx3_submit",
        ],
        "native_function_calling": True,
        "harness_tool_blocks": True,
        "multiple_tool_calls_per_step": True,
        "max_parallel_tool_calls": 1,
        "parallel_tool_calls": False,
        "generation_enabled": True,
        "generation_output_mode": "harness_tool_workspace",
        "language": "cpp",
        "model_argument": spec.model_name,
        "model_output_name": llm_connection.output_label(
            spec.model_name, spec.model_provider
        ),
        "llm": spec.model_name,
        "output_directory": str(task_dir),
        "execution_event_log": EXECUTION_EVENT_FILE,
        "harness_session_root": "harness_sessions",
        "harness_session_id": None,
        "harness_session_logs": [],
        "harness_finish_reasons": [],
        "harness_provider_failures": [],
        "harness_runtime_fingerprint": _runtime_fingerprint(spec),
        "generated_code": None,
        "submitted_sha256": None,
        "submission_metadata": {},
        "cpp_validation": {"ok": False, "errors": []},
        "send_to_wmx3": False,
        "wmx3_run": None,
        "wmx3_attempts": [],
        "wmx3_attempt_count": 0,
        "code_candidates": 0,
        "code_changes": 0,
        "correction": {
            "mode": "harness_native_write_or_exact_edit",
            "max_attempts": settings.max_correction_attempts,
            "attempts_used": 0,
            "history": [],
        },
        "agent_limits": {
            "max_tool_steps_per_turn": settings.max_tool_rounds_per_candidate,
            "context_window_tokens": settings.context_window_tokens,
            "context_compaction_ratio": settings.context_compaction_ratio,
            "context_retain_ratio": settings.context_retain_ratio,
            "main_model_max_tokens": settings.main_model_max_tokens,
            "compaction_max_tokens": settings.compaction_max_tokens,
        },
        "session_metrics": {
            "event_count": 0,
            "main_model_calls": 0,
            "main_model_input_tokens": 0,
            "main_model_output_tokens": 0,
            "main_model_usage_missing_calls": 0,
            "tool_calls": 0,
            "tool_results": 0,
            "compaction_count": 0,
            "compaction_input_tokens": 0,
            "compaction_output_tokens": 0,
            "compaction_usage_missing_calls": 0,
        },
        "timing": {"llm_total": 0.0},
    }


class M2Experiment:
    def __init__(
        self,
        spec: HarnessExperimentSpec,
        *,
        harness_factory: HarnessFactory = DeepSeekHarness,
        vector_searcher_factory: VectorSearcherFactory | None = None,
        review_client_factory: Callable | None = None,
    ) -> None:
        self.spec = spec
        self.harness_factory = harness_factory
        self.vector_searcher_factory = vector_searcher_factory
        self.review_client_factory = review_client_factory
        self._max_steps_override: int | None = None

    def configure_max_steps(self, max_steps: int | None) -> None:
        """Override the configured cumulative model-Step limit for this run."""
        if max_steps is not None and (
            isinstance(max_steps, bool)
            or not isinstance(max_steps, int)
            or max_steps < 1
        ):
            raise ValueError("max_steps must be an integer >= 1")
        self._max_steps_override = max_steps

    def _load_settings(self) -> HarnessSettings:
        settings = HarnessSettings.load(self.spec.generation_config_path or self.spec.config_path,
                                        agent_name=self.spec.agent_name)
        if self._max_steps_override is None:
            return settings
        return replace(
            settings,
            max_tool_rounds_per_candidate=self._max_steps_override,
        )

    @staticmethod
    def _reset_task_dir(task_dir: Path) -> None:
        if task_dir.is_symlink():
            raise ValueError(f"Refusing to reset symlinked task directory: {task_dir}")
        if task_dir.exists():
            if not task_dir.is_dir():
                raise NotADirectoryError(f"Task output path is not a directory: {task_dir}")
            shutil.rmtree(task_dir)
        task_dir.mkdir(parents=True, exist_ok=True)

    def _task_dir(self, task_id: int) -> Path:
        root = Path(os.getenv("MCCODER_LOG_ROOT", str(self.spec.default_output_dir)))
        return root.expanduser().resolve() / self.spec.llm_name / f"task{int(task_id)}"

    def _continuation_state(
        self,
        *,
        task_id: int,
        instruction: str,
        provider: str,
        runtime_model: str,
        settings: HarnessSettings,
        template_raw: bytes,
        template: str,
    ) -> _ContinuationState:
        task_dir = self._task_dir(task_id)
        if task_dir.is_symlink() or not task_dir.is_dir():
            raise ValueError(f"M2 continuation task directory is unavailable: {task_dir}")
        if (task_dir / "result_final_success.txt").is_file():
            raise ValueError(f"M2 task {task_id} already has a success marker")
        if not (task_dir / "result_final_failed.txt").is_file():
            raise ValueError(f"M2 task {task_id} has no failed terminal marker to continue")

        host_events = load_execution_events(task_dir / EXECUTION_EVENT_FILE)
        start_events = [
            event for event in host_events if event.get("type") == "task/start"
        ]
        if len(start_events) != 1:
            raise ValueError("M2 continuation requires exactly one original task/start")
        start = _event_data(start_events[0])
        expected_instruction_sha = _sha256_bytes(instruction.encode("utf-8"))
        if start.get("task_id") != task_id:
            raise ValueError("M2 continuation task ID does not match the event log")
        if start.get("instruction_sha256") != expected_instruction_sha:
            raise ValueError("M2 continuation instruction does not match the original task")
        if start.get("provider") != provider or start.get("runtime_model") != runtime_model:
            raise ValueError("M2 continuation Provider or model does not match the original task")
        template_sha256 = _sha256_bytes(template_raw)
        if start.get("template_sha256") != template_sha256:
            raise ValueError("M2 continuation template does not match the original task")

        protocol = start.get("workspace_protocol_version", 1)
        if isinstance(protocol, bool) or not isinstance(protocol, int):
            raise ValueError("M2 continuation has an invalid workspace protocol version")
        if protocol not in {1, WORKSPACE_PROTOCOL_VERSION}:
            raise ValueError(
                f"M2 continuation does not support workspace protocol {protocol}"
            )
        migration_events = [
            _event_data(event)
            for event in host_events
            if event.get("type") == "workspace/protocol-migrated"
        ]
        if len(migration_events) > 1:
            raise ValueError("M2 continuation found duplicate workspace migrations")
        migration = migration_events[0] if migration_events else None
        effective_protocol = protocol
        fingerprint_source: Mapping[str, Any] = start
        if migration is not None:
            if (
                protocol != 1
                or migration.get("from_version") != 1
                or migration.get("to_version") != WORKSPACE_PROTOCOL_VERSION
                or migration.get("template_sha256") != template_sha256
            ):
                raise ValueError("M2 continuation found an invalid workspace migration")
            effective_protocol = WORKSPACE_PROTOCOL_VERSION
            fingerprint_source = migration

        old_fingerprint = fingerprint_source.get("runtime_fingerprint")
        if not isinstance(old_fingerprint, Mapping):
            raise ValueError("M2 continuation is missing the original runtime fingerprint")
        current_fingerprint = _runtime_fingerprint(self.spec)
        legacy_stable_fingerprint_keys = (
            "m2_package_json",
            "m2_pnpm_lock",
            "m2_runtime_entry",
            "cordis",
            "template",
            "knowledge_manifest",
        )
        stable_fingerprint_keys = (
            *legacy_stable_fingerprint_keys,
            "tool_agent_prompt",
            "tool_plugin",
            "vector_search_bridge",
            "vector_search_tool",
        ) if effective_protocol == WORKSPACE_PROTOCOL_VERSION else legacy_stable_fingerprint_keys
        changed_stable = [key for key in stable_fingerprint_keys
                          if old_fingerprint.get(key) != current_fingerprint.get(key)]
        if changed_stable:
            raise ValueError(
                "M2 continuation runtime inputs changed: "
                + ", ".join(changed_stable)
            )
        fingerprint_changes = {
            key: {
                "previous": (
                    str(old_fingerprint.get(key))
                    if old_fingerprint.get(key) is not None
                    else None
                ),
                "current": current_fingerprint.get(key),
            }
            for key in sorted(set(old_fingerprint) | set(current_fingerprint))
            if old_fingerprint.get(key) != current_fingerprint.get(key)
        }

        session_log, session_records = _load_session_records(task_dir)
        session_header = session_records[0]
        session_id = session_header.get("id")
        if not isinstance(session_id, str) or not session_id:
            raise ValueError("M2 continuation Harness session ID is missing")
        session_cwd = session_header.get("cwd")
        if not isinstance(session_cwd, str) or Path(session_cwd).resolve() != task_dir:
            raise ValueError("M2 continuation Harness session cwd does not match the task")
        last_session_event = session_records[-1]
        last_reason = _event_data(last_session_event).get("reason")
        if (
            last_session_event.get("type") != "turn/end"
            or not isinstance(last_reason, Mapping)
            or last_reason.get("kind") != "blocked"
        ):
            raise ValueError(
                "M2 continuation only accepts a Session whose latest Turn ended blocked"
            )
        previous_model_calls = sum(
            record.get("type") == "assistant/message"
            for record in session_records[1:]
        )
        remaining_steps = (
            settings.max_tool_rounds_per_candidate - previous_model_calls
        )
        if remaining_steps < 1:
            raise ValueError(
                f"M2 task {task_id} already used the configured total of "
                f"{settings.max_tool_rounds_per_candidate} model Steps"
            )

        turn_results = [
            _event_data(event)
            for event in host_events
            if event.get("type") == "harness/turn-result"
        ]
        if not turn_results or turn_results[-1].get("finish_reason") != "blocked":
            raise ValueError("M2 continuation host log does not end in a blocked Harness Turn")
        prior_metrics = {
            "event_count": 0,
            "main_model_calls": 0,
            "main_model_input_tokens": 0,
            "main_model_output_tokens": 0,
            "main_model_usage_missing_calls": 0,
            "tool_calls": 0,
            "tool_results": 0,
            "compaction_count": 0,
            "compaction_input_tokens": 0,
            "compaction_output_tokens": 0,
            "compaction_usage_missing_calls": 0,
        }
        finish_reasons: list[str] = []
        prior_llm_time = 0.0
        for turn in turn_results:
            metrics = turn.get("metrics")
            if not isinstance(metrics, Mapping):
                raise ValueError("M2 continuation found a Harness Turn without metrics")
            merge_metrics(prior_metrics, metrics)
            finish_reason = turn.get("finish_reason")
            if isinstance(finish_reason, str):
                finish_reasons.append(finish_reason)
            elapsed = turn.get("elapsed_seconds")
            if isinstance(elapsed, (int, float)) and not isinstance(elapsed, bool):
                prior_llm_time += max(0.0, float(elapsed))
        if prior_metrics["main_model_calls"] != previous_model_calls:
            raise ValueError(
                "M2 continuation model-call count differs between host and Session logs"
            )
        prior_attempts = _restore_wmx3_attempts(task_dir, host_events)
        if settings.max_submissions is not None and len(prior_attempts) >= settings.max_submissions:
            raise ValueError("M2 continuation has exhausted its WMX3 correction allowance")

        expected_program_sha256, successful_mutation_count = (
            _replay_program_mutations(session_records, template)
        )
        template_snapshot_path = task_dir / TEMPLATE_SNAPSHOT_NAME
        snapshot_exists = template_snapshot_path.exists() or template_snapshot_path.is_symlink()
        if snapshot_exists:
            snapshot_raw = _regular_file_bytes(
                template_snapshot_path,
                TEMPLATE_SNAPSHOT_NAME,
            )
            if _sha256_bytes(snapshot_raw) != template_sha256:
                raise ValueError(
                    "M2 continuation task-local template snapshot SHA does not match"
                )
        elif effective_protocol == WORKSPACE_PROTOCOL_VERSION:
            raise ValueError(
                "M2 continuation workspace protocol 2 is missing ProgramTemplate.cpp"
            )

        program_path = task_dir / PROGRAM_NAME
        program_exists = program_path.exists() or program_path.is_symlink()
        preseed_program = False
        if program_exists:
            program_raw = _regular_file_bytes(program_path, PROGRAM_NAME)
            if _sha256_bytes(program_raw) != expected_program_sha256:
                raise ValueError(
                    "M2 continuation Program.cpp diverged from successful Tool history"
                )
        elif effective_protocol == WORKSPACE_PROTOCOL_VERSION:
            raise ValueError(
                "M2 continuation workspace protocol 2 is missing Program.cpp"
            )
        elif successful_mutation_count or prior_attempts:
            raise ValueError(
                "M2 continuation refuses to replace a missing previously-mutated Program.cpp"
            )
        else:
            preseed_program = True

        return _ContinuationState(
            session_id=session_id,
            session_log=session_log,
            previous_model_calls=previous_model_calls,
            remaining_steps=remaining_steps,
            prior_wmx3_attempts=prior_attempts,
            prior_metrics=prior_metrics,
            prior_finish_reasons=tuple(finish_reasons),
            prior_llm_time=prior_llm_time,
            fingerprint_changes=fingerprint_changes,
            source_workspace_protocol_version=effective_protocol,
            migration_required=effective_protocol != WORKSPACE_PROTOCOL_VERSION,
            publish_template_snapshot=not snapshot_exists,
            preseed_program=preseed_program,
            expected_program_sha256=expected_program_sha256,
            successful_mutation_count=successful_mutation_count,
        )

    def can_continue_task(
        self,
        task_id: int,
        instruction: str,
        difficulty: int | None = None,
        *,
        llm_provider: str,
    ) -> bool:
        """Return whether one failed M2 task can safely resume in place."""
        del difficulty
        try:
            provider = llm_connection.normalize_provider(llm_provider)
            if provider != self.spec.model_provider:
                return False
            settings = self._load_settings()
            template_raw, template = _load_template(self.spec.template_path)
            self._continuation_state(
                task_id=task_id,
                instruction=instruction,
                provider=provider,
                runtime_model=llm_connection.model_name(self.spec.model_name, provider),
                settings=settings,
                template_raw=template_raw,
                template=template,
            )
            return True
        except (OSError, ValueError, json.JSONDecodeError):
            return False

    def prepare_task(
        self,
        task_id: int,
        instruction: str,
        difficulty: int | None = None,
        *,
        llm_provider: str,
        resume_partial: bool = False,
        continue_task: bool = False,
    ) -> PreparedHarnessTask:
        del resume_partial  # Ordinary M2 partial runs still restart from the beginning.
        provider = llm_connection.normalize_provider(llm_provider)
        if provider != self.spec.model_provider:
            raise ValueError("Provider does not match the experiment model configuration")
        runtime_model = llm_connection.model_name(self.spec.model_name, provider)
        if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id < 1:
            raise ValueError("task_id must be a positive integer")
        if not isinstance(instruction, str) or not instruction.strip():
            raise ValueError("instruction must be a non-empty string")
        previous_events = self._task_dir(task_id) / EXECUTION_EVENT_FILE
        if previous_events.is_file():
            for line in previous_events.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                event = json.loads(line)
                if event.get("type") == "task/start":
                    if event.get("data", {}).get("method_version") != METHOD_VERSION:
                        raise ValueError("Existing task belongs to the archived pre-promotion method; use a fresh semantic_v1 output directory")
                    break
        settings = self._load_settings()
        connection = llm_connection.resolve_connection(
            provider,
            runtime_model,
            context_window_tokens=settings.context_window_tokens,
            max_output_tokens=settings.main_model_max_tokens,
        )
        settings = replace(
            settings,
            context_window_tokens=connection.context_window_tokens,
            main_model_max_tokens=connection.max_output_tokens,
            compaction_max_tokens=min(
                settings.compaction_max_tokens, connection.max_output_tokens
            ),
        )
        template_raw, template = _load_template(self.spec.template_path)
        template_sha256 = _sha256_bytes(template_raw)
        system_prompt = _load_nonempty(self.spec.prompt_path, "M2 prompt")
        if settings.max_submissions is None:
            system_prompt += (
                f"\n\nTask budget: at most {settings.max_tool_rounds_per_candidate} cumulative model steps. "
                "Build, runtime and enabled "
                "semantic repairs may continue within those remaining steps. Stop when the task "
                "succeeds, the step budget is exhausted, or the host reports a terminal failure."
            )
        if self._semantic_repair_enabled():
            system_prompt += (
                "\n\nM2 submission-time task acceptance: wmx3_submit checks both compilation/run "
                "and independent task semantics. A semantic_validation failure returns reasons and evidence. "
                "Repair Program.cpp and resubmit in this same Turn while steps and submissions remain. "
                "Compilation, runtime and semantic repairs share the original budget. Never restart it. "
                "An inconclusive or failed reviewer call is not proof of a code defect; stop when the tool "
                "reports semantic_review_incomplete. Completion requires passing task acceptance."
            )
        task_dir = self._task_dir(task_id)
        continuation = (
            self._continuation_state(
                task_id=task_id,
                instruction=instruction,
                provider=provider,
                runtime_model=runtime_model,
                settings=settings,
                template_raw=template_raw,
                template=template,
            )
            if continue_task
            else None
        )
        if continuation is None:
            self._reset_task_dir(task_dir)
            _atomic_write_bytes(task_dir / TEMPLATE_SNAPSHOT_NAME, template_raw)
            _atomic_write_bytes(task_dir / PROGRAM_NAME, template_raw)
        event_store = ExecutionEventStore(
            task_dir,
            resume_existing=continuation is not None,
        )
        if continuation is not None:
            if continuation.publish_template_snapshot:
                _atomic_write_bytes(
                    task_dir / TEMPLATE_SNAPSHOT_NAME,
                    template_raw,
                    replace_existing=False,
                )
                event_store.append(
                    "workspace/template-published",
                    {
                        "path": TEMPLATE_SNAPSHOT_NAME,
                        "bytes": len(template_raw),
                        "sha256": template_sha256,
                        "origin": "legacy-session-migration",
                    },
                )
            if continuation.preseed_program:
                _atomic_write_bytes(
                    task_dir / PROGRAM_NAME,
                    template_raw,
                    replace_existing=False,
                )
                event_store.append(
                    "workspace/program-initialized",
                    {
                        "path": PROGRAM_NAME,
                        "bytes": len(template_raw),
                        "sha256": template_sha256,
                        "origin": "legacy-session-migration",
                    },
                )
            if continuation.migration_required:
                event_store.append(
                    "workspace/protocol-migrated",
                    {
                        "from_version": continuation.source_workspace_protocol_version,
                        "to_version": WORKSPACE_PROTOCOL_VERSION,
                        "template_sha256": template_sha256,
                        "runtime_fingerprint": _runtime_fingerprint(self.spec),
                        "template_snapshot_published": (
                            continuation.publish_template_snapshot
                        ),
                        "program_initialized": continuation.preseed_program,
                    },
                )

        template_snapshot_path = task_dir / TEMPLATE_SNAPSHOT_NAME
        snapshot_raw = _regular_file_bytes(
            template_snapshot_path,
            TEMPLATE_SNAPSHOT_NAME,
        )
        if snapshot_raw != template_raw:
            raise ValueError(
                "M2 task-local ProgramTemplate.cpp differs from the shared template"
            )
        template = snapshot_raw.decode("utf-8", errors="strict")
        result = _base_result(
            self.spec,
            settings,
            task_id=task_id,
            instruction=instruction,
            difficulty=difficulty,
            task_dir=task_dir,
        )
        result.update(
            {
                "llm_provider": provider,
                "runtime_provider_route": connection.runtime_provider,
                "model_connection": connection.public_record(),
                "runtime_model": runtime_model,
                "workspace_protocol_version": WORKSPACE_PROTOCOL_VERSION,
                "template_snapshot": {
                    "source_path": str(self.spec.template_path),
                    "path": TEMPLATE_SNAPSHOT_NAME,
                    "program_path": PROGRAM_NAME,
                    "bytes": len(snapshot_raw),
                    "sha256": template_sha256,
                },
            }
        )
        if continuation is None:
            event_store.append(
                "task/start",
                {
                    "task_id": task_id,
                    "instruction_sha256": _sha256_bytes(instruction.encode("utf-8")),
                    "provider": provider,
                    "model": self.spec.model_name,
                    "runtime_model": runtime_model,
                    "runtime_provider_route": result["runtime_provider_route"],
                    "model_connection": connection.public_record(),
                    "workspace_protocol_version": WORKSPACE_PROTOCOL_VERSION,
                    "template_source_path": str(self.spec.template_path),
                    "template_snapshot_path": TEMPLATE_SNAPSHOT_NAME,
                    "program_path": PROGRAM_NAME,
                    "template_bytes": len(snapshot_raw),
                    "template_sha256": template_sha256,
                    "initial_program_sha256": template_sha256,
                    "runtime_fingerprint": result["harness_runtime_fingerprint"],
                    "agent_name": self.spec.agent_name,
                    "method_version": METHOD_VERSION,
                    "generation_limits": {
                        **result["agent_limits"],
                        "max_correction_attempts": settings.max_correction_attempts,
                    },
                    "resume_policy": "restart-unfinished-task",
                },
            )
            event_store.append(
                "workspace/template-published",
                {
                    "path": TEMPLATE_SNAPSHOT_NAME,
                    "bytes": len(snapshot_raw),
                    "sha256": template_sha256,
                    "origin": "fresh-task",
                },
            )
            event_store.append(
                "workspace/program-initialized",
                {
                    "path": PROGRAM_NAME,
                    "bytes": len(snapshot_raw),
                    "sha256": template_sha256,
                    "origin": "fresh-task",
                },
            )
            task_prompt = _task_prompt(instruction)
        else:
            merge_metrics(result["session_metrics"], continuation.prior_metrics)
            result["harness_finish_reasons"] = list(
                continuation.prior_finish_reasons
            )
            result["continuation"] = {
                "mode": "in_place_session_resume",
                "session_id": continuation.session_id,
                "previous_model_calls": continuation.previous_model_calls,
                "target_total_model_calls": settings.max_tool_rounds_per_candidate,
                "remaining_model_calls": continuation.remaining_steps,
                "new_model_calls": 0,
                "total_model_calls": continuation.previous_model_calls,
                "runtime_fingerprint_changes": dict(
                    continuation.fingerprint_changes
                ),
                "workspace_protocol_version": WORKSPACE_PROTOCOL_VERSION,
                "source_workspace_protocol_version": (
                    continuation.source_workspace_protocol_version
                ),
                "template_snapshot_migrated": (
                    continuation.publish_template_snapshot
                ),
                "program_initialized_from_template": (
                    continuation.preseed_program
                ),
                "successful_mutations_restored": (
                    continuation.successful_mutation_count
                ),
            }
            event_store.append(
                "task/continue",
                {
                    "session_id": continuation.session_id,
                    "previous_model_calls": continuation.previous_model_calls,
                    "target_total_model_calls": settings.max_tool_rounds_per_candidate,
                    "remaining_model_calls": continuation.remaining_steps,
                    "prior_wmx3_attempts": len(continuation.prior_wmx3_attempts),
                    "runtime_fingerprint_changes": dict(
                        continuation.fingerprint_changes
                    ),
                    "workspace_protocol_version": WORKSPACE_PROTOCOL_VERSION,
                    "template_snapshot_migrated": (
                        continuation.publish_template_snapshot
                    ),
                    "program_initialized_from_template": (
                        continuation.preseed_program
                    ),
                    "program_sha256": continuation.expected_program_sha256,
                },
            )
            task_prompt = _continuation_prompt(
                continuation.previous_model_calls,
                settings.max_tool_rounds_per_candidate,
                template_snapshot_migrated=(
                    continuation.publish_template_snapshot
                ),
                program_preseeded=continuation.preseed_program,
            )
        return PreparedHarnessTask(
            spec=self.spec,
            settings=settings,
            task_id=task_id,
            task_dir=task_dir,
            template_snapshot_path=template_snapshot_path,
            instruction=instruction,
            difficulty=difficulty,
            template=template,
            system_prompt=system_prompt,
            task_prompt=task_prompt,
            provider=provider,
            runtime_model=runtime_model,
            event_store=event_store,
            result=result,
            continuing=continuation is not None,
            existing_session_id=(
                continuation.session_id if continuation is not None else None
            ),
            previous_model_calls=(
                continuation.previous_model_calls if continuation is not None else 0
            ),
            turn_step_limit=(
                continuation.remaining_steps if continuation is not None else None
            ),
            prior_wmx3_attempts=(
                [deepcopy(record) for record in continuation.prior_wmx3_attempts]
                if continuation is not None
                else []
            ),
            prior_llm_time=(
                continuation.prior_llm_time if continuation is not None else 0.0
            ),
            model_connection=connection,
        )

    def _harness_environment(
        self,
        prepared: PreparedHarnessTask,
        wmx3_bridge: Wmx3SubmitBridge,
        vector_bridge: VectorSearchBridge,
    ) -> dict[str, str]:
        load_dotenv(PROJECT_ROOT / ".env", override=False)
        connection = prepared.model_connection
        if connection is None:
            raise ValueError("Prepared M2 task is missing its model connection")
        model_env = connection.environment(
            float(os.getenv("MCCODER_LLM_TIMEOUT", "300"))
        )
        settings = prepared.settings
        if wmx3_bridge.url is None:
            raise RuntimeError("WMX3 submit bridge must be started before Harness")
        if vector_bridge.url is None:
            raise RuntimeError("Vector-search bridge must be started before Harness")
        snapshot_raw = _regular_file_bytes(
            prepared.template_snapshot_path,
            TEMPLATE_SNAPSHOT_NAME,
        )
        expected_snapshot = prepared.template.encode("utf-8")
        if snapshot_raw != expected_snapshot:
            raise ValueError(
                "M2 task-local ProgramTemplate.cpp changed after task preparation"
            )
        env = {
            **model_env,
            "DSH_MODEL": prepared.runtime_model,
            "DSH_SYSTEM_PROMPT": prepared.system_prompt,
            "M2_WORKSPACE_ROOT": str(prepared.task_dir),
            "M2_DOC_ROOT": str(prepared.spec.doc_root),
            "M2_WMX3_BRIDGE_URL": wmx3_bridge.url,
            "M2_WMX3_BRIDGE_TOKEN": wmx3_bridge.token,
            "M2_VECTOR_SEARCH_URL": vector_bridge.url,
            "M2_VECTOR_SEARCH_TOKEN": vector_bridge.token,
            "M2_SUBMISSION_SEMANTIC_REPAIR": "1" if self._semantic_repair_enabled() else "0",
            "M2_MAX_TOOL_STEPS": str(
                prepared.turn_step_limit
                or settings.max_tool_rounds_per_candidate
            ),
            "M2_CONTEXT_WINDOW": str(settings.context_window_tokens),
            "M2_COMPACTION_RATIO": str(settings.context_compaction_ratio),
            "M2_RETAIN_RATIO": str(settings.context_retain_ratio),
            "M2_MAIN_MODEL_MAX_TOKENS": str(settings.main_model_max_tokens),
            "M2_COMPACTION_MAX_TOKENS": str(settings.compaction_max_tokens),
            "M2_STREAM_IDLE_TIMEOUT_MS": str(
                int(float(os.getenv("MCCODER_LLM_TIMEOUT", "300")) * 1000)
            ),
        }
        return env

    def _new_harness(
        self,
        prepared: PreparedHarnessTask,
        wmx3_bridge: Wmx3SubmitBridge,
        vector_bridge: VectorSearchBridge,
    ) -> Any:
        session_root = prepared.task_dir / "harness_sessions"
        session_root.mkdir(parents=True, exist_ok=True)
        connection = prepared.model_connection
        if connection is None:
            raise ValueError("Prepared M2 task is missing its model connection")
        return self.harness_factory(
            provider=connection.runtime_provider,
            model=prepared.runtime_model,
            max_tokens=prepared.settings.main_model_max_tokens,
            cwd=str(prepared.task_dir),
            runtime_cwd=str(M2_HARNESS_ROOT),
            session_root=str(session_root),
            cordis=str(
                prepared.spec.cordis_path
                if connection.adapter == "deepseek"
                else prepared.spec.cordis_path.with_name("cordis_compatible.yml")
            ),
            launch_args_override=(
                "node",
                "--import",
                "tsx",
                str(M2_RUNTIME_ENTRY),
            ),
            env=self._harness_environment(
                prepared,
                wmx3_bridge,
                vector_bridge,
            ),
            request_timeout_seconds=float(os.getenv("MCCODER_LLM_TIMEOUT", "300")),
            shutdown_timeout_seconds=3.0,
        )

    def _record_harness_run(
        self,
        prepared: PreparedHarnessTask,
        run_result: Any,
        elapsed: float,
    ) -> Any:
        phase = (
            "continued_native_tool_loop"
            if prepared.continuing
            else "native_tool_loop"
        )
        metrics = summarize_harness_events(run_result.events)
        merge_metrics(prepared.result["session_metrics"], metrics)
        prepared.result["harness_finish_reasons"].append(run_result.finish_reason)
        provider_failure = (
            harness_provider_failure(run_result.events)
            if run_result.finish_reason == "error"
            else None
        )
        provider_failure_data = None
        if provider_failure is not None:
            provider_failure_data = {
                "phase": phase,
                "code": provider_failure.code,
                "message": provider_failure.message,
                "error_kind": provider_failure.error_kind,
            }
            prepared.result["harness_provider_failures"].append(
                provider_failure_data
            )
        prepared.event_store.append(
            "harness/turn-result",
            {
                "phase": phase,
                "finish_reason": run_result.finish_reason,
                "final_response": run_result.final_response,
                "event_count": len(run_result.events),
                "metrics": metrics,
                "provider_failure": provider_failure_data,
                "elapsed_seconds": elapsed,
            },
        )
        return provider_failure

    @staticmethod
    def _project_bridge_snapshot(
        prepared: PreparedHarnessTask,
        snapshot: Mapping[str, Any],
    ) -> None:
        raw_attempts = snapshot.get("attempts")
        attempts = list(raw_attempts) if isinstance(raw_attempts, list) else []
        projected_attempts: list[dict[str, Any]] = []
        for record in attempts:
            if not isinstance(record, Mapping):
                continue
            run = record.get("wmx3_run")
            projected = dict(run) if isinstance(run, Mapping) else {}
            projected.update(
                {
                    "attempt_id": record.get("attempt_id"),
                    "candidate_index": record.get("candidate_index"),
                    "code_sha256": record.get("code_sha256"),
                    "bytes": record.get("bytes"),
                    "ok": bool(record.get("ok")),
                    "error_kind": record.get("error_kind"),
                }
            )
            for key in ("semantic_review", "acceptance", "submission_error_kind"):
                if key in record:
                    projected[key] = deepcopy(record[key])
            projected_attempts.append(projected)

        prepared.result["wmx3_attempts"] = projected_attempts
        prepared.result["wmx3_attempt_count"] = len(projected_attempts)
        prepared.result["code_candidates"] = len(projected_attempts)
        prepared.result["send_to_wmx3"] = bool(projected_attempts)
        prepared.result["wmx3_tool_request_count"] = int(
            snapshot.get("submission_requests") or 0
        )
        prepared.result["duplicate_code_sha_stopped"] = snapshot.get(
            "duplicate_code_sha"
        )
        terminal = snapshot.get("terminal_response")
        prepared.result["wmx3_tool_terminal"] = (
            dict(terminal) if isinstance(terminal, Mapping) else None
        )

        if attempts:
            last = attempts[-1]
            if isinstance(last, Mapping):
                code = last.get("code")
                digest = last.get("code_sha256")
                byte_count = last.get("bytes")
                if isinstance(code, str) and isinstance(digest, str):
                    prepared.generated_code = code
                    prepared.submitted_sha256 = digest
                    prepared.result["generated_code"] = code
                    prepared.result["submitted_sha256"] = digest
                    prepared.result["submission_metadata"] = {
                        "path": "Program.cpp",
                        "bytes": byte_count,
                        "sha256": digest,
                        "source": "python-host-read-inside-wmx3-submit-tool",
                    }
                    prepared.result["cpp_validation"] = {
                        "ok": True,
                        "errors": [],
                    }
                run = last.get("wmx3_run")
                if isinstance(run, Mapping):
                    prepared.result["wmx3_run"] = dict(run)

        hashes = [
            str(record.get("code_sha256"))
            for record in attempts
            if isinstance(record, Mapping) and record.get("code_sha256")
        ]
        prepared.result["code_changes"] = sum(
            previous != current
            for previous, current in zip(hashes, hashes[1:])
        )
        history: list[dict[str, Any]] = []
        for index in range(1, len(attempts)):
            previous = attempts[index - 1]
            current = attempts[index]
            if not isinstance(previous, Mapping) or not isinstance(current, Mapping):
                continue
            history.append(
                {
                    "candidate_index": index,
                    "failure_kind": previous.get("submission_error_kind") or previous.get("error_kind"),
                    "failed_sha256": previous.get("code_sha256"),
                    "submitted_sha256": current.get("code_sha256"),
                    "agent_error": None,
                }
            )
        prepared.result["correction"]["attempts_used"] = len(history)
        prepared.result["correction"]["history"] = history

    def _finish_failure(
        self,
        prepared: PreparedHarnessTask,
        message: str,
        *,
        error_kind: str = "harness_agent_failure",
    ) -> tuple[dict[str, Any], str]:
        outcome = shared_wmx3_pipeline.validation_failure_outcome(
            [message],
            error_kind=error_kind,
        )
        if prepared.result.get("wmx3_run") is None:
            prepared.result["wmx3_run"] = outcome.wmx3_run
        if prepared.generated_code is None:
            prepared.result["cpp_validation"] = {
                "ok": False,
                "errors": [message],
            }
        prepared.result["task_error_kind"] = error_kind
        prepared.result["task_error"] = message
        prepared.event_store.append(
            "task/end",
            {"status": "failed", "error_kind": error_kind, "message": message},
        )
        return self._save_and_return(prepared, outcome.codereturn)

    def _save_and_return(
        self,
        prepared: PreparedHarnessTask,
        codereturn: str,
    ) -> tuple[dict[str, Any], str]:
        prepared.result["wmx3_attempt_count"] = len(prepared.result["wmx3_attempts"])
        prepared.result["timing"] = {
            "llm_previous": prepared.prior_llm_time,
            "llm_current": prepared.llm_time,
            "llm_total": prepared.prior_llm_time + prepared.llm_time,
        }
        continuation = prepared.result.get("continuation")
        if isinstance(continuation, dict):
            total_calls = int(
                prepared.result["session_metrics"].get("main_model_calls", 0)
            )
            continuation["new_model_calls"] = max(
                0,
                total_calls - prepared.previous_model_calls,
            )
            continuation["total_model_calls"] = total_calls
        session_root = prepared.task_dir / "harness_sessions"
        if session_root.is_dir():
            prepared.result["harness_session_logs"] = [
                str(path.relative_to(prepared.task_dir))
                for path in sorted(session_root.rglob("*.jsonl"))
            ]
        shared_wmx3_pipeline.save_task_outputs(
            prepared.result,
            prepared.task_dir,
            codereturn,
            program_already_persisted=True,
        )
        return self._attach_semantic_review(prepared, codereturn)

    def _attach_semantic_review(
        self, prepared: PreparedHarnessTask, codereturn: str,
    ) -> tuple[dict[str, Any], str]:
        """Dispatch once after persistence; variants may own their reviewer."""
        from .semantic_review.integration import attach_review
        return attach_review(self, prepared, prepared.result, codereturn)

    def _semantic_repair_enabled(self) -> bool:
        # M3/M6 inherit this solver, but keep their existing protocols unless
        # separately upgraded. M4 already owns its submission review loop.
        if self.spec.agent_name != "m2":
            return False
        from .semantic_review.verifier import load_settings
        path = self.spec.semantic_review_config_path
        settings = load_settings(path) if path is not None else load_settings()
        return settings["automatic_semantic_repair"]

    def _new_wmx3_bridge(self, prepared, send_code):
        """Variants may add acceptance to submission without restarting the Turn."""
        if self._semantic_repair_enabled():
            from .semantic_wmx3_bridge import M2SemanticSubmitBridge
            from .semantic_review.integration import review_execution
            prepared.result["semantic_repair"] = {
                "enabled": True, "max_submissions": prepared.settings.max_submissions,
                "max_coding_steps": prepared.settings.max_tool_rounds_per_candidate,
                "budget_policy": "shared_with_build_and_run_repairs; one coding Turn",
            }
            def review(sha):
                verdict, output, _ = review_execution(self, prepared, expected_sha256=sha)
                return verdict, output
            return M2SemanticSubmitBridge(task_id=prepared.task_id,
                agent_name=prepared.spec.agent_name, model_name=prepared.spec.model_name,
                task_dir=prepared.task_dir,
                max_correction_attempts=prepared.settings.max_correction_attempts,
                event_store=prepared.event_store, send_code=send_code,
                prior_attempts=prepared.prior_wmx3_attempts, review_submission=review)
        return Wmx3SubmitBridge(
            task_id=prepared.task_id,
            agent_name=prepared.spec.agent_name,
            model_name=prepared.spec.model_name,
            task_dir=prepared.task_dir,
            max_correction_attempts=prepared.settings.max_correction_attempts,
            event_store=prepared.event_store,
            send_code=send_code,
            prior_attempts=prepared.prior_wmx3_attempts,
        )

    def execute_prepared_eval_task(
        self,
        prepared: PreparedHarnessTask,
        *,
        send_code: SendCode | None = None,
    ) -> tuple[dict[str, Any], str]:
        harness: Any | None = None
        wmx3_bridge = self._new_wmx3_bridge(prepared, send_code)
        vector_bridge = create_vector_search_bridge(
            database_path=DEFAULT_DATABASE_PATH,
            doc_root=prepared.spec.doc_root,
            searcher_factory=self.vector_searcher_factory,
        )
        run_result: Any | None = None
        run_error: Exception | None = None
        close_error: Exception | None = None
        started = 0.0
        try:
            wmx3_bridge.start()
            prepared.event_store.append(
                "wmx3/bridge-start",
                {"url_origin": "http://127.0.0.1", "authenticated": True},
            )
            vector_bridge.start()
            prepared.event_store.append(
                "vector-search/bridge-start",
                {"url_origin": "http://127.0.0.1", "authenticated": True},
            )
            harness = self._new_harness(
                prepared,
                wmx3_bridge,
                vector_bridge,
            )
            session_id = (
                prepared.existing_session_id
                or f"{prepared.spec.agent_name}-task{prepared.task_id}-{uuid.uuid4().hex}"
            )
            prepared.result["harness_session_id"] = session_id
            prepared.event_store.append(
                (
                    "harness/session-resume"
                    if prepared.continuing
                    else "harness/session-start"
                ),
                {
                    "session_id": session_id,
                    "runtime_cwd": str(M2_HARNESS_ROOT),
                    "remaining_model_calls": (
                        prepared.turn_step_limit if prepared.continuing else None
                    ),
                },
            )
            session = harness.start_session(session_id)
            _progress(
                prepared.spec,
                prepared.task_id,
                "harness",
                (
                    "Continuing the persisted DeepSeek Harness Session"
                    if prepared.continuing
                    else "Starting one DeepSeek Harness native-tool turn"
                ),
            )
            prepared.event_store.append(
                "harness/turn-start",
                {
                    "phase": (
                        "continued_native_tool_loop"
                        if prepared.continuing
                        else "native_tool_loop"
                    )
                },
            )
            started = perf_counter()
            run_result = session.run(prepared.task_prompt)
            prepared.llm_time += perf_counter() - started
        except Exception as exc:
            if started:
                prepared.llm_time += max(0.0, perf_counter() - started)
                started = 0.0
            run_error = exc
            prepared.event_store.append(
                "harness/infrastructure-error",
                {"exception_type": type(exc).__name__, "message": str(exc)},
            )
        finally:
            if harness is not None:
                try:
                    harness.close()
                except Exception as exc:
                    close_error = exc
                    prepared.event_store.append(
                        "harness/close-error",
                        {"exception_type": type(exc).__name__, "message": str(exc)},
                    )
            try:
                vector_bridge.close()
            except Exception as exc:
                close_error = exc
                prepared.event_store.append(
                    "vector-search/bridge-close-error",
                    {"exception_type": type(exc).__name__, "message": str(exc)},
                )
            try:
                wmx3_bridge.close()
            except Exception as exc:
                close_error = exc
                prepared.event_store.append(
                    "wmx3/bridge-close-error",
                    {"exception_type": type(exc).__name__, "message": str(exc)},
                )

        snapshot = wmx3_bridge.snapshot()
        self._project_bridge_snapshot(prepared, snapshot)
        if close_error is not None and run_error is None:
            run_error = close_error
        if run_error is not None:
            return self._finish_failure(
                prepared,
                f"M2 infrastructure failed: {type(run_error).__name__}: {run_error}",
                error_kind="harness_infrastructure",
            )
        if run_result is None:
            return self._finish_failure(
                prepared,
                "Harness produced no run result.",
                error_kind="harness_infrastructure",
            )

        provider_failure = self._record_harness_run(
            prepared,
            run_result,
            prepared.llm_time,
        )
        if provider_failure is not None:
            return self._finish_failure(
                prepared,
                "Harness Provider failed "
                f"({provider_failure.code}): {provider_failure.message}",
                error_kind=provider_failure.error_kind,
            )

        terminal = snapshot.get("terminal_response")
        if run_result.finish_reason != "completed":
            return self._finish_failure(
                prepared,
                "Harness Agent ended before an authoritative WMX3 tool result "
                f"(finish_reason={run_result.finish_reason!r}).",
            )
        if not isinstance(terminal, Mapping):
            return self._finish_failure(
                prepared,
                "Harness Agent completed without a terminal wmx3_submit result.",
            )

        status = terminal.get("status")
        error_kind = str(terminal.get("error_kind") or "wmx3_terminal_failure")
        terminal_codereturn = snapshot.get("terminal_codereturn")
        if not isinstance(terminal_codereturn, str) or not terminal_codereturn:
            if status == "success":
                terminal_codereturn = "status: success"
            else:
                fallback = shared_wmx3_pipeline.validation_failure_outcome(
                    [str(terminal.get("content") or "WMX3 tool returned no result")],
                    error_kind=error_kind,
                )
                terminal_codereturn = fallback.codereturn
        if status == "success":
            prepared.event_store.append(
                "task/end",
                {
                    "status": "success",
                    "code_sha256": prepared.submitted_sha256,
                    "completion_source": "wmx3_submit",
                },
            )
            return self._save_and_return(prepared, terminal_codereturn)
        if status == "terminal_failure":
            prepared.result["non_retryable_error_kind"] = error_kind
            prepared.event_store.append(
                "task/end",
                {
                    "status": "failed",
                    "error_kind": error_kind,
                    "completion_source": "wmx3_submit",
                },
            )
            return self._save_and_return(prepared, terminal_codereturn)
        return self._finish_failure(
            prepared,
            f"Unexpected nonterminal WMX3 bridge status at Turn end: {status!r}.",
        )

    def execute_prepared_task(self, prepared: PreparedHarnessTask) -> str:
        _, codereturn = self.execute_prepared_eval_task(prepared)
        return codereturn + f"\nllm_time: {prepared.llm_time:.3f}s"

    def run_eval_task(
        self,
        task_id: int,
        instruction: str,
        difficulty: int | None = None,
        *,
        llm_provider: str,
    ) -> tuple[dict[str, Any], str]:
        prepared = self.prepare_task(
            task_id,
            instruction,
            difficulty,
            llm_provider=llm_provider,
        )
        return self.execute_prepared_eval_task(prepared)

    def on_message(
        self,
        task_id: int,
        message: str,
        difficulty: int | None = None,
        *,
        llm_provider: str,
    ) -> str:
        prepared = self.prepare_task(
            task_id,
            message,
            difficulty,
            llm_provider=llm_provider,
        )
        return self.execute_prepared_task(prepared)


__all__ = [
    "HarnessExperimentSpec",
    "HarnessSettings",
    "M2Experiment",
    "PreparedHarnessTask",
]
