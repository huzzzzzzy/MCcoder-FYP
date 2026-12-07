"""Small append-only host audit log for the M2 evaluation boundary."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json
import os
from pathlib import Path
from threading import Lock
from typing import Any, Mapping


EXECUTION_EVENT_FILE = "execution_events.jsonl"

_PROVIDER_TRANSPORT_CODES = frozenset(
    {
        "RATE_LIMIT",
        "SERVER",
        "STREAM_CLOSED",
        "TIMEOUT",
        "TRANSPORT",
    }
)
_PROVIDER_AUTH_CODES = frozenset(
    {
        "AUTH",
        "INVALID_CREDENTIAL",
        "MISSING_CREDENTIAL",
    }
)


@dataclass(frozen=True, slots=True)
class HarnessProviderFailure:
    """Provider failure projected from native Harness terminal events."""

    code: str
    message: str
    error_kind: str


class ExecutionEventStore:
    """Append and fsync one JSON object per host-side lifecycle event."""

    def __init__(self, task_dir: Path, *, resume_existing: bool = False) -> None:
        self.path = Path(task_dir) / EXECUTION_EVENT_FILE
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._seq = (
            len(load_execution_events(self.path))
            if resume_existing
            else 0
        )
        self._lock = Lock()

    @property
    def count(self) -> int:
        return self._seq

    def append(self, event_type: str, data: Mapping[str, Any] | None = None) -> dict[str, Any]:
        with self._lock:
            self._seq += 1
            event = {
                "schema_version": 1,
                "seq": self._seq,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "type": str(event_type),
                "data": dict(data or {}),
            }
            encoded = (
                json.dumps(event, ensure_ascii=False, separators=(",", ":"), default=str)
                + "\n"
            ).encode("utf-8")
            descriptor = os.open(
                self.path,
                os.O_WRONLY | os.O_CREAT | os.O_APPEND,
                0o600,
            )
            try:
                os.write(descriptor, encoded)
                os.fsync(descriptor)
            finally:
                os.close(descriptor)
            return event


def load_execution_events(path: Path) -> list[dict[str, Any]]:
    """Load and validate one complete M2 host event log.

    Args:
        path: Exact ``execution_events.jsonl`` path.

    Returns:
        Events in their durable sequence order.
    """
    source = Path(path)
    try:
        lines = source.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"M2 execution event log not found: {source}") from exc
    events: list[dict[str, Any]] = []
    for expected_seq, line in enumerate(lines, start=1):
        if not line.strip():
            raise ValueError(
                f"M2 execution event log contains a blank line at {expected_seq}: {source}"
            )
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"M2 execution event log contains invalid JSON at line "
                f"{expected_seq}: {source}"
            ) from exc
        if not isinstance(event, dict):
            raise ValueError(
                f"M2 execution event {expected_seq} is not an object: {source}"
            )
        if event.get("schema_version") != 1 or event.get("seq") != expected_seq:
            raise ValueError(
                f"M2 execution event sequence is invalid at line "
                f"{expected_seq}: {source}"
            )
        events.append(event)
    if not events:
        raise ValueError(f"M2 execution event log is empty: {source}")
    return events


def summarize_harness_events(events: list[dict[str, Any]]) -> dict[str, int]:
    """Derive compact counters without copying Harness events into result JSON."""
    metrics = {
        "event_count": len(events),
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
    for event in events:
        event_type = event.get("type")
        data = event.get("data")
        data = data if isinstance(data, dict) else {}
        if event_type == "assistant/message":
            metrics["main_model_calls"] += 1
            usage = data.get("usage")
            if isinstance(usage, dict):
                metrics["main_model_input_tokens"] += int(
                    usage.get("inputTokens") or 0
                )
                metrics["main_model_output_tokens"] += int(
                    usage.get("outputTokens") or 0
                )
            else:
                metrics["main_model_usage_missing_calls"] += 1
        elif event_type == "tool/call":
            metrics["tool_calls"] += 1
        elif event_type == "tool/result":
            metrics["tool_results"] += 1
        elif event_type == "compaction/summary":
            metrics["compaction_count"] += 1
            usage = data.get("usage")
            if isinstance(usage, dict):
                metrics["compaction_input_tokens"] += int(
                    usage.get("inputTokens") or 0
                )
                metrics["compaction_output_tokens"] += int(
                    usage.get("outputTokens") or 0
                )
            else:
                metrics["compaction_usage_missing_calls"] += 1
    return metrics


def _terminal_failure(event: Mapping[str, Any]) -> tuple[str, str] | None:
    """Extract one native LLM error from an assistant chunk or turn boundary."""
    event_type = event.get("type")
    raw_data = event.get("data")
    data = raw_data if isinstance(raw_data, Mapping) else {}
    failure: Any = None
    if event_type == "assistant/chunk":
        raw_chunk = data.get("chunk")
        chunk = raw_chunk if isinstance(raw_chunk, Mapping) else {}
        raw_reason = chunk.get("reason") if chunk.get("type") == "finish" else None
        reason = raw_reason if isinstance(raw_reason, Mapping) else {}
        if reason.get("kind") == "error":
            failure = reason.get("failure")
    elif event_type == "turn/end":
        raw_reason = data.get("reason")
        reason = raw_reason if isinstance(raw_reason, Mapping) else {}
        if reason.get("kind") == "error":
            failure = reason.get("error")
    if not isinstance(failure, Mapping):
        return None
    code = str(failure.get("code") or "").strip()
    message = str(failure.get("message") or "").strip()
    if not code:
        return None
    return code, message or f"Provider failed with {code}."


def harness_provider_failure(
    events: list[dict[str, Any]],
) -> HarnessProviderFailure | None:
    """Return the latest provider terminal failure with a host error category."""
    for event in reversed(events):
        extracted = _terminal_failure(event)
        if extracted is None:
            continue
        code, message = extracted
        if code in _PROVIDER_TRANSPORT_CODES:
            error_kind = "harness_provider_transport"
        elif code in _PROVIDER_AUTH_CODES:
            error_kind = "harness_provider_auth"
        else:
            error_kind = "harness_provider_error"
        return HarnessProviderFailure(
            code=code,
            message=message,
            error_kind=error_kind,
        )
    return None


def merge_metrics(total: dict[str, int], current: Mapping[str, int]) -> None:
    for key, value in current.items():
        total[key] = int(total.get(key, 0)) + int(value)


__all__ = [
    "EXECUTION_EVENT_FILE",
    "ExecutionEventStore",
    "HarnessProviderFailure",
    "harness_provider_failure",
    "load_execution_events",
    "merge_metrics",
    "summarize_harness_events",
]
