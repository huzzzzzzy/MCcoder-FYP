from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from typing import Any

import pytest

from experiment.M2.implementation.mccoder.src.app_MCCoder_M2_eval import SPEC
from experiment.M2.implementation.mccoder.src.execution_events import ExecutionEventStore
from experiment.M2.implementation.mccoder.src.wmx3_bridge import Wmx3SubmitBridge


def _replace_region(template: str, name: str, content: str) -> str:
    pattern = re.compile(
        rf"(?ms)^(?P<indent>[ \t]*)// <{name}>\s*$.*?"
        rf"^(?P=indent)// </{name}>\s*$"
    )

    def replacement(match: re.Match[str]) -> str:
        indent = match.group("indent")
        body = "\n".join(indent + line if line else "" for line in content.splitlines())
        return f"{indent}// <{name}>\n{body}\n{indent}// </{name}>"

    output, count = pattern.subn(replacement, template)
    assert count == 1
    return output.rstrip() + "\n"


def _program(template: str, label: str) -> str:
    return _replace_region(template, "TASK_BODY", f'CheckCoreMotion(0, "{label}");')


def _success() -> tuple[dict[str, Any], str]:
    return (
        {
            "ok": True,
            "status": "success",
            "sha256_ok": True,
            "build": {"returncode": 0, "stdout": "built", "stderr": ""},
            "run": {"returncode": 0, "stdout": "ran", "stderr": ""},
        },
        "status: success\nbuild.returncode: 0\nrun.returncode: 0",
    )


def _build_failure() -> tuple[dict[str, Any], str]:
    return (
        {
            "ok": False,
            "status": "error",
            "sha256_ok": True,
            "build": {"returncode": 1, "stdout": "", "stderr": "compiler diagnostic"},
            "run": None,
        },
        "status: error\nbuild.returncode: 1\nbuild.stderr: compiler diagnostic",
    )


def _sender(event_path: Path, *responses: tuple[dict[str, Any], str]):
    pending = list(responses)
    calls: list[str] = []

    def send(code: str, **_kwargs: Any) -> tuple[dict[str, Any], str]:
        records = [json.loads(line) for line in event_path.read_text().splitlines()]
        assert records[-1]["type"] == "wmx3/attempt-start"
        calls.append(code)
        return pending.pop(0)

    send.calls = calls  # type: ignore[attr-defined]
    return send


def _bridge(
    task_dir: Path,
    sender: Any,
    *,
    max_corrections: int = 2,
    prior_attempts: list[dict[str, Any]] | None = None,
) -> Wmx3SubmitBridge:
    return Wmx3SubmitBridge(
        task_id=1,
        agent_name="m2",
        model_name="deepseek-v4-flash",
        task_dir=task_dir,
        max_correction_attempts=max_corrections,
        event_store=ExecutionEventStore(task_dir),
        send_code=sender,
        prior_attempts=prior_attempts,
    )


@pytest.fixture
def bridge_workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    template = SPEC.template_path.read_text(encoding="utf-8")
    return tmp_path, template


def test_bridge_sends_exact_disk_bytes_and_is_idempotent(bridge_workspace):
    task_dir, template = bridge_workspace
    code = _program(template, "success")
    program_path = task_dir / "Program.cpp"
    program_path.write_text(code, encoding="utf-8", newline="\n")
    event_path = task_dir / "execution_events.jsonl"
    sender = _sender(event_path, _success())
    bridge = _bridge(task_dir, sender)
    digest = hashlib.sha256(program_path.read_bytes()).hexdigest()

    first = bridge.submit(attempt_id="call-submit", expected_sha256=digest)
    second = bridge.submit(attempt_id="call-submit", expected_sha256=digest)

    assert first == second
    assert first["status"] == "success"
    assert sender.calls == [code]  # type: ignore[attr-defined]
    with pytest.raises(ValueError, match="different expected_sha256"):
        bridge.submit(attempt_id="call-submit", expected_sha256="0" * 64)


def test_bridge_does_not_apply_template_semantic_validation(bridge_workspace):
    task_dir, _template = bridge_workspace
    code = "arbitrary source without M2 regions or metadata\n"
    program_path = task_dir / "Program.cpp"
    program_path.write_text(code, encoding="utf-8", newline="\n")
    sender = _sender(task_dir / "execution_events.jsonl", _success())
    bridge = _bridge(task_dir, sender)

    result = bridge.submit(
        attempt_id="arbitrary-source",
        expected_sha256=hashlib.sha256(program_path.read_bytes()).hexdigest(),
    )

    assert result["status"] == "success"
    assert sender.calls == [code]  # type: ignore[attr-defined]


def test_bridge_returns_repairable_result_then_succeeds_with_new_code(bridge_workspace):
    task_dir, template = bridge_workspace
    first = _program(template, "first")
    repaired = _program(template, "repaired")
    program_path = task_dir / "Program.cpp"
    program_path.write_text(first, encoding="utf-8", newline="\n")
    sender = _sender(task_dir / "execution_events.jsonl", _build_failure(), _success())
    bridge = _bridge(task_dir, sender)

    failed = bridge.submit(
        attempt_id="call-submit-1",
        expected_sha256=hashlib.sha256(program_path.read_bytes()).hexdigest(),
    )
    assert failed["status"] == "repairable_failure"
    assert failed["repairable"] is True
    assert "compiler diagnostic" in failed["content"]

    program_path.write_text(repaired, encoding="utf-8", newline="\n")
    succeeded = bridge.submit(
        attempt_id="call-submit-2",
        expected_sha256=hashlib.sha256(program_path.read_bytes()).hexdigest(),
    )
    assert succeeded["status"] == "success"
    snapshot = bridge.snapshot()
    assert [attempt["code"] for attempt in snapshot["attempts"]] == [first, repaired]
    assert sender.calls == [first, repaired]  # type: ignore[attr-defined]


def test_bridge_blocks_divergent_preflight_and_duplicate_sha(bridge_workspace):
    task_dir, template = bridge_workspace
    code = _program(template, "duplicate")
    program_path = task_dir / "Program.cpp"
    program_path.write_text(code, encoding="utf-8", newline="\n")
    sender = _sender(task_dir / "execution_events.jsonl", _build_failure())
    bridge = _bridge(task_dir, sender)

    divergent = bridge.submit(
        attempt_id="diverged",
        expected_sha256="0" * 64,
    )
    assert divergent["status"] == "rejected"
    assert divergent["error_kind"] == "workspace_diverged"
    assert sender.calls == []  # type: ignore[attr-defined]

    digest = hashlib.sha256(program_path.read_bytes()).hexdigest()
    first = bridge.submit(attempt_id="first", expected_sha256=digest)
    assert first["status"] == "repairable_failure"
    duplicate = bridge.submit(attempt_id="second", expected_sha256=digest)
    assert duplicate["status"] == "terminal_failure"
    assert duplicate["error_kind"] == "duplicate_code_candidate"
    assert sender.calls == [code]  # type: ignore[attr-defined]
    assert bridge.snapshot()["duplicate_code_sha"] == digest


def test_bridge_restores_prior_failure_and_refuses_unchanged_resubmit(
    bridge_workspace,
):
    task_dir, template = bridge_workspace
    code = _program(template, "persisted failure")
    program_path = task_dir / "Program.cpp"
    program_path.write_text(code, encoding="utf-8", newline="\n")
    digest = hashlib.sha256(program_path.read_bytes()).hexdigest()
    prior_run, prior_codereturn = _build_failure()
    prior_attempt = {
        "attempt_id": "persisted-submit",
        "candidate_index": 0,
        "code": code,
        "code_sha256": digest,
        "bytes": len(program_path.read_bytes()),
        "ok": False,
        "error_kind": "wmx3_build",
        "wmx3_run": prior_run,
        "codereturn": prior_codereturn,
    }
    sender = _sender(task_dir / "execution_events.jsonl")
    bridge = _bridge(
        task_dir,
        sender,
        prior_attempts=[prior_attempt],
    )

    duplicate = bridge.submit(
        attempt_id="continued-submit",
        expected_sha256=digest,
    )

    assert duplicate["status"] == "terminal_failure"
    assert duplicate["error_kind"] == "duplicate_code_candidate"
    assert sender.calls == []  # type: ignore[attr-defined]
    assert bridge.snapshot()["attempts"] == [prior_attempt]
