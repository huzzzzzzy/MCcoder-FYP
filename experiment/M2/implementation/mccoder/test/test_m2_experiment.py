from __future__ import annotations

from dataclasses import replace
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
import os
from pathlib import Path
import re
from threading import Thread
from types import SimpleNamespace
from typing import Any
from urllib.request import Request, urlopen

import pytest

import evaluation_core as eval_test
from experiment.M2.implementation.mccoder.src.app_MCCoder_M2_eval import SPEC
from experiment.M2.implementation.mccoder.src.execution_events import ExecutionEventStore
from experiment.M2.implementation.mccoder.src.m2_experiment import (
    M2_HARNESS_ROOT,
    M2Experiment,
    _replay_program_mutations,
)


def _replace_region(template: str, name: str, content: str) -> str:
    pattern = re.compile(
        rf"(?ms)^(?P<indent>[ \t]*)// <{name}>\s*$.*?"
        rf"^(?P=indent)// </{name}>\s*$"
    )

    def replacement(match: re.Match[str]) -> str:
        indent = match.group("indent")
        body = "\n".join(
            indent + line if line else "" for line in content.splitlines()
        )
        middle = "\n" + body if body else ""
        return f"{indent}// <{name}>{middle}\n{indent}// </{name}>"

    output, count = pattern.subn(replacement, template)
    assert count == 1
    return output


def _valid_program(template: str, label: str) -> str:
    code = _replace_region(
        template,
        "TASK_METADATA",
        "const std::vector<int> Axes{0};\n"
        "const std::vector<IoBitAddress> IOInputs{};\n"
        "const std::vector<IoBitAddress> IOOutputs{};",
    )
    code = _replace_region(code, "TASK_BODY", f'CheckCoreMotion(0, "{label}");')
    return code.rstrip() + "\n"


def test_replay_preserves_write_bytes_and_supports_replace_all():
    written = "repeat repeat repeat\r\n"
    records = [
        {"type": "session"},
        {
            "type": "assistant/message",
            "data": {
                "message": {
                    "content": [
                        {
                            "type": "tool-call",
                            "id": "write-raw",
                            "name": "write",
                            "arguments": {
                                "file_path": "Program.cpp",
                                "content": written,
                            },
                        }
                    ]
                }
            },
        },
        {"type": "tool/result", "data": {"callId": "write-raw", "isError": False}},
        {
            "type": "assistant/message",
            "data": {
                "message": {
                    "content": [
                        {
                            "type": "tool-call",
                            "id": "edit-all",
                            "name": "edit",
                            "arguments": {
                                "file_path": "Program.cpp",
                                "old_string": "repeat",
                                "new_string": "changed",
                                "replace_all": True,
                            },
                        }
                    ]
                }
            },
        },
        {"type": "tool/result", "data": {"callId": "edit-all", "isError": False}},
    ]

    digest, mutation_count = _replay_program_mutations(records, "starter\n")

    expected = "changed changed changed\r\n".encode("utf-8")
    assert digest == hashlib.sha256(expected).hexdigest()
    assert mutation_count == 2


def _tool_events(submit_count: int = 1) -> list[dict[str, Any]]:
    return [
        {
            "type": "assistant/message",
            "data": {
                "turn": 1,
                "step": 1,
                "usage": {"inputTokens": 100, "outputTokens": 20},
                "message": {
                    "content": [
                        {
                            "type": "tool-call",
                            "id": "call-grep",
                            "name": "grep",
                            "arguments": '{"pattern":"StartPos"}',
                        }
                    ]
                },
            },
        },
        {"type": "tool/call", "data": {"callId": "call-grep", "name": "grep"}},
        {"type": "tool/result", "data": {"callId": "call-grep", "isError": False}},
        *[
            event
            for index in range(submit_count)
            for event in (
                {
                    "type": "assistant/message",
                    "data": {
                        "turn": 1,
                        "step": index + 2,
                        "usage": {"inputTokens": 120, "outputTokens": 1},
                        "message": {
                            "content": [
                                {
                                    "type": "tool-call",
                                    "id": f"call-write-{index}",
                                    "name": "write",
                                    "arguments": "{}",
                                },
                                {
                                    "type": "tool-call",
                                    "id": f"call-submit-{index}",
                                    "name": "wmx3_submit",
                                    "arguments": "{}",
                                },
                            ]
                        },
                    },
                },
                {
                    "type": "tool/call",
                    "data": {"callId": f"call-write-{index}", "name": "write"},
                },
                {
                    "type": "tool/result",
                    "data": {"callId": f"call-write-{index}", "isError": False},
                },
                {
                    "type": "tool/call",
                    "data": {
                        "callId": f"call-submit-{index}",
                        "name": "wmx3_submit",
                    },
                },
                {
                    "type": "tool/result",
                    "data": {"callId": f"call-submit-{index}", "isError": False},
                },
            )
        ],
        {
            "type": "turn/end",
            "data": {"turn": 1, "reason": {"kind": "completed"}},
        },
    ]


class _ScriptedSession:
    def __init__(self, harness: "_ScriptedHarness", session_id: str) -> None:
        self.harness = harness
        self.id = session_id
        self.prompts: list[str] = []

    def run(self, prompt: str) -> SimpleNamespace:
        self.prompts.append(prompt)
        first_action = self.harness.actions[0]
        explicit_events = first_action.get("events")
        submitted = 0
        last_action = first_action
        while self.harness.actions:
            action = self.harness.actions.pop(0)
            last_action = action
            code = action.get("code")
            if code is None:
                break
            program_path = Path(self.harness.kwargs["cwd"]) / "Program.cpp"
            program_path.write_text(code, encoding="utf-8", newline="\n")
            attempt_id = action.get("attempt_id", f"call-submit-{submitted}")
            payload = json.dumps(
                {
                    "schema_version": 1,
                    "attempt_id": attempt_id,
                    "expected_sha256": hashlib.sha256(
                        program_path.read_bytes()
                    ).hexdigest(),
                }
            ).encode("utf-8")
            request = Request(
                self.harness.kwargs["env"]["M2_WMX3_BRIDGE_URL"],
                data=payload,
                headers={
                    "Authorization": "Bearer "
                    + self.harness.kwargs["env"]["M2_WMX3_BRIDGE_TOKEN"],
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            with urlopen(request, timeout=10) as response:
                bridge_result = json.loads(response.read())
            action["bridge_result"] = bridge_result
            submitted += 1
            if bridge_result["status"] in {"success", "terminal_failure"}:
                break
        return SimpleNamespace(
            session_id=self.id,
            final_response=last_action.get("final_response", ""),
            finish_reason=last_action.get("finish_reason", "completed"),
            events=list(explicit_events or _tool_events(submitted)),
        )


class _ScriptedHarness:
    def __init__(self, actions: list[dict[str, Any]], kwargs: dict[str, Any]) -> None:
        self.actions = actions
        self.kwargs = kwargs
        self.sessions: list[_ScriptedSession] = []
        self.closed = False

    def start_session(self, session_id: str) -> _ScriptedSession:
        session = _ScriptedSession(self, session_id)
        self.sessions.append(session)
        return session

    def close(self) -> None:
        self.closed = True


class _HarnessFactory:
    def __init__(self, actions: list[dict[str, Any]]) -> None:
        self.actions = list(actions)
        self.instances: list[_ScriptedHarness] = []

    def __call__(self, **kwargs: Any) -> _ScriptedHarness:
        harness = _ScriptedHarness(self.actions, kwargs)
        self.instances.append(harness)
        return harness


class _VectorSearcher:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str, int]] = []
        self.closed = False

    def search(
        self,
        query: str,
        *,
        collection: str,
        top_k: int,
    ) -> dict[str, Any]:
        self.calls.append((query, collection, top_k))
        return {
            "schema_version": 1,
            "query": query,
            "collection": collection,
            "top_k": top_k,
            "searched_collections": ["api_symbols"],
            "hits": [
                {
                    "rank": 1,
                    "id": "fixture-start-pos",
                    "collection_key": "api_symbols",
                    "distance": 0.125,
                    "read_path": (
                        "wmx3_kb/grep_docs/api/wmx3Api/Motion/StartPos.md"
                    ),
                    "start_line": 1,
                    "end_line": 40,
                    "excerpt": "StartPos API fixture evidence",
                    "excerpt_truncated": False,
                    "metadata": {"collection_key": "api_symbols"},
                }
            ],
        }

    def close(self) -> None:
        self.closed = True


def _sender(*responses: tuple[dict[str, Any], str]):
    pending = list(responses)
    calls: list[dict[str, Any]] = []

    def send(code: str, **kwargs: Any) -> tuple[dict[str, Any], str]:
        calls.append({"code": code, **kwargs})
        return pending.pop(0)

    send.calls = calls  # type: ignore[attr-defined]
    return send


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
            "build": {
                "returncode": 1,
                "stdout": "",
                "stderr": "compiler diagnostic",
            },
            "run": None,
        },
        "status: error\nbuild.returncode: 1\nbuild.stderr: compiler diagnostic",
    )


def _tools_sse(calls: list[tuple[str, str, dict[str, Any]]]) -> bytes:
    assert calls
    chunks = [
        {
            "choices": [
                {
                    "index": 0,
                    "delta": {
                        "role": "assistant",
                        "reasoning_content": "mock reasoning for "
                        + ", ".join(name for _, name, _ in calls),
                    },
                    "finish_reason": None,
                }
            ]
        },
        {
            "choices": [
                {
                    "index": 0,
                    "delta": {
                        "tool_calls": [
                            {
                                "index": index,
                                "id": call_id,
                                "type": "function",
                                "function": {
                                    "name": name,
                                    "arguments": json.dumps(arguments),
                                },
                            }
                            for index, (call_id, name, arguments) in enumerate(calls)
                        ]
                    },
                    "finish_reason": "tool_calls",
                }
            ],
            "usage": {"prompt_tokens": 100, "completion_tokens": 10},
        },
    ]
    return (
        "".join(f"data: {json.dumps(chunk)}\n\n" for chunk in chunks)
        + "data: [DONE]\n\n"
    ).encode("utf-8")


def _tool_sse(call_id: str, name: str, arguments: dict[str, Any]) -> bytes:
    return _tools_sse([(call_id, name, arguments)])


def _text_sse(
    text: str,
    *,
    prompt_tokens: int = 120,
    completion_tokens: int = 5,
    include_done: bool = True,
    include_usage: bool = True,
    finish_reason: str | None = "stop",
) -> bytes:
    chunks = [
        {
            "choices": [
                {
                    "index": 0,
                    "delta": {
                        "role": "assistant",
                        "reasoning_content": "mock final reasoning",
                    },
                    "finish_reason": None,
                }
            ]
        },
        {
            "choices": [
                {
                    "index": 0,
                    "delta": {"content": text},
                    "finish_reason": finish_reason,
                }
            ],
            **(
                {
                    "usage": {
                        "prompt_tokens": prompt_tokens,
                        "completion_tokens": completion_tokens,
                    }
                }
                if include_usage
                else {}
            ),
        },
    ]
    body = "".join(f"data: {json.dumps(chunk)}\n\n" for chunk in chunks)
    if include_done:
        body += "data: [DONE]\n\n"
    return body.encode("utf-8")


def _wire_message_text(message: dict[str, Any]) -> str:
    content = message.get("content")
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""
    return "".join(
        str(block.get("text") or "")
        for block in content
        if isinstance(block, dict) and block.get("type") == "text"
    )


def _is_compaction_request(payload: dict[str, Any]) -> bool:
    return any(
        "You are now acting as a compaction engine" in _wire_message_text(message)
        for message in payload.get("messages", [])
        if isinstance(message, dict)
    )


def _make_blocked_continuation_fixture(
    prepared: Any,
    *,
    legacy_workspace: bool = False,
    session_events: list[dict[str, Any]] | None = None,
) -> None:
    """Persist the minimum internally consistent failed Harness Turn."""
    if legacy_workspace:
        event_path = prepared.task_dir / "execution_events.jsonl"
        start = json.loads(event_path.read_text(encoding="utf-8").splitlines()[0])
        start["data"].pop("workspace_protocol_version", None)
        start["data"].pop("template_source_path", None)
        start["data"].pop("template_snapshot_path", None)
        start["data"].pop("program_path", None)
        start["data"].pop("template_bytes", None)
        start["data"].pop("initial_program_sha256", None)
        start["data"]["runtime_fingerprint"] = dict(
            start["data"]["runtime_fingerprint"]
        )
        start["data"]["runtime_fingerprint"]["tool_agent_prompt"] = "legacy-prompt"
        start["data"]["runtime_fingerprint"]["tool_plugin"] = "legacy-plugin"
        event_path.write_text(json.dumps(start) + "\n", encoding="utf-8")
        event_store = ExecutionEventStore(prepared.task_dir, resume_existing=True)
    else:
        event_store = prepared.event_store

    supplied = list(session_events or [
        {
            "type": "assistant/message",
            "data": {
                "turn": 1,
                "step": 1,
                "message": {"role": "assistant", "content": []},
            },
        }
    ])
    records: list[dict[str, Any]] = [
        {
            "type": "session",
            "version": 0,
            "id": f"m2-task{prepared.task_id}-blocked",
            "createdAt": 1,
            "cwd": str(prepared.task_dir),
            "delegationDepth": 0,
        }
    ]
    for seq, source in enumerate(supplied, 1):
        event = dict(source)
        event["seq"] = seq
        event["time"] = seq + 1
        records.append(event)
    records.append(
        {
            "type": "turn/end",
            "seq": len(supplied) + 1,
            "time": len(supplied) + 2,
            "data": {"turn": 1, "reason": {"kind": "blocked"}},
        }
    )
    session_dir = prepared.task_dir / "harness_sessions" / "blocked"
    session_dir.mkdir(parents=True)
    (session_dir / "session.jsonl").write_text(
        "".join(json.dumps(record) + "\n" for record in records),
        encoding="utf-8",
    )
    model_calls = sum(event.get("type") == "assistant/message" for event in supplied)
    tool_calls = sum(event.get("type") == "tool/call" for event in supplied)
    tool_results = sum(event.get("type") == "tool/result" for event in supplied)
    event_store.append(
        "harness/turn-result",
        {
            "phase": "native_tool_loop",
            "finish_reason": "blocked",
            "metrics": {
                "event_count": len(supplied) + 1,
                "main_model_calls": model_calls,
                "main_model_input_tokens": 0,
                "main_model_output_tokens": 0,
                "main_model_usage_missing_calls": model_calls,
                "tool_calls": tool_calls,
                "tool_results": tool_results,
                "compaction_count": 0,
                "compaction_input_tokens": 0,
                "compaction_output_tokens": 0,
                "compaction_usage_missing_calls": 0,
            },
            "elapsed_seconds": 0.1,
        },
    )
    event_store.append(
        "task/end",
        {"status": "failed", "error_kind": "harness_agent_failure"},
    )
    (prepared.task_dir / "result_final_failed.txt").write_text(
        "status: error\nerror_kind: harness_agent_failure\n",
        encoding="utf-8",
    )


def test_continuation_rejects_source_plugin_fingerprint(experiment_factory):
    experiment, _ = experiment_factory([])
    instruction = "resume after separating the Harness checkout"
    prepared = experiment.prepare_task(
        18,
        instruction,
        1,
        llm_provider="deepseek",
    )
    event_path = prepared.task_dir / "execution_events.jsonl"
    lines = event_path.read_text(encoding="utf-8").splitlines()
    start = json.loads(lines[0])
    previous = "ff5e2e68847b8c8bac3f4769275489c711a5e21a2f267cf2826f0c23b395df4d"
    start["data"]["runtime_fingerprint"]["tool_plugin"] = previous
    lines[0] = json.dumps(start)
    event_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    _make_blocked_continuation_fixture(prepared)

    assert experiment.can_continue_task(
        18,
        instruction,
        llm_provider="deepseek",
    ) is False
    with pytest.raises(ValueError, match="tool_plugin"):
        experiment.prepare_task(
            18, instruction, 1, llm_provider="deepseek", continue_task=True,
        )


def test_continuation_rejects_historical_prompt_fingerprint(experiment_factory):
    experiment, _ = experiment_factory([])
    instruction = "resume after removing the experiment label from the prompt"
    prepared = experiment.prepare_task(19, instruction, 1, llm_provider="deepseek")
    event_path = prepared.task_dir / "execution_events.jsonl"
    lines = event_path.read_text(encoding="utf-8").splitlines()
    start = json.loads(lines[0])
    previous = "29b166145ff90eccad0b04c688955b0290e3915cf8f6095c45e68a87733503da"
    start["data"]["runtime_fingerprint"]["tool_agent_prompt"] = previous
    lines[0] = json.dumps(start)
    event_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    _make_blocked_continuation_fixture(prepared)

    assert experiment.can_continue_task(19, instruction, llm_provider="deepseek") is False
    with pytest.raises(ValueError, match="tool_agent_prompt"):
        experiment.prepare_task(19, instruction, 1, llm_provider="deepseek", continue_task=True)


@contextmanager
def _mock_deepseek(
    responses: list[bytes],
    *,
    compaction_response: bytes | None = None,
):
    requests: list[dict[str, Any]] = []
    authorizations: list[str | None] = []
    compaction_requests: list[dict[str, Any]] = []
    pending = list(responses)

    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def do_POST(self) -> None:  # noqa: N802 - stdlib callback name
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
            requests.append(payload)
            authorizations.append(self.headers.get("Authorization"))
            is_compaction = _is_compaction_request(payload)
            if self.path != "/chat/completions":
                body = b'{"error":"unexpected mock request"}'
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
            elif is_compaction and compaction_response is not None:
                compaction_requests.append(payload)
                body = compaction_response
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
            elif is_compaction or not pending:
                body = b'{"error":"unexpected mock request"}'
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
            else:
                body = pending.pop(0)
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, _format: str, *_args: Any) -> None:
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        host, port = server.server_address
        yield (
            f"http://{host}:{port}",
            requests,
            authorizations,
            pending,
            compaction_requests,
        )
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.fixture
def experiment_factory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "test-only-key")

    def build(actions: list[dict[str, Any]]):
        factory = _HarnessFactory(actions)
        spec = replace(SPEC, default_output_dir=tmp_path / "logs")
        return M2Experiment(spec, harness_factory=factory), factory

    return build


def test_max_steps_override_reaches_harness_runtime(experiment_factory):
    template = SPEC.template_path.read_text(encoding="utf-8")
    code = _valid_program(template, "max steps override")
    experiment, factory = experiment_factory([{"code": code}])
    experiment.configure_max_steps(48)
    prepared = experiment.prepare_task(
        1,
        "move axis zero",
        1,
        llm_provider="deepseek",
    )

    result, codereturn = experiment.execute_prepared_eval_task(
        prepared,
        send_code=_sender(_success()),
    )

    assert codereturn.startswith("status: success")
    assert prepared.settings.max_tool_rounds_per_candidate == 48
    assert factory.instances[0].kwargs["env"]["M2_MAX_TOOL_STEPS"] == "48"

    experiment.configure_max_steps(None)
    default_prepared = experiment.prepare_task(
        2,
        "move axis one",
        1,
        llm_provider="deepseek",
    )
    assert default_prepared.settings.max_tool_rounds_per_candidate == 24


@pytest.mark.parametrize("max_steps", [True, 0, -1, 1.5])
def test_max_steps_override_rejects_invalid_values(
    experiment_factory,
    max_steps,
):
    experiment, _factory = experiment_factory([])

    with pytest.raises(ValueError, match="max_steps must be an integer >= 1"):
        experiment.configure_max_steps(max_steps)


def test_initial_submit_sends_exact_program_bytes_and_records_native_metrics(
    experiment_factory,
):
    template = SPEC.template_path.read_text(encoding="utf-8")
    code = _valid_program(template, "initial")
    experiment, factory = experiment_factory([{"code": code}])
    prepared = experiment.prepare_task(
        1,
        "move axis zero",
        1,
        llm_provider="deepseek",
    )
    source_template = SPEC.template_path.read_bytes()
    assert prepared.template_snapshot_path == prepared.task_dir / "ProgramTemplate.cpp"
    assert prepared.template_snapshot_path.read_bytes() == source_template
    assert (prepared.task_dir / "Program.cpp").read_bytes() == source_template
    assert prepared.result["workspace_protocol_version"] == 2
    assert prepared.result["template_snapshot"]["bytes"] == len(source_template)
    assert "ProgramTemplate.cpp" in prepared.task_prompt
    assert "may be replaced or edited freely" in prepared.task_prompt
    assert "source reads are optional" in prepared.task_prompt
    assert "Preserve every byte" not in prepared.task_prompt
    assert "<fixed-program-template>" not in prepared.task_prompt
    assert template not in prepared.task_prompt
    sender = _sender(_success())

    result, codereturn = experiment.execute_prepared_eval_task(
        prepared,
        send_code=sender,
    )

    assert codereturn.startswith("status: success")
    assert len(sender.calls) == 1  # type: ignore[attr-defined]
    payload = sender.calls[0]["code"]  # type: ignore[attr-defined]
    assert payload == (prepared.task_dir / "Program.cpp").read_bytes().decode("utf-8")
    expected_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    assert result["submitted_sha256"] == expected_sha
    assert result["wmx3_attempts"][0]["code_sha256"] == expected_sha
    assert result["session_metrics"] == {
        "event_count": 9,
        "main_model_calls": 2,
        "main_model_input_tokens": 220,
        "main_model_output_tokens": 21,
        "main_model_usage_missing_calls": 0,
        "tool_calls": 3,
        "tool_results": 3,
        "compaction_count": 0,
        "compaction_input_tokens": 0,
        "compaction_output_tokens": 0,
        "compaction_usage_missing_calls": 0,
    }
    assert "events" not in result
    harness = factory.instances[0]
    assert harness.kwargs["provider"] == "deepseek-official"
    assert harness.kwargs["runtime_cwd"] == str(M2_HARNESS_ROOT)
    assert harness.kwargs["launch_args_override"][-1].endswith("packaged-bin.ts")
    assert "M2_TEMPLATE_PATH" not in harness.kwargs["env"]
    assert harness.kwargs["env"]["M2_VECTOR_SEARCH_URL"].endswith(
        "/v1/vector/search"
    )
    assert harness.kwargs["env"]["M2_VECTOR_SEARCH_TOKEN"]
    assert harness.closed is True
    assert len(harness.sessions) == 1


def test_real_jsonrpc_deepseek_adapter_round_trips_native_tool_blocks(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    template = SPEC.template_path.read_text(encoding="utf-8")
    code = _valid_program(template, "mock adapter")
    responses = [
        _tools_sse(
            [
                (
                    "call-vector",
                    "vector_search",
                    {
                        "query": "StartPos motion command",
                        "collection": "api_symbols",
                        "top_k": 1,
                    },
                ),
                (
                    "call-read-program",
                    "read",
                    {"file_path": "Program.cpp", "offset": 1, "limit": 80},
                ),
            ]
        ),
        _tools_sse(
            [
                (
                    "call-write",
                    "write",
                    {"file_path": "Program.cpp", "content": code},
                ),
                ("call-submit", "wmx3_submit", {}),
            ]
        ),
    ]
    spec = replace(SPEC, default_output_dir=tmp_path / "logs")
    vector_searcher = _VectorSearcher()
    experiment = M2Experiment(
        spec,
        vector_searcher_factory=lambda: vector_searcher,
    )
    monkeypatch.setenv("DEEPSEEK_API_KEY", "mock-api-key")
    monkeypatch.setenv("MCCODER_LLM_TIMEOUT", "30")

    with _mock_deepseek(responses) as (
        base_url,
        requests,
        authorizations,
        pending,
        compaction_requests,
    ):
        monkeypatch.setenv("DEEPSEEK_BASE_URL", base_url)
        prepared = experiment.prepare_task(
            7,
            "create a minimal native test program",
            1,
            llm_provider="deepseek",
        )
        sender = _sender(_success())
        result, codereturn = experiment.execute_prepared_eval_task(
            prepared,
            send_code=sender,
        )

    assert codereturn.startswith("status: success")
    assert pending == []
    assert compaction_requests == []
    assert len(requests) == 2
    assert authorizations == ["Bearer mock-api-key"] * 2
    for request in requests:
        assert [tool["function"]["name"] for tool in request["tools"]] == [
            "grep",
            "vector_search",
            "read",
            "write",
            "edit",
            "wmx3_submit",
        ]
        assert request["max_tokens"] == 16_384
        assert request["thinking"] == {"type": "enabled"}
        assert request["reasoning_effort"] == "high"
    second_request_tool_messages = [
        message for message in requests[1]["messages"] if message["role"] == "tool"
    ]
    assert [message["tool_call_id"] for message in second_request_tool_messages[-2:]] == [
        "call-vector",
        "call-read-program",
    ]
    vector_result_message = next(
        message
        for message in second_request_tool_messages
        if message["tool_call_id"] == "call-vector"
    )
    assert "StartPos API fixture evidence" in str(vector_result_message["content"])
    second_request_assistant_calls = [
        call
        for message in requests[1]["messages"]
        if message["role"] == "assistant"
        for call in message.get("tool_calls", [])
    ]
    assert [call["id"] for call in second_request_assistant_calls[-2:]] == [
        "call-vector",
        "call-read-program",
    ]
    assert sender.calls[0]["code"] == code  # type: ignore[attr-defined]
    assert result["submitted_sha256"] == hashlib.sha256(code.encode()).hexdigest()
    assert result["session_metrics"]["main_model_calls"] == 2
    assert result["session_metrics"]["tool_calls"] == 4
    assert result["session_metrics"]["tool_results"] == 4
    assert vector_searcher.calls == [
        ("StartPos motion command", "api_symbols", 1)
    ]
    assert vector_searcher.closed is True
    assert result["harness_session_logs"]
    session_log = prepared.task_dir / result["harness_session_logs"][0]
    records = [json.loads(line) for line in session_log.read_text().splitlines()]
    assert records[0]["type"] == "session"
    event_types = [record["type"] for record in records[1:]]
    assert event_types.count("tool/call") == 4
    assert event_types.count("tool/result") == 4
    tool_lifecycle = []
    for record in records[1:]:
        if record["type"] == "tool/call":
            tool_lifecycle.append(("call", record["data"]["callId"]))
        elif record["type"] == "tool/result":
            tool_lifecycle.append(
                ("result", record["data"]["message"]["source"]["callId"])
            )
    assert tool_lifecycle[:4] == [
        ("call", "call-vector"),
        ("result", "call-vector"),
        ("call", "call-read-program"),
        ("result", "call-read-program"),
    ]
    assert tool_lifecycle[-4:] == [
        ("call", "call-write"),
        ("result", "call-write"),
        ("call", "call-submit"),
        ("result", "call-submit"),
    ]
    submit_result_index = next(
        index
        for index, record in enumerate(records)
        if record["type"] == "tool/result"
        and record["data"]["message"]["source"]["callId"] == "call-submit"
    )
    turn_end_index = max(
        index for index, record in enumerate(records) if record["type"] == "turn/end"
    )
    assert submit_result_index < turn_end_index
    assert not any(record["type"].endswith("-chunks") for record in records)


def test_real_runtime_compacts_large_native_tool_history_without_losing_raw_events(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    template = SPEC.template_path.read_text(encoding="utf-8")
    code = _valid_program(template, "compacted adapter")
    doc_root = tmp_path / "docs"
    api_root = doc_root / "wmx3_kb" / "grep_docs" / "api"
    api_root.mkdir(parents=True)
    (doc_root / "COPY_MANIFEST.json").write_text(
        '{"schema_version":1,"test_fixture":true}\n',
        encoding="utf-8",
    )
    large_line = "bulk-evidence " + "x" * 1_900
    (api_root / "LargeEvidence.md").write_text(
        "\n".join(large_line for _ in range(300)) + "\n",
        encoding="utf-8",
    )
    responses = [
        _tool_sse(
            f"call-grep-{index}",
            "grep",
            {
                "pattern": "bulk-evidence",
                "path": "wmx3_kb/grep_docs/api",
                "include": "*.md",
            },
        )
        for index in range(1, 5)
    ] + [
        _tool_sse(
            "call-read-program",
            "read",
            {"file_path": "Program.cpp", "offset": 1, "limit": 2_000},
        ),
        _tool_sse(
            "call-write",
            "write",
            {"file_path": "Program.cpp", "content": code},
        ),
        _tool_sse("call-submit", "wmx3_submit", {}),
    ]
    compaction_response = _text_sse(
        "## Primary Request and Intent\n- Build the requested WMX3 program.\n\n"
        "## Key Technical Concepts\n- Native C++17 and WMX3.\n\n"
        "## Files and Code\n- Program.cpp is pending.\n\n"
        "## Errors and Fixes\n- (none)\n\n"
        "## Pending Jobs\n- Write and submit Program.cpp.\n\n"
        "## Current Work\n- API evidence was retrieved.\n\n"
        "## Next Step\n- Write Program.cpp.\n\n"
        "## Critical Context\n- Preserve the fixed template.",
        prompt_tokens=45_000,
        completion_tokens=80,
    )
    spec = replace(
        SPEC,
        default_output_dir=tmp_path / "logs",
        doc_root=doc_root,
    )
    experiment = M2Experiment(spec)
    monkeypatch.setenv("DEEPSEEK_API_KEY", "mock-api-key")
    monkeypatch.setenv("MCCODER_LLM_TIMEOUT", "60")

    with _mock_deepseek(
        responses,
        compaction_response=compaction_response,
    ) as (base_url, requests, _authorizations, pending, compaction_requests):
        monkeypatch.setenv("DEEPSEEK_BASE_URL", base_url)
        prepared = experiment.prepare_task(
            8,
            "create a native test program after reviewing the supplied evidence",
            1,
            llm_provider="deepseek",
        )
        sender = _sender(_success())
        result, codereturn = experiment.execute_prepared_eval_task(
            prepared,
            send_code=sender,
        )

    assert codereturn.startswith("status: success")
    assert pending == []
    assert compaction_requests
    main_requests = [request for request in requests if not _is_compaction_request(request)]
    assert len(main_requests) == 7
    for request in compaction_requests:
        assert request["model"] == "deepseek-v4-flash"
        assert request["max_tokens"] == 8_192
        assert [tool["function"]["name"] for tool in request["tools"]] == [
            "grep",
            "vector_search",
            "read",
            "write",
            "edit",
            "wmx3_submit",
        ]
    assert result["session_metrics"]["main_model_calls"] == 7
    assert result["session_metrics"]["compaction_count"] >= 1
    assert result["session_metrics"]["compaction_input_tokens"] >= 45_000
    assert result["session_metrics"]["compaction_output_tokens"] >= 80
    session_log = prepared.task_dir / result["harness_session_logs"][0]
    records = [json.loads(line) for line in session_log.read_text().splitlines()]
    assert sum(record["type"] == "tool/result" for record in records) == 7
    assert any(record["type"] == "compaction/summary" for record in records)
    compaction_index = next(
        index for index, record in enumerate(records)
        if record["type"] == "compaction/summary"
    )
    source_read_index = next(
        index for index, record in enumerate(records)
        if record["type"] == "tool/call"
        and record["data"]["callId"] == "call-read-program"
    )
    assert compaction_index < source_read_index
    assert not any(record["type"].endswith("-chunks") for record in records)
    assert sender.calls[0]["code"] == code  # type: ignore[attr-defined]


def test_real_runtime_repairs_wmx3_failure_inside_one_harness_turn(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    template = SPEC.template_path.read_text(encoding="utf-8")
    first = _valid_program(template, "real first")
    repaired = _valid_program(template, "real repaired")
    responses = [
        _tools_sse(
            [
                (
                    "call-grep",
                    "grep",
                    {"pattern": "StartPos", "path": "wmx3_kb/grep_docs/api"},
                ),
                (
                    "call-read-program",
                    "read",
                    {"file_path": "Program.cpp", "offset": 1, "limit": 2_000},
                ),
            ]
        ),
        _tools_sse(
            [
                (
                    "call-write-first",
                    "write",
                    {"file_path": "Program.cpp", "content": first},
                ),
                ("call-submit-first", "wmx3_submit", {}),
            ]
        ),
        _tools_sse(
            [
                (
                    "call-write-repaired",
                    "write",
                    {"file_path": "Program.cpp", "content": repaired},
                ),
                ("call-submit-repaired", "wmx3_submit", {}),
            ]
        ),
    ]
    spec = replace(SPEC, default_output_dir=tmp_path / "logs")
    experiment = M2Experiment(spec)
    monkeypatch.setenv("DEEPSEEK_API_KEY", "mock-api-key")
    monkeypatch.setenv("MCCODER_LLM_TIMEOUT", "30")

    with _mock_deepseek(responses) as (
        base_url,
        requests,
        _authorizations,
        pending,
        _compaction_requests,
    ):
        monkeypatch.setenv("DEEPSEEK_BASE_URL", base_url)
        prepared = experiment.prepare_task(
            10,
            "repair a native WMX3 program after compiler feedback",
            2,
            llm_provider="deepseek",
        )
        sender = _sender(_build_failure(), _success())
        result, codereturn = experiment.execute_prepared_eval_task(
            prepared,
            send_code=sender,
        )

    assert codereturn.startswith("status: success")
    assert pending == []
    assert len(requests) == 3
    repair_tool_messages = [
        message for message in requests[2]["messages"] if message["role"] == "tool"
    ]
    first_submit_result = next(
        message
        for message in repair_tool_messages
        if message["tool_call_id"] == "call-submit-first"
    )
    assert "compiler diagnostic" in str(first_submit_result["content"])
    assert [call["code"] for call in sender.calls] == [first, repaired]  # type: ignore[attr-defined]
    assert result["wmx3_attempt_count"] == 2
    assert result["correction"]["attempts_used"] == 1
    session_log = prepared.task_dir / result["harness_session_logs"][0]
    records = [json.loads(line) for line in session_log.read_text().splitlines()]
    assert sum(record["type"] == "turn/start" for record in records) == 1
    assert sum(record["type"] == "turn/end" for record in records) == 1


def test_real_runtime_cold_resumes_blocked_session_in_place(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    template = SPEC.template_path.read_text(encoding="utf-8")
    code = _valid_program(template, "continued session")
    config = json.loads(SPEC.config_path.read_text(encoding="utf-8"))
    config_path = tmp_path / "m2-config.json"
    config["max_tool_rounds_per_candidate"] = 1
    config_path.write_text(json.dumps(config), encoding="utf-8")
    spec = replace(
        SPEC,
        default_output_dir=tmp_path / "logs",
        config_path=config_path,
    )
    experiment = M2Experiment(spec)
    monkeypatch.setenv("DEEPSEEK_API_KEY", "mock-api-key")
    monkeypatch.setenv("MCCODER_LLM_TIMEOUT", "30")
    instruction = "continue a blocked native WMX3 task"

    with _mock_deepseek(
        [
            _tools_sse(
                [
                    (
                        "call-grep-before-block",
                        "grep",
                        {"pattern": "StartPos", "path": "wmx3_kb/grep_docs/api"},
                    ),
                    (
                        "call-read-before-block",
                        "read",
                        {"file_path": "Program.cpp", "offset": 1, "limit": 2_000},
                    ),
                ]
            )
        ]
    ) as (base_url, first_requests, *_rest):
        monkeypatch.setenv("DEEPSEEK_BASE_URL", base_url)
        first = experiment.prepare_task(
            14,
            instruction,
            1,
            llm_provider="deepseek",
        )
        first_result, first_codereturn = experiment.execute_prepared_eval_task(
            first,
            send_code=_sender(),
        )

    assert "error_kind: harness_agent_failure" in first_codereturn
    assert first_result["harness_finish_reasons"] == ["blocked"]
    assert len(first_requests) == 1
    session_id = first_result["harness_session_id"]

    config["max_tool_rounds_per_candidate"] = 2
    config_path.write_text(json.dumps(config), encoding="utf-8")
    with _mock_deepseek(
        [
            _tools_sse(
                [
                    (
                        "call-write-after-resume",
                        "write",
                        {"file_path": "Program.cpp", "content": code},
                    ),
                    ("call-submit-after-resume", "wmx3_submit", {}),
                ]
            )
        ]
    ) as (base_url, continued_requests, *_rest):
        monkeypatch.setenv("DEEPSEEK_BASE_URL", base_url)
        continued = experiment.prepare_task(
            14,
            instruction,
            1,
            llm_provider="deepseek",
            continue_task=True,
        )
        sender = _sender(_success())
        result, codereturn = experiment.execute_prepared_eval_task(
            continued,
            send_code=sender,
        )

    assert codereturn.startswith("status: success")
    assert result["harness_session_id"] == session_id
    assert result["continuation"]["previous_model_calls"] == 1
    assert result["continuation"]["new_model_calls"] == 1
    assert result["continuation"]["total_model_calls"] == 2
    assert len(continued_requests) == 1
    assert sender.calls[0]["code"] == code  # type: ignore[attr-defined]
    session_log = continued.task_dir / result["harness_session_logs"][0]
    records = [json.loads(line) for line in session_log.read_text().splitlines()]
    assert sum(record["type"] == "turn/start" for record in records) == 2
    assert sum(record["type"] == "turn/end" for record in records) == 2


@pytest.mark.skipif(
    not os.getenv("DEEPSEEK_API_KEY", "").strip(),
    reason="official M2 smoke test requires DEEPSEEK_API_KEY",
)
def test_official_deepseek_harness_smoke(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    spec = replace(SPEC, default_output_dir=tmp_path / "logs")
    experiment = M2Experiment(spec)
    monkeypatch.setenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    monkeypatch.setenv("MCCODER_LLM_TIMEOUT", "180")
    prepared = experiment.prepare_task(
        9,
        "Create a minimal valid Program.cpp that checks CoreMotion status for axis 0.",
        1,
        llm_provider="deepseek",
    )
    sender = _sender(_success())

    result, codereturn = experiment.execute_prepared_eval_task(
        prepared,
        send_code=sender,
    )

    assert codereturn.startswith("status: success")
    assert result["harness_session_id"]
    assert result["session_metrics"]["main_model_calls"] >= 1
    assert result["session_metrics"]["tool_calls"] >= 2
    assert result["submitted_sha256"]
    assert len(sender.calls) == 1  # type: ignore[attr-defined]


def test_build_failure_repairs_in_the_same_harness_session(experiment_factory):
    template = SPEC.template_path.read_text(encoding="utf-8")
    first = _valid_program(template, "first")
    repaired = _valid_program(template, "repaired")
    experiment, factory = experiment_factory([{"code": first}, {"code": repaired}])
    prepared = experiment.prepare_task(2, "repair task", 2, llm_provider="deepseek")
    sender = _sender(_build_failure(), _success())

    result, codereturn = experiment.execute_prepared_eval_task(prepared, send_code=sender)

    assert codereturn.startswith("status: success")
    assert [call["code"] for call in sender.calls] == [first, repaired]  # type: ignore[attr-defined]
    assert result["wmx3_attempt_count"] == 2
    assert result["correction"]["attempts_used"] == 1
    assert result["correction"]["history"][0]["failure_kind"] == "wmx3_build"
    harness = factory.instances[0]
    assert len(harness.sessions) == 1
    assert len(harness.sessions[0].prompts) == 1
    assert result["submitted_sha256"] == hashlib.sha256(repaired.encode()).hexdigest()


def test_duplicate_sha_stops_without_second_wmx3_send(experiment_factory):
    template = SPEC.template_path.read_text(encoding="utf-8")
    code = _valid_program(template, "unchanged")
    experiment, _ = experiment_factory([{"code": code}, {"code": code}])
    prepared = experiment.prepare_task(3, "duplicate task", 1, llm_provider="deepseek")
    sender = _sender(_build_failure())

    result, codereturn = experiment.execute_prepared_eval_task(prepared, send_code=sender)

    assert len(sender.calls) == 1  # type: ignore[attr-defined]
    assert "error_kind: duplicate_code_candidate" in codereturn
    assert result["duplicate_code_sha_stopped"] == hashlib.sha256(code.encode()).hexdigest()
    assert result["wmx3_attempt_count"] == 1


def test_host_rejects_text_completion_but_submits_untouched_program(
    experiment_factory,
):
    template = SPEC.template_path.read_text(encoding="utf-8")
    experiment, _ = experiment_factory(
        [{"final_response": "SUBMIT"}]
    )
    prepared = experiment.prepare_task(4, "bad protocol", 1, llm_provider="deepseek")
    sender = _sender()
    result, codereturn = experiment.execute_prepared_eval_task(prepared, send_code=sender)
    assert "error_kind: harness_agent_failure" in codereturn
    assert result["send_to_wmx3"] is False
    assert sender.calls == []  # type: ignore[attr-defined]

    experiment, _ = experiment_factory([{"code": template}])
    prepared = experiment.prepare_task(5, "untouched file", 1, llm_provider="deepseek")
    sender = _sender(_success())
    result, codereturn = experiment.execute_prepared_eval_task(prepared, send_code=sender)
    assert codereturn.startswith("status: success")
    assert result["send_to_wmx3"] is True
    assert [call["code"] for call in sender.calls] == [template]  # type: ignore[attr-defined]


@pytest.mark.parametrize(
    ("provider_code", "expected_kind"),
    [
        ("STREAM_CLOSED", "harness_provider_transport"),
        ("MISSING_CREDENTIAL", "harness_provider_auth"),
        ("INVALID_REQUEST", "harness_provider_error"),
    ],
)
def test_host_classifies_native_harness_provider_failures(
    experiment_factory,
    provider_code: str,
    expected_kind: str,
):
    provider_message = f"provider failure {provider_code}"
    events = [
        {
            "type": "assistant/chunk",
            "data": {
                "turn": 1,
                "step": 1,
                "chunk": {
                    "type": "finish",
                    "reason": {
                        "kind": "error",
                        "failure": {
                            "code": provider_code,
                            "message": provider_message,
                        },
                    },
                },
            },
        },
        {
            "type": "turn/end",
            "data": {
                "turn": 1,
                "reason": {
                    "kind": "error",
                    "error": {
                        "code": provider_code,
                        "message": provider_message,
                    },
                },
            },
        },
    ]
    experiment, _ = experiment_factory(
        [{"finish_reason": "error", "final_response": "", "events": events}]
    )
    prepared = experiment.prepare_task(
        12,
        "classify a provider failure",
        1,
        llm_provider="deepseek",
    )
    sender = _sender()

    result, codereturn = experiment.execute_prepared_eval_task(
        prepared,
        send_code=sender,
    )

    assert f"error_kind: {expected_kind}" in codereturn
    assert provider_code in codereturn
    assert sender.calls == []  # type: ignore[attr-defined]
    assert result["harness_provider_failures"][0]["code"] == provider_code
    assert result["harness_provider_failures"][0]["error_kind"] == expected_kind


def test_provider_routes_and_restart_unfinished_task(
    experiment_factory, monkeypatch: pytest.MonkeyPatch,
):
    experiment, factory = experiment_factory([])
    prepared = experiment.prepare_task(6, "restart", 1, llm_provider="deepseek")
    experiment._new_harness(
        prepared,
        SimpleNamespace(
            url="http://127.0.0.1:12345/v1/wmx3/submit",
            token="test-token",
        ),
        SimpleNamespace(
            url="http://127.0.0.1:12346/v1/vector/search",
            token="test-vector-token",
        ),
    )
    harness_kwargs = factory.instances[-1].kwargs
    assert harness_kwargs["provider"] == "deepseek-official"
    assert harness_kwargs["model"] == "deepseek-v4-flash"
    assert harness_kwargs["env"]["DEEPSEEK_API_KEY"] == "test-only-key"
    assert harness_kwargs["env"]["DSH_MODEL"] == "deepseek-v4-flash"
    assert harness_kwargs["env"]["M2_WMX3_BRIDGE_TOKEN"] == "test-token"

    provider_cases = [
        (
            "openai-compatible",
            "Other/Test",
            "COMPAT_API_KEY",
            "compatible-test-key",
            ("COMPAT_BASE_URL", "https://compatible.example.test/v1"),
        ),
    ]
    for index, (provider, model, key_name, key_value, endpoint) in enumerate(
        provider_cases, 20
    ):
        monkeypatch.setenv(key_name, key_value)
        if endpoint is not None:
            monkeypatch.setenv(*endpoint)
        compatible_factory = _HarnessFactory([])
        compatible_spec = replace(
            SPEC,
            model_name=model,
            model_provider=provider,
            default_output_dir=prepared.spec.default_output_dir,
        )
        compatible_experiment = M2Experiment(
            compatible_spec, harness_factory=compatible_factory
        )
        compatible = compatible_experiment.prepare_task(
            index, "compatible provider", 1, llm_provider=provider
        )
        compatible_experiment._new_harness(
            compatible,
            SimpleNamespace(
                url="http://127.0.0.1:12345/v1/wmx3/submit",
                token="test-token",
            ),
            SimpleNamespace(
                url="http://127.0.0.1:12346/v1/vector/search",
                token="test-vector-token",
            ),
        )
        kwargs = compatible_factory.instances[-1].kwargs
        assert kwargs["provider"] == "mccoder-compatible"
        assert kwargs["model"] == model
        assert kwargs["cordis"].endswith("cordis_compatible.yml")
        assert kwargs["env"]["MCCODER_MODEL_API_KEY"] == key_value
        assert "MCCODER_COMPAT_PROVIDERS" in kwargs["env"]

    sentinel = prepared.task_dir / "unfinished.txt"
    sentinel.write_text("stale", encoding="utf-8")
    prepared_again = experiment.prepare_task(
        6,
        "restart",
        1,
        llm_provider="deepseek",
        resume_partial=True,
    )
    assert prepared_again.task_dir == prepared.task_dir
    assert not sentinel.exists()
    assert prepared_again.event_store.count == 3


@pytest.mark.parametrize(
    ("provider", "model", "key_env", "base_url_env"),
    [
        ("openai-compatible", "gpt-5.6-terra", "COMPAT_API_KEY", "COMPAT_BASE_URL"),
        ("openai-compatible", "glm-5.3-flash", "COMPAT_API_KEY", "COMPAT_BASE_URL"),
        ("openai-compatible", "Other/Test", "COMPAT_API_KEY", "COMPAT_BASE_URL"),
    ],
)
def test_compatible_provider_runs_native_harness_tool_loop(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    provider: str,
    model: str,
    key_env: str,
    base_url_env: str,
):
    template = SPEC.template_path.read_text(encoding="utf-8")
    code = _valid_program(template, f"{provider} compatible route")
    responses = [
        _tools_sse(
            [
                (
                    "call-read-program",
                    "read",
                    {"file_path": "Program.cpp", "offset": 1, "limit": 80},
                )
            ]
        ),
        _tools_sse(
            [
                (
                    "call-write",
                    "write",
                    {"file_path": "Program.cpp", "content": code},
                ),
                ("call-submit", "wmx3_submit", {}),
            ]
        ),
    ]
    spec = replace(
        SPEC,
        model_name=model,
        model_provider=provider,
        default_output_dir=tmp_path / "logs",
    )
    experiment = M2Experiment(spec)
    monkeypatch.setenv(key_env, "mock-compatible-key")
    monkeypatch.setenv("MCCODER_LLM_TIMEOUT", "30")

    with _mock_deepseek(responses) as (
        base_url,
        requests,
        authorizations,
        pending,
        _compaction_requests,
    ):
        monkeypatch.setenv(base_url_env, base_url)
        prepared = experiment.prepare_task(
            31, "run one compatible-provider task", 1, llm_provider=provider
        )
        result, codereturn = experiment.execute_prepared_eval_task(
            prepared, send_code=_sender(_success())
        )

    assert codereturn.startswith("status: success")
    assert pending == []
    assert len(requests) == 2
    assert authorizations == ["Bearer mock-compatible-key"] * 2
    assert result["llm_provider"] == provider
    assert result["runtime_provider_route"] == "mccoder-compatible"
    assert result["runtime_model"] == model
    assert result["session_metrics"]["main_model_calls"] == 2
    assert result["session_metrics"]["tool_calls"] == 3
    assert result["session_metrics"]["tool_results"] == 3
    completion_tokens_required = (
        provider == "openai-compatible" and model == "gpt-5.6-terra"
    )
    token_field = "max_completion_tokens" if completion_tokens_required else "max_tokens"
    forbidden_token_field = "max_tokens" if completion_tokens_required else "max_completion_tokens"
    for request in requests:
        assert request.get(token_field) == prepared.settings.main_model_max_tokens
        assert forbidden_token_field not in request
    if model == "gpt-5.6-terra":
        assert all(request.get("reasoning_effort") == "none" for request in requests)
    else:
        assert all("reasoning_effort" not in request for request in requests)


def test_prepare_in_place_continuation_preserves_workspace_and_uses_remaining_steps(
    experiment_factory,
):
    experiment, factory = experiment_factory([])
    prepared = experiment.prepare_task(
        13,
        "continue an unfinished task",
        2,
        llm_provider="deepseek",
    )
    session_id = "m2-task13-persisted"
    session_dir = prepared.task_dir / "harness_sessions" / "persisted"
    session_dir.mkdir(parents=True)
    records: list[dict[str, Any]] = [
        {
            "type": "session",
            "version": 0,
            "id": session_id,
            "createdAt": 1,
            "cwd": str(prepared.task_dir),
            "delegationDepth": 0,
        }
    ]
    records.extend(
        {
            "type": "assistant/message",
            "seq": index,
            "time": index + 1,
            "data": {
                "turn": 1,
                "step": index + 1,
                "message": {"role": "assistant", "content": []},
            },
        }
        for index in range(12)
    )
    records.append(
        {
            "type": "turn/end",
            "seq": 12,
            "time": 13,
            "data": {"turn": 1, "reason": {"kind": "blocked"}},
        }
    )
    (session_dir / "session.jsonl").write_text(
        "".join(json.dumps(record) + "\n" for record in records),
        encoding="utf-8",
    )
    metrics = {
        "event_count": 13,
        "main_model_calls": 12,
        "main_model_input_tokens": 120,
        "main_model_output_tokens": 24,
        "main_model_usage_missing_calls": 0,
        "tool_calls": 0,
        "tool_results": 0,
        "compaction_count": 0,
        "compaction_input_tokens": 0,
        "compaction_output_tokens": 0,
        "compaction_usage_missing_calls": 0,
    }
    prepared.event_store.append(
        "harness/session-start",
        {"session_id": session_id, "runtime_cwd": str(M2_HARNESS_ROOT)},
    )
    prepared.event_store.append(
        "harness/turn-result",
        {
            "phase": "native_tool_loop",
            "finish_reason": "blocked",
            "metrics": metrics,
            "elapsed_seconds": 3.5,
        },
    )
    prepared.event_store.append(
        "task/end",
        {"status": "failed", "error_kind": "harness_agent_failure"},
    )
    (prepared.task_dir / "result_final_failed.txt").write_text(
        "status: error\nerror_kind: harness_agent_failure\n",
        encoding="utf-8",
    )
    sentinel = prepared.task_dir / "keep-me.txt"
    sentinel.write_text("preserved", encoding="utf-8")

    continued = experiment.prepare_task(
        13,
        "continue an unfinished task",
        2,
        llm_provider="deepseek",
        continue_task=True,
    )
    experiment._new_harness(
        continued,
        SimpleNamespace(
            url="http://127.0.0.1:12345/v1/wmx3/submit",
            token="test-token",
        ),
        SimpleNamespace(
            url="http://127.0.0.1:12346/v1/vector/search",
            token="test-vector-token",
        ),
    )

    assert sentinel.read_text(encoding="utf-8") == "preserved"
    assert continued.continuing is True
    assert continued.existing_session_id == session_id
    assert continued.previous_model_calls == 12
    assert continued.turn_step_limit == 12
    assert continued.result["session_metrics"]["main_model_calls"] == 12
    assert continued.event_store.count == 7
    assert factory.instances[-1].kwargs["env"]["M2_MAX_TOOL_STEPS"] == "12"
    assert "M2_TEMPLATE_PATH" not in factory.instances[-1].kwargs["env"]
    assert "used 12 of 24 total model Steps" in continued.task_prompt


def test_legacy_continuation_safely_publishes_missing_template_and_program(
    experiment_factory,
):
    experiment, _ = experiment_factory([])
    instruction = "migrate a legacy blocked task"
    prepared = experiment.prepare_task(
        15,
        instruction,
        1,
        llm_provider="deepseek",
    )
    _make_blocked_continuation_fixture(prepared, legacy_workspace=True)
    prepared.template_snapshot_path.unlink()
    (prepared.task_dir / "Program.cpp").unlink()

    assert experiment.can_continue_task(
        15,
        instruction,
        llm_provider="deepseek",
    ) is True
    assert not prepared.template_snapshot_path.exists()
    assert not (prepared.task_dir / "Program.cpp").exists()

    continued = experiment.prepare_task(
        15,
        instruction,
        1,
        llm_provider="deepseek",
        continue_task=True,
    )

    shared = SPEC.template_path.read_bytes()
    assert continued.template_snapshot_path.read_bytes() == shared
    assert (continued.task_dir / "Program.cpp").read_bytes() == shared
    assert continued.result["continuation"]["source_workspace_protocol_version"] == 1
    assert continued.result["continuation"]["template_snapshot_migrated"] is True
    assert continued.result["continuation"]["program_initialized_from_template"] is True
    assert "no earlier model code was recovered" in continued.task_prompt
    event_types = [
        json.loads(line)["type"]
        for line in (continued.task_dir / "execution_events.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    ]
    assert event_types[-4:] == [
        "workspace/template-published",
        "workspace/program-initialized",
        "workspace/protocol-migrated",
        "task/continue",
    ]


@pytest.mark.parametrize(
    ("tamper", "expected"),
    [
        ("template-bytes", "template snapshot SHA does not match"),
        ("template-symlink", "must not be a symbolic link"),
        ("program-bytes", "Program.cpp diverged"),
    ],
)
def test_protocol_v2_continuation_rejects_workspace_divergence(
    experiment_factory,
    tamper: str,
    expected: str,
):
    experiment, _ = experiment_factory([])
    instruction = f"reject {tamper}"
    prepared = experiment.prepare_task(
        16,
        instruction,
        1,
        llm_provider="deepseek",
    )
    _make_blocked_continuation_fixture(prepared)
    if tamper == "template-bytes":
        prepared.template_snapshot_path.write_bytes(b"changed\n")
    elif tamper == "template-symlink":
        prepared.template_snapshot_path.unlink()
        prepared.template_snapshot_path.symlink_to(SPEC.template_path)
    else:
        (prepared.task_dir / "Program.cpp").write_bytes(b"changed\n")

    assert experiment.can_continue_task(
        16,
        instruction,
        llm_provider="deepseek",
    ) is False
    with pytest.raises(ValueError, match=expected):
        experiment.prepare_task(
            16,
            instruction,
            1,
            llm_provider="deepseek",
            continue_task=True,
        )


def test_legacy_continuation_does_not_replace_missing_mutated_program(
    experiment_factory,
):
    experiment, _ = experiment_factory([])
    instruction = "preserve a legacy mutation"
    prepared = experiment.prepare_task(
        17,
        instruction,
        1,
        llm_provider="deepseek",
    )
    code = _valid_program(prepared.template, "legacy mutation")
    digest = hashlib.sha256(code.encode("utf-8")).hexdigest()
    _make_blocked_continuation_fixture(
        prepared,
        legacy_workspace=True,
        session_events=[
            {
                "type": "assistant/message",
                "data": {
                    "turn": 1,
                    "step": 1,
                    "message": {
                        "role": "assistant",
                        "content": [
                            {
                                "type": "tool-call",
                                "id": "legacy-write",
                                "name": "write",
                                "arguments": json.dumps(
                                    {"file_path": "Program.cpp", "content": code}
                                ),
                            }
                        ],
                    },
                },
            },
            {
                "type": "tool/result",
                "data": {
                    "message": {
                        "source": {"kind": "tool", "callId": "legacy-write"},
                        "content": [
                            {
                                "type": "tool-result",
                                "toolCallId": "legacy-write",
                                "content": [
                                    {
                                        "type": "text",
                                        "text": f"Updated Program.cpp (sha256 {digest}).",
                                    }
                                ],
                                "isError": False,
                            }
                        ],
                    }
                },
            },
        ],
    )
    prepared.template_snapshot_path.unlink()
    (prepared.task_dir / "Program.cpp").unlink()

    assert experiment.can_continue_task(
        17,
        instruction,
        llm_provider="deepseek",
    ) is False
    with pytest.raises(ValueError, match="missing previously-mutated Program.cpp"):
        experiment.prepare_task(
            17,
            instruction,
            1,
            llm_provider="deepseek",
            continue_task=True,
        )


def test_eval_registration_is_nonversioned_and_reports_provider_by_cli_name():
    assert "m2" in eval_test.AGENT_REGISTRY
    assert Path(eval_test.agent_log_root("m2")) == SPEC.default_output_dir
    agent = eval_test.load_agent(
        "m2",
        model_name="deepseek-v4-flash",
        llm_provider="deepseek",
    )
    assert agent.llm_provider == "deepseek"
    assert {"deepseek", "openai-compatible"} <= (
        agent.supported_llm_providers
    )

    compatible_agent = eval_test.load_agent(
        "m2", model_name="Other/Test", llm_provider="openai-compatible"
    )
    assert compatible_agent.llm_provider == "openai-compatible"
    assert compatible_agent.EVAL_MODEL_NAME == "Other/Test"
