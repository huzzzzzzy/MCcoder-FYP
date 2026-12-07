"""Transactional ReasoningBank tasks, source-query vectors and source lineage."""
from __future__ import annotations

from contextlib import contextmanager
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import sqlite3


SCHEMA_VERSION = 1


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    staged = path.with_suffix(path.suffix + ".tmp")
    staged.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(staged, path)


def normalize_vector(vector):
    values = [float(value) for value in vector]
    if not values or not all(math.isfinite(value) for value in values):
        raise ValueError("Invalid ReasoningBank embedding")
    norm = math.sqrt(sum(value * value for value in values))
    if not math.isfinite(norm) or norm == 0:
        raise ValueError("ReasoningBank embedding must have a finite nonzero norm")
    return [value / norm for value in values]


def validated_entry(entry, embedding_identity, task_id):
    items = entry.get("memory_items")
    lineage = entry.get("source_task_ids")
    if (not isinstance(entry.get("query"), str) or not entry["query"].strip()
            or entry.get("status") not in {"success", "failure", "multi_trajectory"}
            or not isinstance(items, list) or not 1 <= len(items) <= (5 if entry.get("status") == "multi_trajectory" else 3)
            or any(not isinstance(item, dict) or set(item) != {"title", "description", "content"}
                   or any(not isinstance(value, str) or not value.strip() for value in item.values()) for item in items)
            or not isinstance(lineage, list) or task_id not in lineage
            or any(type(source) is not int or source < 1 for source in lineage)):
        raise ValueError("Invalid M3 memory entry or source lineage")
    vector = normalize_vector(entry["embedding"])
    if len(vector) != embedding_identity["dimensions"]:
        raise ValueError("M3 memory embedding dimension mismatch")
    return {**entry, "embedding": vector, "source_task_ids": sorted(set(lineage))}


@contextmanager
def run_lock(root):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    with (root / "stream.lock").open("a") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise ValueError("M3 run is busy; tasks must execute serially") from exc
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


class ReasoningMemory:
    def __init__(self, path):
        self.path = Path(path).expanduser().absolute()

    def connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        return db

    def initialize(self, embedding_identity, *, initial=None, run_identity=None):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if initial is not None:
            initial = Path(initial).expanduser().resolve()
            if not initial.is_file() or initial == self.path.resolve():
                raise ValueError("M3 initial memory must be a separate existing SQLite snapshot")
            source = ReasoningMemory(initial)
            source.validate(embedding_identity)
            initial_sha = source.snapshot()["sha256"]
        else:
            initial_sha = None
        identity = {"initial_sha256": initial_sha, "run_identity": run_identity}
        if not self.path.exists():
            staged = self.path.with_suffix(".seed")
            if staged.exists():
                raise ValueError("Unpublished M3 memory seed exists; use a fresh output directory")
            if initial is not None:
                source.backup(staged)
            with sqlite3.connect(staged) as db:
                db.executescript("""
                    CREATE TABLE IF NOT EXISTS metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                    CREATE TABLE IF NOT EXISTS memories (
                        task_id INTEGER PRIMARY KEY, query TEXT NOT NULL,
                        embedding TEXT NOT NULL, memory_items TEXT NOT NULL,
                        status TEXT NOT NULL, source_task_ids TEXT NOT NULL,
                        evidence_sha256 TEXT NOT NULL);
                    CREATE TABLE IF NOT EXISTS observations (
                        position INTEGER PRIMARY KEY, task_id INTEGER UNIQUE NOT NULL,
                        evidence_sha256 TEXT NOT NULL, status TEXT NOT NULL);
                """)
                metadata = {"schema_version": SCHEMA_VERSION, "embedding_identity": embedding_identity,
                            "unguided_sources": True, "binding": identity}
                for key, value in metadata.items():
                    db.execute("INSERT OR REPLACE INTO metadata VALUES (?, ?)", (key, canonical(value)))
            os.replace(staged, self.path)
        self.validate(embedding_identity)
        with self.connect() as db:
            binding = json.loads(db.execute("SELECT value FROM metadata WHERE key='binding'").fetchone()[0])
        if binding != identity:
            raise ValueError("M3 initial snapshot or run settings changed; use a fresh output directory")

    def validate(self, embedding_identity):
        with sqlite3.connect(f"file:{self.path}?mode=ro", uri=True) as db:
            meta = {key: json.loads(value) for key, value in db.execute("SELECT key,value FROM metadata")}
            if (meta.get("schema_version") != SCHEMA_VERSION or meta.get("unguided_sources") is not True
                    or meta.get("embedding_identity") != embedding_identity):
                raise ValueError("M3 memory schema, unguided provenance or embedding identity mismatch")
            for task_id, query, vector, items, status, lineage in db.execute(
                    "SELECT task_id,query,embedding,memory_items,status,source_task_ids FROM memories"):
                validated_entry({"query": query, "embedding": json.loads(vector), "memory_items": json.loads(items),
                                 "status": status, "source_task_ids": json.loads(lineage)}, embedding_identity, task_id)

    def snapshot(self):
        with self.connect() as db:
            rows = [dict(row) for row in db.execute("SELECT * FROM memories ORDER BY task_id")]
            observations = [dict(row) for row in db.execute("SELECT * FROM observations ORDER BY position")]
            meta = {row["key"]: json.loads(row["value"]) for row in db.execute("SELECT * FROM metadata")}
        for row in rows:
            for key in ("embedding", "memory_items", "source_task_ids"):
                row[key] = json.loads(row[key])
        content = {"entries": rows, "observations": observations,
                   "embedding_identity": meta["embedding_identity"], "unguided_sources": meta["unguided_sources"]}
        return {**content, "sha256": digest(content), "task_count": len(rows),
                "memory_item_count": sum(len(row["memory_items"]) for row in rows)}

    def retrieve(self, snapshot, query_vector, *, task_id, instruction, top_k=1):
        query_vector = normalize_vector(query_vector)
        candidates = []
        for entry in snapshot["entries"]:
            if task_id in entry["source_task_ids"] or " ".join(entry["query"].split()) == " ".join(instruction.split()):
                continue
            vector = normalize_vector(entry["embedding"])
            if len(vector) != len(query_vector):
                raise ValueError("M3 query embedding dimension mismatch")
            score = sum(left * right for left, right in zip(query_vector, vector))
            candidates.append({**entry, "score": score})
        return sorted(candidates, key=lambda row: (-row["score"], row["task_id"]))[:top_k]

    def commit(self, *, snapshot, task_id, evidence_sha256, status, entry=None):
        """Publish all lessons and observed-task order in one transaction."""
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute("SELECT * FROM observations WHERE task_id=?", (task_id,)).fetchone()
            if prior is not None:
                if prior["evidence_sha256"] != evidence_sha256 or prior["status"] != status:
                    raise ValueError("M3 task was already observed with different evidence or update status")
                return {"status": "already_applied", "memory_items_added": 0}
            # Compare under the write lock, including the observed task order.
            current = self.snapshot()
            if current["sha256"] != snapshot["sha256"]:
                raise ValueError("Stale M3 memory snapshot")
            if entry is not None:
                entry = validated_entry(entry, current["embedding_identity"], task_id)
                db.execute("INSERT INTO memories VALUES (?, ?, ?, ?, ?, ?, ?)",
                           (task_id, entry["query"], canonical(entry["embedding"]), canonical(entry["memory_items"]),
                            entry["status"], canonical(entry["source_task_ids"]), evidence_sha256))
            db.execute("INSERT INTO observations (task_id,evidence_sha256,status) VALUES (?, ?, ?)",
                       (task_id, evidence_sha256, status))
        return {"status": "applied", "memory_items_added": len(entry["memory_items"]) if entry else 0}

    def backup(self, destination):
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            raise ValueError("M3 snapshot destination already exists")
        with sqlite3.connect(f"file:{self.path}?mode=ro", uri=True) as source, sqlite3.connect(destination) as target:
            source.backup(target)
