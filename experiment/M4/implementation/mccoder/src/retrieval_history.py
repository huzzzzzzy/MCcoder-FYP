"""Explicitly populated SQLite retrieval memory for M4.

Queries never create a database. ``source_run`` identifies the original run,
independently of a copied log's current location. No LLM call or automatic log
import is performed here.
"""

from __future__ import annotations

from contextlib import closing
import json
import os
from pathlib import Path, PurePosixPath
import re
import sqlite3
from time import perf_counter
import unicodedata

from .task_code import normalize_implementation


SCHEMA_VERSION = 1
RETRIEVAL_TOOLS = frozenset({"grep", "vector_search", "read", "graph_search", "graph_expand", "graph_read"})
DEFAULT_HISTORY_PATH = Path(__file__).resolve().parents[3] / "memory/initial_experience/history.sqlite3"
MAX_RESPONSE_BYTES = 48_000
MAX_PROMPT_HISTORY_BYTES = 60_000
MAX_PROMPT_HISTORY_HIT_BYTES = 32_000


class HistoryError(Exception):
    """A database error distinct from an ordinary retrieval miss."""


def database_path() -> Path:
    return Path(
        os.environ.get("M4_HISTORY_DB", str(DEFAULT_HISTORY_PATH))
    ).expanduser().absolute()


def _text(value, label, limit=2000):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(
            f"{label} must be non-empty text of at most {limit} characters"
        )
    if any(ord(char) < 32 and char not in "\n\t\r" for char in value):
        raise ValueError(f"{label} contains control characters")
    return value.strip()


def normalize_api(value):
    value = unicodedata.normalize("NFKC", _text(value, "api", 256))
    return re.sub(r"\s+", "", value).removesuffix("()").casefold()


def validate_query(api, question, top_k):
    api = _text(api, "api", 256)
    question = _text(question, "question")
    if type(top_k) is not int or not 1 <= top_k <= 5:
        raise ValueError("top_k must be an integer in 1..5")
    return api, question, top_k


def _location(value):
    if not isinstance(value, dict):
        raise ValueError("location must be an object")
    raw = _text(value.get("read_path"), "read_path", 2000)
    path = PurePosixPath(raw)
    if (
        path.is_absolute()
        or "\\" in raw
        or any(part in {"", ".", ".."} for part in raw.split("/"))
    ):
        raise ValueError("unsafe read_path")
    if not (
        raw.startswith("wmx3_kb/grep_docs/api/")
        or raw.startswith("wmx3_kb/grep_docs/guide/")
        or raw == "SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt"
    ):
        raise ValueError("read_path outside allowed documentation")
    result = {"read_path": raw}
    for key in ("offset", "limit"):
        if key in value:
            if (
                type(value[key]) is not int
                or value[key] < 1
                or (key == "limit" and value[key] > 2000)
            ):
                raise ValueError(f"invalid location {key}")
            result[key] = value[key]
    return result


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def _connect(path, mode):
    path = Path(path).absolute()
    if path.is_symlink():
        raise HistoryError("unsafe_database: symbolic link")
    connection = sqlite3.connect(
        path.as_uri() + f"?mode={mode}",
        uri=True,
        timeout=5,
    )
    connection.execute("PRAGMA foreign_keys=ON")
    if mode == "ro":
        connection.execute("PRAGMA query_only=ON")
    return connection


def _version(connection):
    version = connection.execute("PRAGMA user_version").fetchone()[0]
    if version != SCHEMA_VERSION:
        raise HistoryError(f"unsupported_version: {version}")
    return version


def initialize_database(path):
    """Create a history database explicitly and refuse to overwrite a file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb"):
        pass
    with closing(_connect(path, "rw")) as connection, connection:
        connection.executescript(
            """
            CREATE TABLE events(
                source_run TEXT,
                event_id TEXT,
                payload TEXT NOT NULL,
                PRIMARY KEY(source_run,event_id)
            );
            CREATE TABLE paths(path_id TEXT PRIMARY KEY, payload TEXT NOT NULL);
            CREATE TABLE path_events(
                path_id TEXT REFERENCES paths(path_id),
                position INTEGER,
                source_run TEXT,
                event_id TEXT,
                PRIMARY KEY(path_id,position),
                FOREIGN KEY(source_run,event_id)
                    REFERENCES events(source_run,event_id)
            );
            PRAGMA user_version=1;
            """
        )


def insert_records(path, *, events=(), paths=()):
    """Insert one atomic batch; conflicting identities reject the batch."""
    with closing(_connect(path, "rw")) as connection, connection:
        _version(connection)
        for event in events:
            record = dict(event)
            for key in (
                "source_run",
                "event_id",
                "source_task",
                "result_source",
                "document_version",
            ):
                record[key] = _text(record.get(key), key)
            if record.get("tool") not in RETRIEVAL_TOOLS:
                raise ValueError("unsupported retrieval tool")
            if not isinstance(record.get("arguments"), dict):
                raise ValueError("arguments must be an object")
            if not isinstance(record.get("locations", []), list):
                raise ValueError("locations must be a list")
            record["locations"] = [
                _location(location) for location in record.get("locations", [])
            ]
            identity = (record["source_run"], record["event_id"])
            payload = _json(record)
            old = connection.execute(
                "SELECT payload FROM events WHERE source_run=? AND event_id=?",
                identity,
            ).fetchone()
            if old and old[0] != payload:
                raise ValueError("conflicting original event identity")
            connection.execute(
                "INSERT OR IGNORE INTO events VALUES(?,?,?)",
                (*identity, payload),
            )

        for item in paths:
            record = dict(item)
            for key in ("path_id", "question", "summary"):
                record[key] = _text(record.get(key), key)
            if not isinstance(record.get("apis"), list) or not record["apis"]:
                raise ValueError("apis must be a non-empty list")
            record["apis"] = sorted(
                set(normalize_api(api) for api in record["apis"])
            )
            if record.get("status") not in {
                "useful",
                "ineffective",
                "uncertain",
            }:
                raise ValueError("invalid status")
            if not isinstance(record.get("evidence"), str):
                raise ValueError("evidence must be text")
            if record["status"] != "uncertain" and not record["evidence"].strip():
                raise ValueError("known outcome requires evidence")
            if "implementation" in record:
                record["implementation"] = normalize_implementation(
                    record["implementation"]
                )
            references = record.get("events")
            if not isinstance(references, list) or not references:
                raise ValueError("events must be a non-empty ordered list")
            for reference in references:
                source_run = _text(reference.get("source_run"), "source_run")
                event_id = _text(reference.get("event_id"), "event_id")
                exists = connection.execute(
                    "SELECT 1 FROM events WHERE source_run=? AND event_id=?",
                    (source_run, event_id),
                ).fetchone()
                if not exists:
                    raise ValueError("missing referenced event")

            payload = _json(record)
            old = connection.execute(
                "SELECT payload FROM paths WHERE path_id=?",
                (record["path_id"],),
            ).fetchone()
            if old and old[0] != payload:
                previous = json.loads(old[0])
                enriched = dict(record)
                enriched.pop("implementation", None)
                if "implementation" in record and previous == enriched:
                    connection.execute(
                        "UPDATE paths SET payload=? WHERE path_id=?",
                        (payload, record["path_id"]),
                    )
                else:
                    raise ValueError("conflicting path identity")
            else:
                connection.execute(
                    "INSERT OR IGNORE INTO paths VALUES(?,?)",
                    (record["path_id"], payload),
                )
            for position, reference in enumerate(references):
                connection.execute(
                    "INSERT OR IGNORE INTO path_events VALUES(?,?,?,?)",
                    (
                        record["path_id"],
                        position,
                        reference["source_run"],
                        reference["event_id"],
                    ),
                )


def _terms(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    words = set(re.findall(r"[a-z0-9_]+", text))
    for span in re.findall(r"[\u3400-\u9fff]+", text):
        words.update(span[index:index + 2] for index in range(max(1, len(span) - 1)))
    return words


def _bounded(value, limit=600):
    """Bound tool arguments without changing document-location fields."""
    if isinstance(value, str):
        return value[:limit]
    if isinstance(value, list):
        return [_bounded(item, limit) for item in value[:10]]
    if isinstance(value, dict):
        return {
            str(key)[:100]: _bounded(item, limit)
            for key, item in list(value.items())[:10]
        }
    return value


def _path_steps(connection, path_id, *, bound_arguments=True):
    steps = [
        json.loads(row[0])
        for row in connection.execute(
            "SELECT e.payload FROM path_events p "
            "JOIN events e USING(source_run,event_id) "
            "WHERE p.path_id=? ORDER BY p.position",
            (path_id,),
        )
    ]
    for step in steps:
        step["locations"] = [
            _location(location) for location in step.get("locations", [])
        ]
        if bound_arguments:
            arguments = _bounded(step["arguments"])
            step["truncated"] = arguments != step["arguments"]
            step["arguments"] = arguments
        else:
            step["truncated"] = False
    return steps


def load_history_paths(path):
    """Load every validated route from the SQLite source in read-only mode.

    The SQLite file is the auditable import/build source for M4's persisted
    vector index. Runtime task preparation never calls this function.
    """
    target = Path(path)
    if target.is_symlink():
        raise HistoryError("unsafe_database: symbolic link")
    if not target.is_file():
        raise HistoryError("source_database_missing")
    try:
        with closing(_connect(target, "ro")) as connection:
            _version(connection)
            rows = connection.execute(
                "SELECT path_id,payload FROM paths ORDER BY path_id"
            ).fetchall()
            records = []
            for path_id, payload in rows:
                record = json.loads(payload)
                if not isinstance(record, dict) or record.get("path_id") != path_id:
                    raise ValueError("path identity mismatch")
                for key in ("question", "summary", "status", "evidence"):
                    if not isinstance(record.get(key), str):
                        raise ValueError(f"invalid path field: {key}")
                if not isinstance(record.get("apis"), list) or not record["apis"]:
                    raise ValueError("invalid path APIs")
                if "implementation" in record:
                    record["implementation"] = normalize_implementation(
                        record["implementation"]
                    )
                record = dict(record)
                record["steps"] = _path_steps(
                    connection,
                    path_id,
                    bound_arguments=False,
                )
                for step in record["steps"]:
                    step.pop("truncated", None)
                records.append(record)
            return records
    except HistoryError:
        raise
    except (sqlite3.Error, ValueError, KeyError, TypeError, OSError) as exc:
        raise HistoryError(f"invalid_database: {type(exc).__name__}") from exc


def _bounded_hit(path_id, record, *, score=None, overlap_terms=None):
    hit = {
        **record,
        "path_id": path_id,
        "truncated": False,
    }
    if score is not None:
        hit["score"] = round(float(score), 6)
    if overlap_terms is not None:
        hit["overlap_terms"] = int(overlap_terms)
    for step in hit["steps"]:
        hit["truncated"] |= bool(step.pop("truncated", False))
    for key in ("summary", "evidence"):
        if len(hit[key]) > 1000:
            hit[key] = hit[key][:1000]
            hit["truncated"] = True
    while len(_json(hit).encode()) > MAX_PROMPT_HISTORY_HIT_BYTES and hit["steps"]:
        hit["steps"].pop()
        hit["truncated"] = True
    return hit


def search_history(path, api, question, top_k=3):
    """Query an explicitly populated history database in read-only mode."""
    api, question, top_k = validate_query(api, question, top_k)
    started = perf_counter()
    result = {
        "schema_version": 1,
        "api": api,
        "question": question,
        "top_k": top_k,
        "database_version": None,
        "status": "missing",
        "hits": [],
        "truncated": False,
        "guidance": (
            "Evaluate relevance and read current documentation; otherwise use "
            "ordinary retrieval."
        ),
    }
    try:
        if Path(path).is_symlink():
            raise HistoryError("unsafe_database: symbolic link")
        if not Path(path).exists():
            return result
        with closing(_connect(path, "ro")) as connection:
            result["database_version"] = _version(connection)
            rows = connection.execute(
                "SELECT path_id,payload FROM paths ORDER BY path_id"
            ).fetchall()
            result["status"] = "empty" if not rows else "no_match"
            candidates = []
            terms = _terms(question)
            for path_id, payload in rows:
                record = json.loads(payload)
                if normalize_api(api) not in record["apis"]:
                    continue
                score = len(
                    terms & _terms(record["question"] + " " + record["summary"])
                ) / max(1, len(terms))
                candidates.append((-score, path_id, record))

            for negative_score, path_id, record in sorted(candidates)[:top_k]:
                steps = _path_steps(connection, path_id)
                hit = {
                    **record,
                    "score": -negative_score,
                    "steps": steps,
                    "truncated": False,
                }
                for step in hit["steps"]:
                    hit["truncated"] |= bool(step.pop("truncated", False))
                for key in ("summary", "evidence"):
                    if len(hit[key]) > 1000:
                        hit[key] = hit[key][:1000]
                        hit["truncated"] = True
                while (
                    len(_json(hit).encode()) > MAX_PROMPT_HISTORY_HIT_BYTES - 500
                    and hit["steps"]
                ):
                    hit["steps"].pop()
                    hit["truncated"] = True
                if len(_json(hit).encode()) > MAX_PROMPT_HISTORY_HIT_BYTES:
                    result["truncated"] = True
                    continue
                result["hits"].append(hit)
                result["truncated"] |= hit["truncated"]

            while (
                len(_json(result).encode()) > MAX_RESPONSE_BYTES - 3000
                and result["hits"]
            ):
                result["hits"].pop()
                result["truncated"] = True
            if result["hits"]:
                result["status"] = "ok"
    except HistoryError:
        raise
    except (sqlite3.Error, ValueError, KeyError, TypeError, OSError) as exc:
        raise HistoryError(f"invalid_database: {type(exc).__name__}") from exc
    finally:
        result["elapsed_ms"] = round((perf_counter() - started) * 1000, 3)
        result["hit_count"] = len(result["hits"])
    return result
