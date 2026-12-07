"""Authenticated loopback bridge from the Node Harness tool to Python WMX3 execution."""

from __future__ import annotations

from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
from pathlib import Path
import re
import secrets
from threading import Condition, Thread
from typing import Any, Callable, Mapping

from experiment.shared.userlib import eval_wmx3_pipeline as shared_wmx3_pipeline

from .execution_events import ExecutionEventStore
from .policy import ProgramReadError, ProgramSubmission, read_submission


SendCode = Callable[..., tuple[dict[str, Any], str]]
CORRECTABLE_WMX3_ERRORS = frozenset(
    {"wmx3_build", "wmx3_run", "runtime_error_marker"}
)
BRIDGE_PATH = "/v1/wmx3/submit"
MAX_REQUEST_BYTES = 8 * 1024
MAX_DIAGNOSTIC_CHARS = 48_000
_SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")


def _bounded_text(value: Any, maximum: int = MAX_DIAGNOSTIC_CHARS) -> str:
    text = str(value or "").strip()
    if len(text) <= maximum:
        return text
    return text[:36_000] + "\n... diagnostics truncated ...\n" + text[-8_000:]


def _failure_text(outcome: Any) -> str:
    run = outcome.wmx3_run or {}
    build = run.get("build") or {}
    execution = run.get("run") or {}
    stage = build if outcome.error_kind == "wmx3_build" else execution
    streams = "\n".join(
        str(stage.get(name) or "").strip()
        for name in ("stderr", "stdout")
        if str(stage.get(name) or "").strip()
    )
    return _bounded_text(
        streams or run.get("error") or outcome.codereturn or "unknown WMX3 failure"
    )


def _stage_summary(value: Any) -> dict[str, Any] | None:
    if not isinstance(value, Mapping):
        return None
    summary: dict[str, Any] = {}
    for name in ("returncode", "status", "timed_out", "duration_seconds"):
        candidate = value.get(name)
        if candidate is None or not isinstance(candidate, (str, int, float, bool)):
            continue
        summary[name] = candidate
    for name in ("stderr", "stdout"):
        candidate = _bounded_text(value.get(name), 20_000)
        if candidate:
            summary[name] = candidate
    return summary


def _submission_response(
    *,
    status: str,
    attempt_id: str,
    candidate_index: int,
    submission: ProgramSubmission | None,
    error_kind: str | None,
    repairable: bool,
    diagnostics: str,
    wmx3_run: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    sha256 = submission.sha256 if submission is not None else None
    bytes_count = submission.bytes_count if submission is not None else None
    if status == "success":
        content = (
            "WMX3 built and ran Program.cpp successfully. "
            f"The task is complete (sha256 {sha256})."
        )
    elif status == "repairable_failure":
        content = (
            f"WMX3 attempt {candidate_index} failed with {error_kind}. "
            "Inspect the diagnostics, repair Program.cpp with read/edit/write, "
            "then call wmx3_submit again."
        )
    elif status == "rejected":
        content = (
            "WMX3 submission was rejected before device execution. "
            "Correct Program.cpp or the tool workflow, then call wmx3_submit again."
        )
    else:
        content = (
            f"WMX3 execution stopped with terminal failure {error_kind}. "
            "Do not resubmit this code automatically."
        )
    if diagnostics:
        content += f"\n\nDiagnostics:\n{diagnostics}"
    run = dict(wmx3_run or {})
    return {
        "schema_version": 1,
        "status": status,
        "attempt_id": attempt_id,
        "candidate_index": candidate_index,
        "code_sha256": sha256,
        "bytes": bytes_count,
        "error_kind": error_kind,
        "repairable": repairable,
        "diagnostics": diagnostics,
        "build": _stage_summary(run.get("build")),
        "run": _stage_summary(run.get("run")),
        "content": content,
    }


class _LoopbackServer(ThreadingHTTPServer):
    daemon_threads = False
    block_on_close = True


class Wmx3SubmitBridge:
    """Own one task's idempotent WMX3 tool endpoint and execution records."""

    def __init__(
        self,
        *,
        task_id: int,
        agent_name: str,
        model_name: str,
        task_dir: Path,
        max_correction_attempts: int | None,
        event_store: ExecutionEventStore,
        send_code: SendCode | None,
        prior_attempts: list[Mapping[str, Any]] | None = None,
    ) -> None:
        self.task_id = int(task_id)
        self.agent_name = str(agent_name)
        self.model_name = str(model_name)
        self.task_dir = Path(task_dir)
        if max_correction_attempts is not None and (type(max_correction_attempts) is not int or max_correction_attempts < 0):
            raise ValueError("max_correction_attempts must be null or a nonnegative integer")
        self.max_correction_attempts = max_correction_attempts
        self.event_store = event_store
        self.send_code = send_code
        self.token = secrets.token_urlsafe(32)
        self.url: str | None = None
        self._condition = Condition()
        self._active_attempt_id: str | None = None
        self._request_sha256: dict[str, str] = {}
        self._responses: dict[str, dict[str, Any]] = {}
        self._attempts: list[dict[str, Any]] = []
        self._submission_requests = 0
        self._terminal_response: dict[str, Any] | None = None
        self._terminal_codereturn: str | None = None
        self._duplicate_code_sha: str | None = None
        self._server: _LoopbackServer | None = None
        self._thread: Thread | None = None
        self._restore_prior_attempts(prior_attempts or [])

    def _restore_prior_attempts(
        self,
        prior_attempts: list[Mapping[str, Any]],
    ) -> None:
        """Restore completed repairable submissions before an in-place continuation."""
        seen_attempt_ids: set[str] = set()
        for expected_index, source in enumerate(prior_attempts):
            attempt_id = self._validate_attempt_id(source.get("attempt_id"))
            code_sha256 = self._validate_sha256(source.get("code_sha256"))
            if attempt_id in seen_attempt_ids:
                raise ValueError(f"duplicate restored WMX3 attempt_id: {attempt_id}")
            if source.get("candidate_index") != expected_index:
                raise ValueError(
                    "restored WMX3 candidate indices must be contiguous from zero"
                )
            if source.get("ok") is not False:
                raise ValueError("only failed WMX3 attempts may be restored")
            error_kind = source.get("error_kind")
            if error_kind not in CORRECTABLE_WMX3_ERRORS:
                raise ValueError(
                    "only repairable WMX3 failures may be restored for continuation"
                )
            byte_count = source.get("bytes")
            if (
                isinstance(byte_count, bool)
                or not isinstance(byte_count, int)
                or byte_count < 1
            ):
                raise ValueError("restored WMX3 attempt has invalid byte count")
            code = source.get("code")
            if code is not None:
                if not isinstance(code, str):
                    raise ValueError("restored WMX3 code must be text when present")
                raw = code.encode("utf-8")
                if len(raw) != byte_count or hashlib.sha256(raw).hexdigest() != code_sha256:
                    raise ValueError("restored WMX3 code does not match its bytes and SHA-256")
            wmx3_run = source.get("wmx3_run")
            if not isinstance(wmx3_run, Mapping):
                raise ValueError("restored WMX3 attempt is missing its completed result")
            codereturn = source.get("codereturn")
            if not isinstance(codereturn, str) or not codereturn:
                raise ValueError("restored WMX3 attempt is missing codereturn")
            record = {
                "attempt_id": attempt_id,
                "candidate_index": expected_index,
                "code": code,
                "code_sha256": code_sha256,
                "bytes": byte_count,
                "ok": False,
                "error_kind": error_kind,
                "wmx3_run": deepcopy(dict(wmx3_run)),
                "codereturn": codereturn,
            }
            seen_attempt_ids.add(attempt_id)
            self._request_sha256[attempt_id] = code_sha256
            self._attempts.append(record)
        self._submission_requests = len(self._attempts)

    def start(self) -> None:
        if self._server is not None:
            raise RuntimeError("WMX3 bridge is already running")
        bridge = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def do_POST(self) -> None:  # noqa: N802 - stdlib callback name
                bridge._handle_http(self)

            def log_message(self, _format: str, *_args: Any) -> None:
                return

        server = _LoopbackServer(("127.0.0.1", 0), Handler)
        thread = Thread(
            target=server.serve_forever,
            kwargs={"poll_interval": 0.05},
            name=f"m2-wmx3-bridge-task{self.task_id}",
            daemon=False,
        )
        self._server = server
        self._thread = thread
        host, port = server.server_address
        self.url = f"http://{host}:{port}{BRIDGE_PATH}"
        thread.start()

    def close(self) -> None:
        server = self._server
        thread = self._thread
        self._server = None
        self._thread = None
        if server is None:
            return
        server.shutdown()
        server.server_close()
        if thread is not None:
            thread.join(timeout=5)
            if thread.is_alive():
                raise RuntimeError("WMX3 bridge listener did not reach quiescence")

    def __enter__(self) -> "Wmx3SubmitBridge":
        self.start()
        return self

    def __exit__(self, _exc_type: Any, _exc: Any, _tb: Any) -> None:
        self.close()

    @staticmethod
    def _write_http(
        handler: BaseHTTPRequestHandler,
        status: int,
        payload: Mapping[str, Any],
    ) -> None:
        body = json.dumps(
            dict(payload),
            ensure_ascii=False,
            separators=(",", ":"),
            default=str,
        ).encode("utf-8")
        handler.send_response(status)
        handler.send_header("Content-Type", "application/json; charset=utf-8")
        handler.send_header("Content-Length", str(len(body)))
        handler.send_header("Connection", "close")
        handler.end_headers()
        handler.wfile.write(body)

    def _handle_http(self, handler: BaseHTTPRequestHandler) -> None:
        if handler.path != BRIDGE_PATH:
            self._write_http(handler, 404, {"error": "unknown bridge path"})
            return
        authorization = handler.headers.get("Authorization", "")
        if not secrets.compare_digest(authorization, f"Bearer {self.token}"):
            self._write_http(handler, 401, {"error": "invalid bridge credential"})
            return
        raw_length = handler.headers.get("Content-Length", "")
        try:
            length = int(raw_length)
        except ValueError:
            self._write_http(handler, 400, {"error": "invalid Content-Length"})
            return
        if length < 1 or length > MAX_REQUEST_BYTES:
            self._write_http(handler, 413, {"error": "bridge request body is out of bounds"})
            return
        try:
            payload = json.loads(handler.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError("request must be a JSON object")
            response = self.submit(
                attempt_id=payload.get("attempt_id"),
                expected_sha256=payload.get("expected_sha256"),
            )
        except ValueError as exc:
            self._write_http(handler, 400, {"error": str(exc)})
            return
        except Exception as exc:
            self._write_http(
                handler,
                500,
                {"error": f"WMX3 bridge failed: {type(exc).__name__}: {exc}"},
            )
            return
        self._write_http(handler, 200, response)

    @staticmethod
    def _validate_attempt_id(value: Any) -> str:
        if not isinstance(value, str) or not value or len(value) > 256:
            raise ValueError("attempt_id must be a non-empty string of at most 256 characters")
        if any(ord(character) < 32 or ord(character) == 127 for character in value):
            raise ValueError("attempt_id contains a control character")
        return value

    @staticmethod
    def _validate_sha256(value: Any) -> str:
        if not isinstance(value, str) or _SHA256_PATTERN.fullmatch(value) is None:
            raise ValueError("expected_sha256 must be a lowercase SHA-256 digest")
        return value

    def submit(self, *, attempt_id: Any, expected_sha256: Any) -> dict[str, Any]:
        resolved_attempt_id = self._validate_attempt_id(attempt_id)
        resolved_sha256 = self._validate_sha256(expected_sha256)
        with self._condition:
            while True:
                prior_sha256 = self._request_sha256.get(resolved_attempt_id)
                if prior_sha256 is not None and prior_sha256 != resolved_sha256:
                    raise ValueError(
                        "attempt_id was reused with a different expected_sha256"
                    )
                self._request_sha256[resolved_attempt_id] = resolved_sha256
                cached = self._responses.get(resolved_attempt_id)
                if cached is not None:
                    return deepcopy(cached)
                if self._active_attempt_id is None:
                    break
                self._condition.wait()
            if self._terminal_response is not None:
                terminal = deepcopy(self._terminal_response)
                terminal["attempt_id"] = resolved_attempt_id
                terminal["content"] = (
                    "The task already has a terminal WMX3 result; no additional "
                    "device execution was started."
                )
                return terminal
            self._active_attempt_id = resolved_attempt_id

        try:
            response, codereturn = self._execute_submission(
                resolved_attempt_id,
                resolved_sha256,
            )
        except Exception as exc:
            diagnostics = _bounded_text(f"{type(exc).__name__}: {exc}")
            self.event_store.append(
                "wmx3/bridge-internal-error",
                {
                    "attempt_id": resolved_attempt_id,
                    "error_kind": "wmx3_bridge_internal",
                    "message": diagnostics,
                },
            )
            response = _submission_response(
                status="terminal_failure",
                attempt_id=resolved_attempt_id,
                candidate_index=len(self._attempts),
                submission=None,
                error_kind="wmx3_bridge_internal",
                repairable=False,
                diagnostics=diagnostics,
            )
            codereturn = (
                "status: error\n"
                "error_kind: wmx3_bridge_internal\n"
                f"error: {diagnostics}"
            )

        with self._condition:
            self._responses[resolved_attempt_id] = deepcopy(response)
            if response["status"] in {"success", "terminal_failure"}:
                self._terminal_response = deepcopy(response)
                self._terminal_codereturn = codereturn
            self._active_attempt_id = None
            self._condition.notify_all()
        return response

    def _execute_submission(
        self,
        attempt_id: str,
        expected_sha256: str,
    ) -> tuple[dict[str, Any], str | None]:
        candidate_index = len(self._attempts)
        try:
            submission = read_submission(self.task_dir / "Program.cpp")
        except (OSError, ProgramReadError) as exc:
            diagnostics = _bounded_text(exc)
            self.event_store.append(
                "wmx3/tool-rejected",
                {
                    "attempt_id": attempt_id,
                    "candidate_index": candidate_index,
                    "error_kind": "program_read",
                    "message": diagnostics,
                },
            )
            return (
                _submission_response(
                    status="rejected",
                    attempt_id=attempt_id,
                    candidate_index=candidate_index,
                    submission=None,
                    error_kind="program_read",
                    repairable=True,
                    diagnostics=diagnostics,
                ),
                None,
            )

        self._submission_requests += 1
        if submission.sha256 != expected_sha256:
            diagnostics = (
                "Program.cpp changed between the Harness tool preflight and the "
                f"Python host read ({expected_sha256} != {submission.sha256})."
            )
            self.event_store.append(
                "wmx3/tool-rejected",
                {
                    "attempt_id": attempt_id,
                    "candidate_index": candidate_index,
                    "error_kind": "workspace_diverged",
                    "expected_sha256": expected_sha256,
                    "actual_sha256": submission.sha256,
                },
            )
            return (
                _submission_response(
                    status="rejected",
                    attempt_id=attempt_id,
                    candidate_index=candidate_index,
                    submission=submission,
                    error_kind="workspace_diverged",
                    repairable=True,
                    diagnostics=diagnostics,
                ),
                None,
            )

        prior_hashes = {attempt["code_sha256"] for attempt in self._attempts}
        if submission.sha256 in prior_hashes:
            self._duplicate_code_sha = submission.sha256
            diagnostics = "The same Program.cpp SHA-256 was submitted more than once."
            self.event_store.append(
                "wmx3/duplicate-submit",
                {
                    "attempt_id": attempt_id,
                    "candidate_index": candidate_index,
                    "code_sha256": submission.sha256,
                },
            )
            failure = shared_wmx3_pipeline.validation_failure_outcome(
                [diagnostics],
                error_kind="duplicate_code_candidate",
            )
            return (
                _submission_response(
                    status="terminal_failure",
                    attempt_id=attempt_id,
                    candidate_index=candidate_index,
                    submission=submission,
                    error_kind="duplicate_code_candidate",
                    repairable=False,
                    diagnostics=diagnostics,
                ),
                failure.codereturn,
            )

        self.event_store.append(
            "wmx3/attempt-start",
            {
                "attempt_id": attempt_id,
                "candidate_index": candidate_index,
                "code_sha256": submission.sha256,
                "bytes": submission.bytes_count,
            },
        )
        outcome = shared_wmx3_pipeline.execute_wmx3_attempt(
            submission.code,
            endpoint=None,
            artifacts_dir=self.task_dir,
            send_code=self.send_code,
        )
        self.event_store.append(
            "wmx3/result",
            {
                "attempt_id": attempt_id,
                "candidate_index": candidate_index,
                "code_sha256": submission.sha256,
                "ok": outcome.ok,
                "error_kind": outcome.error_kind,
                "wmx3_run": outcome.wmx3_run,
                "codereturn": outcome.codereturn,
            },
        )
        record = {
            "attempt_id": attempt_id,
            "candidate_index": candidate_index,
            "code": submission.code,
            "code_sha256": submission.sha256,
            "bytes": submission.bytes_count,
            "ok": outcome.ok,
            "error_kind": outcome.error_kind,
            "wmx3_run": deepcopy(outcome.wmx3_run),
            "codereturn": outcome.codereturn,
        }
        self._attempts.append(record)

        diagnostics = "" if outcome.ok else _failure_text(outcome)
        if outcome.ok:
            status = "success"
            repairable = False
        elif (
            outcome.error_kind in CORRECTABLE_WMX3_ERRORS
            and (self.max_correction_attempts is None or candidate_index < self.max_correction_attempts)
        ):
            status = "repairable_failure"
            repairable = True
        else:
            status = "terminal_failure"
            repairable = False
        response = _submission_response(
            status=status,
            attempt_id=attempt_id,
            candidate_index=candidate_index,
            submission=submission,
            error_kind=outcome.error_kind,
            repairable=repairable,
            diagnostics=diagnostics,
            wmx3_run=outcome.wmx3_run,
        )
        return response, outcome.codereturn

    def snapshot(self) -> dict[str, Any]:
        with self._condition:
            return {
                "attempts": deepcopy(self._attempts),
                "submission_requests": self._submission_requests,
                "request_sha256": deepcopy(self._request_sha256),
                "terminal_response": deepcopy(self._terminal_response),
                "terminal_codereturn": self._terminal_codereturn,
                "duplicate_code_sha": self._duplicate_code_sha,
                "active_attempt_id": self._active_attempt_id,
            }


__all__ = [
    "BRIDGE_PATH",
    "CORRECTABLE_WMX3_ERRORS",
    "SendCode",
    "Wmx3SubmitBridge",
]
