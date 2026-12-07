"""Shared native C++ post-generation validation and WMX3 execution pipeline.

The experiment modules intentionally differ in how they retrieve context and
generate C++. Everything after generation is centralized here so local
validation, endpoint configuration, connection failures, remote build/run
failures, result classification, and final artifact persistence use one
contract.
"""

from __future__ import annotations

from collections import deque
from contextlib import contextmanager
from dataclasses import dataclass
import json
from pathlib import Path
import re
from threading import Condition, local
from time import perf_counter
from typing import Any, Callable


SendCode = Callable[..., tuple[dict[str, Any], str]]


class _FifoWmx3ExecutionGate:
    """Serialize only real WMX3 interactions in first-waiting-first-served order."""

    def __init__(self) -> None:
        self._condition = Condition()
        self._waiters: deque[object] = deque()
        self._active = False

    @contextmanager
    def slot(self):
        ticket = object()
        queued_at = perf_counter()
        with self._condition:
            queue_position = len(self._waiters) + (1 if self._active else 0) + 1
            self._waiters.append(ticket)
            while self._active or self._waiters[0] is not ticket:
                self._condition.wait()
            self._waiters.popleft()
            self._active = True

        acquired_at = perf_counter()
        timing = {
            "queue_position": queue_position,
            "queue_wait_seconds": acquired_at - queued_at,
            "interaction_seconds": 0.0,
        }
        try:
            yield timing
        finally:
            timing["interaction_seconds"] = perf_counter() - acquired_at
            with self._condition:
                self._active = False
                self._condition.notify_all()


_ACTIVE_WMX3_GATE: _FifoWmx3ExecutionGate | None = None
_WMX3_TASK_LOCAL = local()


def _report_gate_progress(stage: str, message: str) -> None:
    context = getattr(_WMX3_TASK_LOCAL, "context", None)
    if not context:
        return
    try:
        from experiment.shared.userlib.eval_progress import report_progress

        report_progress(
            context["task_id"],
            stage,
            message,
            agent=context["agent_name"],
            model=context["model_name"],
        )
    except Exception:
        pass


@contextmanager
def wmx3_task_context(
    task_id: int,
    *,
    agent_name: str,
    model_name: str,
):
    """Attach task metadata to all WMX3 attempts made by one worker thread."""
    previous = getattr(_WMX3_TASK_LOCAL, "context", None)
    _WMX3_TASK_LOCAL.context = {
        "task_id": int(task_id),
        "agent_name": str(agent_name),
        "model_name": str(model_name),
        "attempt": 0,
    }
    try:
        yield
    finally:
        _WMX3_TASK_LOCAL.context = previous


@contextmanager
def serialized_wmx3_execution():
    """Enable one FIFO WMX3 interaction gate for an evaluation worker pool."""
    global _ACTIVE_WMX3_GATE
    previous = _ACTIVE_WMX3_GATE
    gate = previous or _FifoWmx3ExecutionGate()
    _ACTIVE_WMX3_GATE = gate
    try:
        yield gate
    finally:
        _ACTIVE_WMX3_GATE = previous


@contextmanager
def _wmx3_interaction_slot():
    context = getattr(_WMX3_TASK_LOCAL, "context", None)
    if context is not None:
        context["attempt"] += 1
        attempt = context["attempt"]
    else:
        attempt = None

    gate = _ACTIVE_WMX3_GATE
    if gate is None:
        acquired_at = perf_counter()
        timing = {
            "queue_position": 1,
            "queue_wait_seconds": 0.0,
            "interaction_seconds": 0.0,
        }
        try:
            yield timing
        finally:
            timing["interaction_seconds"] = perf_counter() - acquired_at
        return

    _report_gate_progress(
        "wmx3_queue",
        (
            f"WMX3 interaction attempt {attempt} entered the FIFO queue"
            if attempt is not None
            else "The WMX3 interaction entered the FIFO queue"
        ),
    )
    with gate.slot() as timing:
        interaction_started_at = perf_counter()
        _report_gate_progress(
            "wmx3",
            (
                f"WMX3 acquired; starting interaction attempt {attempt}"
                if attempt is not None
                else "WMX3 acquired; starting the interaction"
            ),
        )
        try:
            yield timing
        finally:
            interaction_seconds = perf_counter() - interaction_started_at
            _report_gate_progress(
                "wmx3",
                (
                    f"Interaction finished: queue wait "
                    f"{timing['queue_wait_seconds']:.3f}s, interaction "
                    f"{interaction_seconds:.3f}s"
                ),
            )


@dataclass(frozen=True)
class Wmx3ExecutionOutcome:
    """Normalized outcome returned by every post-generation execution path."""

    wmx3_run: dict[str, Any]
    codereturn: str
    error_kind: str | None

    @property
    def ok(self) -> bool:
        return self.error_kind is None and bool(self.wmx3_run.get("ok", False))

    @property
    def execution_report(self) -> dict[str, Any]:
        return build_execution_report(self.wmx3_run, self.codereturn)


def validate_generated_cpp(code: str) -> list[str]:
    """Return structural errors that make generated native C++ unsafe to send."""
    errors: list[str] = []
    required_snippets = {
        '#include "WMX3Api.h"': "missing native WMX3Api header",
        "using namespace wmx3Api;": "missing `wmx3Api` namespace",
        "const std::vector<int> Axes": "missing strongly typed Axes field",
        "const std::vector<IoBitAddress> IOInputs": (
            "missing strongly typed IOInputs field"
        ),
        "const std::vector<IoBitAddress> IOOutputs": (
            "missing strongly typed IOOutputs field"
        ),
        "WMX3Api Wmx3Lib;": "missing WMX3Api instance",
        "CoreMotion Wmx3Lib_cm{&Wmx3Lib};": "missing CoreMotion instance",
        "int main(": "missing native main entry point",
        "CreateDevice(": "missing WMX3 CreateDevice initialization",
        "StartCommunication(": "missing StartCommunication initialization",
        "StartHome(": "missing task-axis CurrentPos homing",
        "CleanupGuard cleanupGuard;": "missing deterministic cleanup guard",
        "StopCommunication(": "missing StopCommunication cleanup",
        "CloseDevice(": "missing CloseDevice cleanup",
    }
    for snippet, message in required_snippets.items():
        if snippet not in code:
            errors.append(message)

    if "WMX3ApiCLR" in code or "SoftServo.WMX3ApiCLR" in code:
        errors.append("managed WMX3ApiCLR code is not valid native C++")
    if re.search(r"(?m)^\s*using\s+(?:System|WMX3ApiCLR)", code):
        errors.append("C# using directives are not valid native C++")
    if "≠" in code:
        errors.append("generated code contains forbidden character `≠`")
    return errors


def resolve_wmx3_endpoint(
    endpoint: tuple[str, int] | None = None,
) -> tuple[str, int]:
    """Resolve only the configured local Windows VM receiver."""
    from experiment.shared.userlib.wmx3_local_vm import resolve_vm_endpoint

    return resolve_vm_endpoint() if endpoint is None else resolve_vm_endpoint(*endpoint)


def serialize_remote_command(command) -> dict[str, Any] | None:
    if command is None:
        return None
    serialized = {
        "returncode": command.returncode,
        "stdout": command.stdout,
        "stderr": command.stderr,
    }
    raw = getattr(command, "raw", {}) or {}
    for field in (
        "elapsed_seconds",
        "stdout_encoding",
        "stderr_encoding",
    ):
        if field in raw:
            serialized[field] = raw[field]
    return serialized


def _artifact_local_path(
    artifacts_dir: Path | None,
    relative_path: str,
) -> str | None:
    if artifacts_dir is None:
        return None
    output_dir = Path(artifacts_dir).resolve()
    candidate = (
        output_dir / Path(relative_path.replace("\\", "/"))
    ).resolve()
    try:
        candidate.relative_to(output_dir)
    except ValueError:
        return None
    return str(candidate)


def serialize_wmx3_result(
    run_result,
    artifacts_dir: Path | None = None,
) -> dict[str, Any]:
    return {
        "ok": run_result.ok,
        "status": run_result.status,
        "sha256_ok": run_result.sha256_ok,
        "build": serialize_remote_command(run_result.build),
        "run": serialize_remote_command(run_result.run),
        "receiver_timing": (
            run_result.raw_response.get("timing")
            if getattr(run_result, "raw_response", None)
            else None
        ),
        "artifacts": [
            {
                "relative_path": artifact.relative_path,
                "local_path": _artifact_local_path(
                    artifacts_dir,
                    artifact.relative_path,
                ),
                "size_bytes": len(artifact.content),
            }
            for artifact in run_result.artifacts
        ],
    }


def serialize_returned_logs(
    run_result,
    artifacts_dir: Path,
) -> list[dict[str, Any]]:
    """Return text/CSV log artifacts with paths and their complete content."""
    logs: list[dict[str, Any]] = []
    for artifact in run_result.artifacts:
        suffix = Path(artifact.relative_path).suffix.lower()
        if suffix not in {".txt", ".csv", ".log"}:
            continue
        logs.append(
            {
                "relative_path": artifact.relative_path,
                "local_path": _artifact_local_path(
                    artifacts_dir,
                    artifact.relative_path,
                ),
                "size_bytes": len(artifact.content),
                "content": artifact.text,
            }
        )
    return logs


def returned_image_paths(
    run_result,
    artifacts_dir: Path,
) -> list[str]:
    """Return local paths for image artifacts produced by the WMX3 receiver."""
    image_suffixes = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg"}
    images: list[str] = []
    for artifact in run_result.artifacts:
        if Path(artifact.relative_path).suffix.lower() not in image_suffixes:
            continue
        local_path = _artifact_local_path(
            artifacts_dir,
            artifact.relative_path,
        )
        if local_path is not None:
            images.append(local_path)
    return images


def output_returned_logs_and_plot(
    run_result,
    artifacts_dir: Path,
) -> list[str]:
    """Print returned logs and plot supported artifacts from this WMX3 run."""
    artifacts_dir = Path(artifacts_dir).resolve()

    for artifact in run_result.artifacts:
        if Path(artifact.relative_path).suffix.lower() != ".txt":
            continue
        print(f"Returned text log: {artifact.relative_path}", flush=True)
        print(artifact.text.rstrip(), flush=True)

    try:
        from experiment.shared.userlib.plot_log import plot_log
    except Exception as exc:
        print(
            f"Plot warning: {type(exc).__name__}: {exc}",
            flush=True,
        )
        return []

    generated_plots: list[str] = []
    for artifact in run_result.artifacts:
        relative_path = Path(artifact.relative_path.replace("\\", "/"))
        if relative_path.suffix.lower() not in {".csv", ".txt"}:
            continue

        log_path = artifacts_dir / relative_path
        try:
            plot_log(str(log_path))
        except Exception as exc:
            print(
                f"Plot warning for {artifact.relative_path}: "
                f"{type(exc).__name__}: {exc}",
                flush=True,
            )
            continue

        plot_stem = (
            log_path.with_name("log")
            if relative_path.name == "wmx_log.txt"
            else log_path.with_suffix("")
        )
        for suffix in ("_plot.png", "_2d_plot.png", "_3d_plot.png"):
            plot_path = Path(str(plot_stem) + suffix)
            if plot_path.is_file():
                generated_plots.append(str(plot_path))
                print(f"Generated plot: {plot_path}", flush=True)

    return generated_plots


def send_generated_cpp(
    code: str,
    endpoint: tuple[str, int],
    artifacts_dir: Path,
) -> tuple[dict[str, Any], str]:
    """Send one native C++ program and return structured and text results."""
    from experiment.shared.userlib.wmx3_code_sender import format_cpp_result
    from experiment.shared.userlib.wmx3_local_vm import make_vm_sender

    resolved_endpoint = resolve_wmx3_endpoint(endpoint)
    sender = make_vm_sender(*resolved_endpoint)
    interaction_timing: dict[str, Any] | None = None
    try:
        # Keep the exclusive device slot around transport only. Local artifact
        # persistence and plotting must not block the next WMX3 request.
        with _wmx3_interaction_slot() as interaction_timing:
            run_result = sender.run_code(code, out_dir=None)
        run_result.save_artifacts(artifacts_dir)
    except Exception as exc:
        if interaction_timing is not None:
            try:
                exc._wmx3_interaction_timing = dict(interaction_timing)
            except Exception:
                pass
        raise

    serialized_result = serialize_wmx3_result(run_result, artifacts_dir)
    combined_timing = dict(serialized_result.get("timing") or {})
    combined_timing.update(interaction_timing or {})
    receiver_timing = serialized_result.get("receiver_timing")
    if receiver_timing:
        combined_timing["receiver"] = receiver_timing
    serialized_result["timing"] = combined_timing
    logs = serialize_returned_logs(run_result, artifacts_dir)
    generated_plots = output_returned_logs_and_plot(
        run_result,
        artifacts_dir,
    )
    images = list(
        dict.fromkeys(
            returned_image_paths(run_result, artifacts_dir)
            + generated_plots
        )
    )
    serialized_result.update(
        {
            "logs": logs,
            "images": images,
            "generated_plots": generated_plots,
        }
    )

    codereturn = format_cpp_result(run_result)
    if logs:
        codereturn += f"\nreturned_logs: {len(logs)}"
        for log in logs:
            codereturn += (
                f"\n--- returned.log: {log['relative_path']} ---\n"
                f"{str(log['content']).rstrip()}"
            )
    if images:
        codereturn += f"\ngenerated_images: {len(images)}"
        codereturn += "".join(f"\n- {path}" for path in images)
    return serialized_result, codereturn


send_generated_cpp._manages_wmx3_interaction_slot = True


def classify_wmx3_result(wmx3_run: dict[str, Any]) -> str | None:
    """Map a remote response to the shared error taxonomy."""
    if wmx3_run.get("ok", False):
        return None

    status = str(wmx3_run.get("status", "")).strip().lower()
    build = wmx3_run.get("build") or {}
    run = wmx3_run.get("run") or {}
    if status == "timeout":
        return "wmx3_timeout"
    if build.get("returncode") not in (None, 0):
        return "wmx3_build"
    if run.get("returncode") not in (None, 0):
        return "wmx3_run"
    if wmx3_run.get("sha256_ok") is False:
        return "wmx3_integrity"
    return "wmx3_status"


def _with_error_kind(codereturn: str, error_kind: str) -> str:
    codereturn = (codereturn or "").strip()
    if re.search(r"(?im)^\s*error_kind\s*:", codereturn):
        return codereturn
    lines = codereturn.splitlines()
    if lines and re.match(r"(?i)^\s*status\s*:", lines[0]):
        lines.insert(1, f"error_kind: {error_kind}")
        return "\n".join(lines)
    prefix = f"status: error\nerror_kind: {error_kind}"
    return f"{prefix}\n{codereturn}" if codereturn else prefix


def _exception_outcome(exc: Exception) -> Wmx3ExecutionOutcome:
    detail = re.sub(r"\s+", " ", str(exc)).strip()
    if isinstance(exc, TimeoutError):
        status = "timeout"
        error_kind = "wmx3_timeout"
    elif isinstance(exc, ConnectionError):
        status = "error"
        error_kind = "wmx3_connection"
    elif isinstance(exc, ValueError) and "WMX3" in str(exc):
        status = "error"
        error_kind = "wmx3_configuration"
    else:
        status = "error"
        error_kind = "wmx3_transport"

    wmx3_run = {
        "ok": False,
        "status": status,
        "error_kind": error_kind,
        "transport_error": True,
        "error_type": type(exc).__name__,
        "error": detail,
    }
    codereturn = (
        f"status: {status}\n"
        f"error_kind: {error_kind}\n"
        f"exception_type: {type(exc).__name__}\n"
        f"exception: {detail}"
    )
    return Wmx3ExecutionOutcome(wmx3_run, codereturn, error_kind)


_WMX3_CALL_LOG_PATTERN = re.compile(r"^(\d+)_(?:success|failed)\.txt$")


def format_wmx3_call_log(
    wmx3_run: dict[str, Any],
    codereturn: str,
) -> str:
    """Render the complete durable text record for one WMX3 call."""
    timing = wmx3_run.get("timing") or {}
    timing_lines = []
    if timing:
        timing_lines = [
            f"wmx3.queue_position: {timing.get('queue_position')}",
            (
                "wmx3.queue_wait_seconds: "
                f"{float(timing.get('queue_wait_seconds') or 0.0):.6f}"
            ),
            (
                "wmx3.interaction_seconds: "
                f"{float(timing.get('interaction_seconds') or 0.0):.6f}"
            ),
        ]
        receiver_timing = timing.get("receiver") or {}
        for field in (
            "build_seconds",
            "run_seconds",
            "artifact_collection_seconds",
            "receiver_total_seconds",
        ):
            if receiver_timing.get(field) is not None:
                timing_lines.append(
                    f"wmx3.receiver_{field}: "
                    f"{float(receiver_timing[field]):.6f}"
                )
        timing_lines.append("")
    return "\n".join(timing_lines) + str(codereturn or "").rstrip() + "\n"


def save_wmx3_call_log(
    wmx3_run: dict[str, Any],
    codereturn: str,
    artifacts_dir: Path,
) -> Path:
    """Persist one complete WMX3 response in a numbered per-task text file."""
    log_dir = Path(artifacts_dir) / "wmx3_calls"
    log_dir.mkdir(parents=True, exist_ok=True)

    existing_sequences = [
        int(match.group(1))
        for path in log_dir.iterdir()
        if path.is_file()
        and (match := _WMX3_CALL_LOG_PATTERN.match(path.name)) is not None
    ]
    sequence = max(existing_sequences, default=0) + 1
    state = (
        "failed"
        if has_execution_error(codereturn) or not bool(wmx3_run.get("ok", False))
        else "success"
    )
    content = format_wmx3_call_log(wmx3_run, codereturn)

    while True:
        log_path = log_dir / f"{sequence:02d}_{state}.txt"
        try:
            with log_path.open("x", encoding="utf-8") as stream:
                stream.write(content)
            return log_path
        except FileExistsError:
            sequence += 1


def execute_wmx3_attempt(
    code: str,
    *,
    endpoint: tuple[str, int] | None,
    artifacts_dir: Path,
    send_code: SendCode | None = None,
    persist_call_log: bool = True,
) -> Wmx3ExecutionOutcome:
    """Execute one WMX3 attempt without allowing transport errors to escape."""
    sender = send_code or send_generated_cpp
    timing: dict[str, Any] | None = None
    try:
        resolved_endpoint = resolve_wmx3_endpoint(endpoint)
        if getattr(sender, "_manages_wmx3_interaction_slot", False):
            wmx3_run, codereturn = sender(
                code,
                endpoint=resolved_endpoint,
                artifacts_dir=Path(artifacts_dir),
            )
        else:
            with _wmx3_interaction_slot() as timing:
                wmx3_run, codereturn = sender(
                    code,
                    endpoint=resolved_endpoint,
                    artifacts_dir=Path(artifacts_dir),
                )
        if not isinstance(wmx3_run, dict):
            raise TypeError("WMX3 sender must return a result dictionary.")
    except Exception as exc:
        if timing is None:
            timing = getattr(exc, "_wmx3_interaction_timing", None)
        outcome = _exception_outcome(exc)
    else:
        wmx3_run = dict(wmx3_run)
        error_kind = classify_wmx3_result(wmx3_run)
        if error_kind is not None:
            wmx3_run["ok"] = False
            wmx3_run["error_kind"] = error_kind
            codereturn = _with_error_kind(codereturn, error_kind)
        outcome = Wmx3ExecutionOutcome(wmx3_run, codereturn, error_kind)

    if timing is not None:
        timed_run = dict(outcome.wmx3_run)
        combined_timing = dict(timed_run.get("timing") or {})
        combined_timing.update(timing)
        receiver_timing = timed_run.get("receiver_timing")
        if receiver_timing:
            combined_timing["receiver"] = receiver_timing
        timed_run["timing"] = combined_timing
        outcome = Wmx3ExecutionOutcome(
            timed_run,
            outcome.codereturn,
            outcome.error_kind,
        )

    if persist_call_log:
        save_wmx3_call_log(
            outcome.wmx3_run,
            outcome.codereturn,
            artifacts_dir,
        )
    return outcome


def validation_failure_outcome(
    validation_errors: list[str],
    *,
    error_kind: str,
) -> Wmx3ExecutionOutcome:
    """Create the same durable failure shape for every local validation gate."""
    errors = [str(error) for error in validation_errors]
    summary = "Task preparation validation failed:\n" + "\n".join(
        f"- {error}" for error in errors
    )
    codereturn = (
        "status: error\n"
        f"error_kind: {error_kind}\n"
        f"{summary}"
    )
    wmx3_run = {
        "ok": False,
        "status": "skipped",
        "skipped": True,
        "error_kind": error_kind,
        "reason": summary,
        "validation_errors": errors,
    }
    return Wmx3ExecutionOutcome(wmx3_run, codereturn, error_kind)


def execute_generated_cpp_pipeline(
    generated_code: str | None,
    validation_errors: list[str],
    *,
    artifacts_dir: Path,
    endpoint: tuple[str, int] | None = None,
    validation_error_kind: str = "cpp_structural_validation",
    task_id: int | None = None,
    agent_name: str | None = None,
    model_name: str | None = None,
    send_code: SendCode | None = None,
) -> Wmx3ExecutionOutcome:
    """Run the shared validation -> connect -> build -> run pipeline."""
    if validation_errors:
        return validation_failure_outcome(
            validation_errors,
            error_kind=validation_error_kind,
        )
    if generated_code is None or not generated_code.strip():
        return validation_failure_outcome(
            ["generated C++ code is missing or empty"],
            error_kind="cpp_missing",
        )

    structural_errors = validate_generated_cpp(generated_code)
    if structural_errors:
        return validation_failure_outcome(
            structural_errors,
            error_kind="cpp_structural_validation",
        )

    if task_id is not None and agent_name and model_name:
        try:
            from experiment.shared.userlib.eval_progress import report_progress

            report_progress(
                task_id,
                "validation",
                "C++ code is ready for the WMX3 scheduler",
                agent=agent_name,
                model=model_name,
            )
        except Exception:
            pass

    return execute_wmx3_attempt(
        generated_code,
        endpoint=endpoint,
        artifacts_dir=artifacts_dir,
        send_code=send_code,
    )


def _structured_codereturn_header(codereturn: str | None) -> str:
    """Exclude free-form stdout/stderr and returned-log bodies from parsing."""
    text = codereturn or ""
    section_markers = (
        "\n--- build.stdout ---",
        "\n--- build.stderr ---",
        "\n--- run.stdout ---",
        "\n--- run.stderr ---",
        "\n--- stdout ---",
        "\n--- stderr ---",
        "\nreturned_logs:",
        "\n--- returned.log:",
    )
    positions = [
        position
        for marker in section_markers
        if (position := text.find(marker)) >= 0
    ]
    return text[: min(positions)] if positions else text


def has_execution_error(codereturn: str | None) -> bool:
    """Apply one terminal success/failure rule across every experiment."""
    text = _structured_codereturn_header(codereturn)
    if re.search(r"(?im)^\s*error_kind\s*:\s*\S+", text):
        return True
    status_match = re.search(r"(?im)^\s*status\s*:\s*([^\s]+)", text)
    if status_match and status_match.group(1).lower() not in {"ok", "success"}:
        return True
    return bool(
        re.search(
            r"(?im)^\s*(?:build|run)\.returncode\s*:\s*(?!0\b)-?\d+",
            text,
        )
    )


_ERROR_PHASES = {
    "cpp_assembly_failure": "generation",
    "cpp_missing": "validation",
    "cpp_structural_validation": "validation",
    "duplicate_code_candidate": "validation",
    "native_tool_agent_failure": "generation",
    "retrieval_evidence_incomplete": "validation",
    "api_evidence_validation": "validation",
    "semantic_validation": "validation",
    "semantic_evaluator_infrastructure": "evaluation",
    "strict_metric_validation": "evaluation",
    "evaluator_infrastructure_error": "evaluation",
    "retry_exhausted": "evaluation",
    "api_evidence_exhausted": "validation",
    "wmx3_configuration": "configuration",
    "wmx3_connection": "connection",
    "wmx3_timeout": "timeout",
    "wmx3_transport": "transfer",
    "wmx3_integrity": "transfer",
    "wmx3_build": "build",
    "wmx3_run": "run",
    "runtime_error_marker": "run",
    "wmx3_status": "receiver",
}


def _codereturn_field(codereturn: str | None, field: str) -> str | None:
    header = _structured_codereturn_header(codereturn)
    match = re.search(
        rf"(?im)^\s*{re.escape(field)}\s*:\s*(.+?)\s*$",
        header,
    )
    return match.group(1).strip() if match else None


def _execution_error_message(
    wmx3_run: dict[str, Any],
    codereturn: str | None,
    error_kind: str | None,
) -> str:
    if wmx3_run.get("error"):
        return str(wmx3_run["error"])

    build = wmx3_run.get("build") or {}
    run = wmx3_run.get("run") or {}
    if error_kind == "wmx3_build":
        return str(build.get("stderr") or build.get("stdout") or codereturn or "")
    if error_kind in {"wmx3_run", "runtime_error_marker"}:
        return str(run.get("stderr") or run.get("stdout") or codereturn or "")
    if wmx3_run.get("reason"):
        return str(wmx3_run["reason"])
    return str(codereturn or "")


def build_execution_report(
    wmx3_run: dict[str, Any] | None,
    codereturn: str | None,
) -> dict[str, Any]:
    """Build the durable status object returned by every experiment."""
    run_data = dict(wmx3_run or {})
    if not run_data and not codereturn:
        return {
            "state": "not_run",
            "ok": False,
            "phase": "not_started",
            "status": None,
            "error_kind": None,
            "error": None,
            "summary": None,
            "build": None,
            "run": None,
            "timing": None,
            "logs": [],
            "images": [],
            "artifacts": [],
        }

    error_kind = (
        run_data.get("error_kind")
        or _codereturn_field(codereturn, "error_kind")
    )
    failed = has_execution_error(codereturn) or not bool(run_data.get("ok", False))
    if failed and error_kind is None:
        error_kind = classify_wmx3_result(run_data) if run_data else "wmx3_status"
    ok = not failed
    phase = "completed" if ok else _ERROR_PHASES.get(
        str(error_kind),
        "unknown",
    )
    status = (
        run_data.get("status")
        or _codereturn_field(codereturn, "status")
    )
    error = None
    if not ok:
        error = {
            "kind": error_kind,
            "message": _execution_error_message(
                run_data,
                codereturn,
                str(error_kind) if error_kind is not None else None,
            ),
        }

    return {
        "state": "succeeded" if ok else "failed",
        "ok": ok,
        "phase": phase,
        "status": status,
        "error_kind": error_kind,
        "error": error,
        "summary": codereturn,
        "sha256_ok": run_data.get("sha256_ok"),
        "build": run_data.get("build"),
        "run": run_data.get("run"),
        "timing": run_data.get("timing"),
        "logs": list(run_data.get("logs") or []),
        "images": list(
            run_data.get("images")
            or run_data.get("generated_plots")
            or []
        ),
        "artifacts": list(run_data.get("artifacts") or []),
    }


def save_task_outputs(
    result: dict[str, Any],
    task_dir: Path,
    codereturn: str | None = None,
    *,
    program_already_persisted: bool = False,
) -> None:
    """Persist the same final artifact contract for every experiment."""
    task_dir = Path(task_dir)
    task_dir.mkdir(parents=True, exist_ok=True)

    source_suffix = ".cpp"
    program_path = task_dir / "Program.cpp"

    generated_code = result.get("generated_code")
    code = None
    if generated_code is not None:
        code = str(generated_code).rstrip() + "\n"
        if not program_already_persisted:
            program_path.write_text(code, encoding="utf-8")
    elif result.get("generation_enabled") and not program_already_persisted:
        program_path.unlink(missing_ok=True)

    retry_history_path = task_dir / "retry_history.json"
    correction = result.get("correction") or {}
    if correction.get("history"):
        retry_history_path.write_text(
            json.dumps(
                {
                    "max_correction_attempts": correction.get("max_attempts"),
                    "correction_attempts_used": correction.get("attempts_used"),
                    "correction_history": correction.get("history"),
                    "wmx3_attempts": result.get("wmx3_attempts", []),
                },
                ensure_ascii=False,
                indent=2,
                default=str,
            )
            + "\n",
            encoding="utf-8",
        )
    else:
        retry_history_path.unlink(missing_ok=True)

    execution_report = build_execution_report(
        result.get("wmx3_run"),
        codereturn,
    )
    attempts = list(result.get("wmx3_attempts") or [])
    if attempts:
        execution_report["attempts"] = attempts
    execution_report["attempt_count"] = len(attempts)
    execution_report["candidate_count"] = len(attempts)
    if correction:
        execution_report["correction"] = correction
        max_attempts = correction.get("max_attempts")
        if isinstance(max_attempts, int) and not isinstance(max_attempts, bool):
            execution_report["max_candidate_count"] = max_attempts + 1
    for key in (
        "method_version",
        "acceptance",
        "semantic_review",
        "session_metrics",
        "terminal_status",
        "strict_verdict",
        "mceval_metrics",
        "semantic_validation",
        "api_requirement_gate",
        "oracle_guided_metric_feedback",
        "candidate_baseline_sample_ids",
        "active_reference_sample_ids",
        "authoritative_api_evidence_ids",
    ):
        if key in result:
            execution_report[key] = result.get(key)
    terminal_status = result.get("terminal_status")
    strict_verdict = result.get("strict_verdict")
    strict_ok = bool(
        isinstance(strict_verdict, dict) and strict_verdict.get("ok") is True
    )
    if terminal_status == "strict_success" and not strict_ok:
        terminal_status = "invalid_strict_success"
        execution_report["terminal_status"] = terminal_status
    strict_success = (
        terminal_status == "strict_success" and strict_ok
    )
    execution_report["strict_success"] = strict_success
    has_strict_contract = (
        "strict_verdict" in result or "terminal_status" in result
    )
    if has_strict_contract and not strict_success:
        execution_report["state"] = "failed"
        execution_report["ok"] = False
        execution_report["phase"] = "evaluation"
        if not execution_report.get("error_kind"):
            execution_report["error_kind"] = (
                "strict_contract_inconsistent"
                if terminal_status == "invalid_strict_success"
                else str(terminal_status or "strict_validation_failed")
            )
        if not execution_report.get("error"):
            execution_report["error"] = {
                "kind": execution_report["error_kind"],
                "message": (
                    "The final candidate did not satisfy the strict MCEVAL "
                    "execution, schema, endpoint, and DTW contract."
                ),
            }
    execution_report.setdefault(
        "oracle_guided_metric_feedback",
        bool(result.get("oracle_guided_metric_feedback", False)),
    )
    result["execution"] = execution_report
    (task_dir / "execution_report.json").write_text(
        json.dumps(
            execution_report,
            ensure_ascii=False,
            indent=2,
            default=str,
        )
        + "\n",
        encoding="utf-8",
    )

    if codereturn is not None:
        final_state = (
            "success"
            if has_strict_contract and strict_success
            else "failed"
            if has_strict_contract or has_execution_error(codereturn)
            else "success"
        )
        stale_state = "success" if final_state == "failed" else "failed"
        (task_dir / f"snippet_final_{stale_state}{source_suffix}").unlink(
            missing_ok=True
        )
        (task_dir / f"result_final_{stale_state}.txt").unlink(missing_ok=True)
        if code is not None:
            (task_dir / f"snippet_final_{final_state}{source_suffix}").write_text(
                code,
                encoding="utf-8",
            )
        else:
            (task_dir / f"snippet_final_{final_state}{source_suffix}").unlink(
                missing_ok=True
            )
        (task_dir / f"result_final_{final_state}.txt").write_text(
            codereturn,
            encoding="utf-8",
        )

    print(f"end: artifacts saved to {task_dir}", flush=True)


def execute_and_save_generated_cpp(
    result: dict[str, Any],
    generated_code: str | None,
    validation_errors: list[str],
    *,
    task_dir: Path,
    endpoint: tuple[str, int] | None = None,
    validation_error_kind: str = "cpp_structural_validation",
    task_id: int | None = None,
    agent_name: str | None = None,
    model_name: str | None = None,
    send_code: SendCode | None = None,
) -> Wmx3ExecutionOutcome:
    """Execute the shared pipeline, update the result, and persist final state."""
    outcome = execute_generated_cpp_pipeline(
        generated_code,
        validation_errors,
        artifacts_dir=task_dir,
        endpoint=endpoint,
        validation_error_kind=validation_error_kind,
        task_id=task_id,
        agent_name=agent_name,
        model_name=model_name,
        send_code=send_code,
    )
    result["wmx3_run"] = outcome.wmx3_run
    result["execution"] = outcome.execution_report
    save_task_outputs(result, task_dir, outcome.codereturn)
    return outcome
