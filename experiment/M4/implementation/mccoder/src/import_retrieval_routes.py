"""Validate and explicitly import distilled M4 retrieval routes into SQLite.

The default mode prints an import preview and does not create or mutate a
database. Use ``--commit`` to write; a missing database additionally requires
``--initialize``. Original tool names and arguments are always reconstructed
from the Harness Session rather than trusted from model-produced artifacts.
"""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from typing import Any

from .retrieval_history import (
    RETRIEVAL_TOOLS, _location,
    database_path,
    initialize_database,
    insert_records,
)
from .task_code import normalize_implementation, successful_task_implementation


MAX_LOCATIONS_PER_EVENT = 50
ALLOWED_PATH_PATTERN = re.compile(
    r"(?:wmx3_kb/grep_docs/(?:api|guide)/[^\s<>\"'` :]+"
    r"|SampleCode/WMX3API_MCEval_Samplecodes_cpp\.txt)"
)
LINE_PATTERN = re.compile(r"^Line\s+(\d+):")
SOURCE_TASK_PATTERN = re.compile(r"(?:^|-)task(\d+)(?:-|$)", re.IGNORECASE)


def _load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read JSON from {path}: {exc}") from exc


def _load_session(path: Path):
    records = []
    try:
        for line_number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(),
            start=1,
        ):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid session JSON at line {line_number}: {exc}"
                ) from exc
    except OSError as exc:
        raise ValueError(f"Cannot read Session {path}: {exc}") from exc
    if not records:
        raise ValueError("Session is empty")
    return records


def _tool_result_text(message):
    """Return the rendered text from one persisted native Tool Result."""
    if not isinstance(message, dict):
        return ""
    for outer in message.get("content", []):
        if not isinstance(outer, dict):
            continue
        if outer.get("type") == "text" and isinstance(outer.get("text"), str):
            return outer["text"]
        if outer.get("type") != "tool-result":
            continue
        for inner in outer.get("content", []):
            if isinstance(inner, dict) and inner.get("type") == "text":
                return inner.get("text", "")
    return ""


def index_session(records):
    """Index original calls and their paired results by Session event ID."""
    calls_by_event = {}
    event_by_call_id = {}
    results_by_call_id = {}
    for record in records:
        data = record.get("data", {})
        if record.get("type") == "tool/call":
            event_id = str(record.get("seq"))
            call_id = data.get("callId")
            arguments = data.get("arguments", {})
            if isinstance(arguments, str):
                try:
                    arguments = json.loads(arguments)
                except json.JSONDecodeError as exc:
                    raise ValueError(
                        f"Invalid arguments JSON for event {event_id}"
                    ) from exc
            if not isinstance(call_id, str) or not isinstance(arguments, dict):
                raise ValueError(f"Malformed tool call at event {event_id}")
            call = {
                "event_id": event_id,
                "call_id": call_id,
                "tool": data.get("name"),
                "arguments": arguments,
            }
            calls_by_event[event_id] = call
            event_by_call_id[call_id] = event_id
        elif record.get("type") == "tool/result":
            message = data.get("message", {})
            call_id = message.get("source", {}).get("callId")
            if isinstance(call_id, str):
                results_by_call_id[call_id] = {
                    "seq": str(record.get("seq")),
                    "text": _tool_result_text(message),
                }
    return calls_by_event, event_by_call_id, results_by_call_id


def infer_source_task(source_run):
    match = SOURCE_TASK_PATTERN.search(source_run)
    if not match:
        raise ValueError(
            "Cannot infer source_task from source_run; pass --source-task"
        )
    return f"task{match.group(1)}"


def _clean_path(candidate):
    return candidate.rstrip(".,:;)]}`")


def _result_locations(tool, arguments, result_text):
    if tool in {"graph_search", "graph_expand", "graph_read"}:
        # Only consume explicit, tool-owned location metadata. A path mentioned
        # inside historical code or an observation is not a documentation hit.
        try:
            result = json.loads(result_text)
            if (not isinstance(result, dict) or result.get("schema_version") != 1
                    or result.get("tool") != tool or result.get("status") != "ok"
                    or not re.fullmatch(r"[0-9a-f]{64}", result.get("snapshot_sha256", ""))
                    or not isinstance(result.get("document_locations"), list)):
                return []
            return [_location(location) for location in result["document_locations"][:MAX_LOCATIONS_PER_EVENT]]
        except (ValueError, TypeError):
            return []
    if tool == "read":
        file_path = arguments.get("file_path")
        if not isinstance(file_path, str) or not ALLOWED_PATH_PATTERN.fullmatch(file_path):
            return []
        location = {"read_path": file_path}
        for key in ("offset", "limit"):
            if type(arguments.get(key)) is int:
                location[key] = arguments[key]
        return [location]

    locations = []
    seen_paths = set()
    current_path = None
    for line in result_text.splitlines():
        raw_matches = list(ALLOWED_PATH_PATTERN.finditer(line))
        matches = [_clean_path(match.group(0)) for match in raw_matches]
        if matches:
            current_path = matches[0]
            for path, match in zip(matches, raw_matches):
                if path not in seen_paths:
                    location = {"read_path": path}
                    span = re.match(r':(\d+)-(\d+)(?:\b|$)', line[match.end():])
                    if span is not None:
                        start, end = (int(value) for value in span.groups())
                        if 1 <= start <= end:
                            location.update(offset=start, limit=min(2000, end-start+1))
                    locations.append(location)
                    seen_paths.add(path)
            if len(locations) >= MAX_LOCATIONS_PER_EVENT:
                break
        line_match = LINE_PATTERN.match(line)
        if current_path is not None and line_match:
            line_number = int(line_match.group(1))
            # Upgrade the path-only discovery to its first concrete span.
            for index, location in enumerate(locations):
                if location == {"read_path": current_path}:
                    locations[index] = {
                        "read_path": current_path,
                        "offset": max(1, line_number - 5),
                        "limit": 20,
                    }
                    break
            if len(locations) >= MAX_LOCATIONS_PER_EVENT:
                break
    return locations[:MAX_LOCATIONS_PER_EVENT]


def _stable_path_id(source_run, question, event_ids):
    identity = json.dumps(
        {
            "source_run": source_run,
            "question": question,
            "event_ids": event_ids,
        },
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )
    return f"m4-route-{sha256(identity.encode()).hexdigest()[:24]}"


def build_import_records(
    resolved,
    session_records,
    *,
    source_task=None,
    status="uncertain",
    evidence="",
    implementation=None,
):
    """Build database records after cross-checking a resolved artifact."""
    if status not in {"useful", "ineffective", "uncertain"}:
        raise ValueError("Invalid route status")
    if status != "uncertain" and not evidence.strip():
        raise ValueError("Known route status requires non-empty evidence")
    if not isinstance(resolved, dict) or not isinstance(resolved.get("routes"), list):
        raise ValueError("resolved_routes must contain a routes array")
    source_run = resolved.get("source_run")
    if not isinstance(source_run, str) or not source_run.strip():
        raise ValueError("resolved_routes must contain source_run")
    session_ids = {
        record.get("id")
        for record in session_records
        if record.get("type") == "session" and isinstance(record.get("id"), str)
    }
    if session_ids and source_run not in session_ids:
        raise ValueError("resolved source_run differs from Session identity")
    source_task = source_task or infer_source_task(source_run)
    implementation = (
        normalize_implementation(implementation)
        if implementation is not None
        else None
    )
    calls, _event_by_call_id, results = index_session(session_records)

    events_by_identity = {}
    paths = []
    assigned_events = set()
    for route in resolved["routes"]:
        if not isinstance(route, dict):
            raise ValueError("route must be an object")
        apis = route.get("apis")
        question = route.get("question")
        steps = route.get("steps")
        if not isinstance(apis, list) or not apis:
            raise ValueError("route apis must be a non-empty list")
        if not isinstance(question, str) or not question.strip():
            raise ValueError("route question must be non-empty text")
        if not isinstance(steps, list) or not steps:
            raise ValueError("route steps must be a non-empty list")

        event_ids = []
        purposes = []
        references = []
        for step in steps:
            event_id = str(step.get("event_id"))
            if event_id in assigned_events:
                raise ValueError("event assigned to multiple imported routes")
            assigned_events.add(event_id)
            call = calls.get(event_id)
            if call is None:
                raise ValueError(f"event {event_id} is absent from Session")
            if call["tool"] not in RETRIEVAL_TOOLS:
                raise ValueError(f"event {event_id} is not a retrieval call")
            if step.get("tool") != call["tool"]:
                raise ValueError(f"event {event_id} tool differs from Session")
            if step.get("arguments") != call["arguments"]:
                raise ValueError(f"event {event_id} arguments differ from Session")
            result = results.get(call["call_id"])
            if result is None:
                raise ValueError(f"event {event_id} has no paired Tool Result")
            result_text = result["text"]
            record = {
                "source_run": source_run,
                "event_id": event_id,
                "source_task": source_task,
                "tool": call["tool"],
                "arguments": call["arguments"],
                "result_source": f"session.jsonl#seq={result['seq']}",
                "document_version": (
                    f"tool-result-sha256:{sha256(result_text.encode()).hexdigest()}"
                ),
                "locations": _result_locations(
                    call["tool"],
                    call["arguments"],
                    result_text,
                ),
            }
            events_by_identity[(source_run, event_id)] = record
            event_ids.append(event_id)
            references.append({"source_run": source_run, "event_id": event_id})
            purpose = step.get("purpose")
            if isinstance(purpose, str) and purpose.strip():
                purposes.append(purpose.strip())

        if any(not event_id.isdigit() for event_id in event_ids):
            raise ValueError("route event IDs must be numeric Session sequence IDs")
        if event_ids != sorted(event_ids, key=int):
            raise ValueError("route events are not in original Session order")

        path = {
            "path_id": _stable_path_id(source_run, question, event_ids),
            "apis": apis,
            "question": question.strip(),
            "summary": " ".join(purposes) or question.strip(),
            "status": status,
            "evidence": evidence.strip(),
            "events": references,
        }
        if implementation is not None:
            path["implementation"] = implementation
        paths.append(path)

    return {
        "schema_version": 1,
        "source_run": source_run,
        "source_task": source_task,
        "implementation": implementation,
        "events": list(events_by_identity.values()),
        "paths": paths,
    }


def validate_import_records(records):
    """Exercise the real storage contract without touching the target database."""
    with TemporaryDirectory(prefix="m4-history-import-") as directory:
        scratch = Path(directory) / "history.sqlite3"
        initialize_database(scratch)
        insert_records(
            scratch,
            events=records["events"],
            paths=records["paths"],
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--session", type=Path, required=True)
    parser.add_argument("--resolved-routes", type=Path, required=True)
    parser.add_argument("--database", type=Path, default=None)
    parser.add_argument("--source-task")
    parser.add_argument(
        "--status",
        choices=["useful", "ineffective", "uncertain"],
        default="uncertain",
    )
    parser.add_argument("--evidence", default="")
    parser.add_argument("--preview-output", type=Path)
    parser.add_argument("--commit", action="store_true")
    parser.add_argument("--initialize", action="store_true")
    args = parser.parse_args()

    if args.initialize and not args.commit:
        parser.error("--initialize requires --commit")
    if args.status != "uncertain" and not args.evidence.strip():
        parser.error("known --status requires non-empty --evidence")

    resolved = _load_json(args.resolved_routes)
    session_records = _load_session(args.session)
    discovered_implementation = successful_task_implementation(args.session)
    embedded_implementation = resolved.get("implementation")
    if embedded_implementation is not None:
        embedded_implementation = normalize_implementation(embedded_implementation)
        if discovered_implementation is None:
            raise ValueError(
                "resolved implementation cannot be verified against successful task artifacts"
            )
        if embedded_implementation != discovered_implementation:
            raise ValueError("resolved implementation differs from Program.cpp")
    records = build_import_records(
        resolved,
        session_records,
        source_task=args.source_task,
        status=args.status,
        evidence=args.evidence,
        implementation=discovered_implementation,
    )
    validate_import_records(records)
    rendered = json.dumps(records, ensure_ascii=False, indent=2)
    if args.preview_output is not None:
        args.preview_output.parent.mkdir(parents=True, exist_ok=True)
        with args.preview_output.open("x", encoding="utf-8") as output:
            output.write(rendered)

    target = (args.database or database_path()).absolute()
    if not args.commit:
        print(rendered)
        print(
            json.dumps(
                {
                    "mode": "preview",
                    "database": str(target),
                    "event_count": len(records["events"]),
                    "path_count": len(records["paths"]),
                },
                ensure_ascii=False,
            )
        )
        return

    if not target.exists():
        if not args.initialize:
            raise SystemExit(
                "Database is missing; add --initialize for explicit first creation."
            )
        initialize_database(target)
    elif args.initialize:
        raise SystemExit("Database already exists; omit --initialize.")
    insert_records(target, events=records["events"], paths=records["paths"])
    print(
        json.dumps(
            {
                "mode": "committed",
                "database": str(target),
                "event_count": len(records["events"]),
                "path_count": len(records["paths"]),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
