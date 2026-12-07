"""Read the supplied task, code and saved output directly; never read GT."""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path, PurePosixPath
from typing import Any


def canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def read_bytes(path: Path, limit: int) -> bytes:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular evidence file: {path.name}")
    if path.stat().st_size > limit:
        raise ValueError(f"Evidence file exceeds configured byte limit: {path.name}")
    return path.read_bytes()


def task_payload(value: dict[str, Any]) -> dict[str, Any]:
    # Extra fields in supplied JSON never enter model context.
    task_id, instruction = value.get("TaskId"), value.get("Instruction")
    if type(task_id) is not int or task_id < 1:
        raise ValueError("TaskId must be a positive integer")
    if not isinstance(instruction, str) or not instruction.strip():
        raise ValueError("Instruction must be nonempty text")
    return {"TaskId": task_id, "Instruction": instruction}


@dataclass
class RunEvidence:
    task: dict[str, Any]
    source_dir: Path
    manifest: dict[str, Any]
    texts: dict[str, str]
    logs: dict[str, str]
    execution: dict[str, Any]

    def snapshot(self, output: Path) -> None:
        """Publish only reviewed inputs, not a copy of the entire run folder."""
        write_json(output / "task.json", self.task)
        write_json(output / "evidence_manifest.json", self.manifest)
        write_json(output / "execution.json", self.execution)
        text_dir = output / "evidence"
        text_dir.mkdir(parents=True, exist_ok=True)
        for name, value in self.texts.items():
            (text_dir / f"{name}.txt").write_bytes(value.encode("utf-8"))
        for name, value in self.logs.items():
            (text_dir / f"{name}.tsv").write_bytes(value.encode("utf-8"))


def collect_evidence(task: dict[str, Any], source_dir: Path, *, max_source_bytes: int) -> RunEvidence:
    task = task_payload(task)
    source = Path(source_dir).expanduser().resolve(strict=True)
    event_path = source / "execution_events.jsonl"
    events = []
    if event_path.exists():
        events = [json.loads(line) for line in read_bytes(event_path, max_source_bytes).decode("utf-8").splitlines()
                  if line.strip()]
        if any(not isinstance(event, dict) for event in events):
            raise ValueError("Execution event records must be objects")
    starts = [e for e in events if e.get("type") == "task/start"]
    source_id = starts[0].get("data", {}).get("task_id") if starts else None
    manifest: dict[str, Any] = {
        "schema_version": 1, "task_id": task["TaskId"], "source_task_id": source_id,
        "source_directory": str(source),
        "input_policy": "supplied task, Program.cpp, local logs and saved execution feedback",
        "reference_or_grade_loaded": False, "warnings": [], "artifacts": [],
    }
    results = [e for e in events if e.get("type") == "wmx3/result"]
    data = results[-1].get("data", {}) if results else {}
    run = data.get("wmx3_run") or {}
    if not run and (source / "execution_report.json").exists():
        report = json.loads(read_bytes(source / "execution_report.json", max_source_bytes))
        # Only project process feedback. Strict/semantic grades never enter context.
        run = {key: report.get(key) for key in ("build", "run", "logs")}
    texts = {}
    if (source / "Program.cpp").exists():
        texts["program"] = read_bytes(source / "Program.cpp", max_source_bytes).decode("utf-8-sig")
    stages = {}
    for stage in ("build", "run"):
        info = run.get(stage) or {}
        stages[stage] = {k: info[k] for k in ("returncode", "elapsed_seconds") if k in info}
        for stream in ("stdout", "stderr"):
            value = info.get(stream, "")
            if not isinstance(value, str):
                raise ValueError("Execution output must be text")
            texts[f"{stage}_{stream}"] = value
    successful = data.get("ok") is not False and all(type(stages[s].get("returncode")) is int and
                                                     stages[s]["returncode"] == 0 for s in stages)
    failed = data.get("ok") is False or any(type(stages[s].get("returncode")) is int and
                                            stages[s]["returncode"] != 0 for s in stages)
    execution = {"status": "succeeded" if successful else "failed" if failed else "unknown",
                 "successful_execution": successful, "attempt_id": data.get("attempt_id"),
                 "build": stages["build"], "run": stages["run"],
                 "error_kind": data.get("error_kind"),
                 "scope": "Process/build status only; behavioral requirements need separate evidence."}
    logs = {}
    entries = list(run.get("logs") or [])
    if (source / "wmx3_task_log.txt").exists() and not any(
            isinstance(entry, dict) and entry.get("relative_path") == "wmx3_task_log.txt" for entry in entries):
        entries.append({"relative_path": "wmx3_task_log.txt"})
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("Invalid returned-log record")
        relative, content = entry.get("relative_path"), entry.get("content")
        if not isinstance(relative, str) or PurePosixPath(relative).is_absolute() or \
                ".." in PurePosixPath(relative).parts or "\\" in relative:
            raise ValueError("Unsafe returned-log path")
        saved = source / relative
        if saved.exists():
            if not saved.resolve().is_relative_to(source):
                raise ValueError("Returned log escapes source directory")
            content = read_bytes(saved, max_source_bytes).decode("utf-8-sig")
        if not isinstance(content, str):
            manifest["warnings"].append(f"{relative}: no saved text available; excluded")
            continue
        if len(content.encode("utf-8")) > max_source_bytes:
            raise ValueError("Log exceeds source limit")
        log_id = f"log{len(logs) + 1}"
        logs[log_id] = content
        manifest["artifacts"].append({"id": log_id, "relative_path": relative,
                                      "bytes": len(content.encode("utf-8"))})
    for name, text in texts.items():
        manifest["artifacts"].append({"id": name, "bytes": len(text.encode("utf-8"))})
    if not logs:
        manifest["warnings"].append("No returned numeric logs; runtime behavior may be unobservable.")
    if not texts.get("program") and not failed:
        execution["status"] = "not_submitted"
    return RunEvidence(task, source, manifest, texts, logs, execution)
