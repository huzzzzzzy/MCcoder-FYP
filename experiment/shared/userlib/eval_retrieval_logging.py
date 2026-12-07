"""Durable per-task logging for every retrieval stage or Agent search round."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any, Mapping


_RETRIEVAL_CALL_LOG_PATTERN = re.compile(r"^(\d+)_.+\.json$")


def _safe_call_name(call_name: str) -> str:
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(call_name)).strip("_")
    return safe_name or "retrieval"


def save_retrieval_call(
    task_dir: Path,
    call_name: str,
    payload: Mapping[str, Any],
    *,
    log_path: Path | None = None,
) -> Path:
    """Append one complete retrieval result as a numbered UTF-8 JSON file."""
    if log_path is not None:
        path = Path(log_path)
        match = _RETRIEVAL_CALL_LOG_PATTERN.match(path.name)
        if match is None:
            raise ValueError(
                "Explicit retrieval log path must start with a numeric sequence."
            )
        sequence = int(match.group(1))
        path.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "call_sequence": sequence,
            "call_type": "retrieval",
            "retrieval_sequence": sequence,
            "retrieval_call": str(call_name),
            **dict(payload),
        }
        with path.open("x", encoding="utf-8") as stream:
            json.dump(
                record,
                stream,
                ensure_ascii=False,
                indent=2,
                default=str,
            )
            stream.write("\n")
        return path

    log_dir = Path(task_dir) / "retrieval_calls"
    log_dir.mkdir(parents=True, exist_ok=True)

    existing_sequences = [
        int(match.group(1))
        for path in log_dir.iterdir()
        if path.is_file()
        and (match := _RETRIEVAL_CALL_LOG_PATTERN.match(path.name)) is not None
    ]
    sequence = max(existing_sequences, default=0) + 1
    safe_name = _safe_call_name(call_name)

    while True:
        log_path = log_dir / f"{sequence:02d}_{safe_name}.json"
        record = {
            "retrieval_sequence": sequence,
            "retrieval_call": str(call_name),
            **dict(payload),
        }
        try:
            with log_path.open("x", encoding="utf-8") as stream:
                json.dump(
                    record,
                    stream,
                    ensure_ascii=False,
                    indent=2,
                    default=str,
                )
                stream.write("\n")
            return log_path
        except FileExistsError:
            sequence += 1


__all__ = ["save_retrieval_call"]
