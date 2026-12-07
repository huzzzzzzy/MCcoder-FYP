"""Per-run route memories: grade first, summarize, then atomically publish a revision."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
from contextlib import suppress
from time import perf_counter

from experiment.M4.implementation.mccoder.base_m2.m2_experiment import (
    _load_session_records, _matching_source_code, _replay_program_mutations,
)
from experiment.M4.implementation.mccoder.base_m2.training_trajectories import canonical, file_hash, write_json
from .learn_m2_trajectories import distill_task, production_client
from .retrieval_history import initialize_database, insert_records
from .retrieval_history_vector import _validate_manifest, build_history_vector_database

PROTOCOL = "prequential_online_v1"


def task_evidence(prepared, runtime_response):
    """Read solver-owned evidence only, never evaluation labels or reference files."""
    path, records = _load_session_records(prepared.task_dir)
    sessions = [r for r in records if r.get("type") == "session"]
    if len(sessions) != 1 or not sessions[0].get("id"):
        raise ValueError("Online learning requires one identifiable persisted session")
    submitted = prepared.result.get("wmx3_attempts", [])
    sources = {attempt["code_sha256"]: _matching_source_code(prepared.task_dir, attempt["code_sha256"])
               for attempt in submitted}
    if any(code is None for code in sources.values()):
        # A repaired Program.cpp replaces earlier submissions on disk. Recover
        # their exact bytes from successful native mutations, whose result SHA
        # is checked by the existing replay verifier; never substitute final code.
        def retain(digest, code):
            if digest in sources and sources[digest] is None:
                sources[digest] = code
        _replay_program_mutations(records, prepared.template, on_mutation=retain)
    attempts = []
    for attempt in submitted:
        code = sources[attempt["code_sha256"]]
        if not isinstance(code, str) or hashlib.sha256(code.encode()).hexdigest() != attempt["code_sha256"]:
            raise ValueError("Submitted source cannot be recovered from verified task evidence")
        attempts.append({**{k: attempt.get(k) for k in
            ("attempt_id", "candidate_index", "code_sha256", "ok", "error_kind")},
            "code": code, "wmx3_run": {k: attempt.get(k) for k in ("status", "build", "run")},
            "codereturn": canonical({k: attempt.get(k) for k in ("status", "build", "run")})})
    before = prepared.result.get("online_memory", {}).get("before")
    return {"task_id": prepared.task_id, "instruction": prepared.instruction,
            "sessions": [{"source_run": sessions[0]["id"], "records": records}],
            "source_files": [{"path": str(path.relative_to(prepared.task_dir)), "sha256": file_hash(path)}],
            "conditions": {"template_sha256": hashlib.sha256(prepared.template.encode()).hexdigest(),
                           **({"source_memory_before": before} if prepared.result.get("source_collection") else {})},
            "attempts": attempts, "final_code": prepared.generated_code or "",
            "terminal_status": "execution_success" if attempts and attempts[-1]["ok"] else "execution_failure",
            "terminal_response": runtime_response,
            "truth_boundary": "Own completed solver trace and execution only; no reference answer, strict score, semantic reviewer or future task."}


class OnlineRouteMemory:
    """Each method owns its revisions; training sources are always copied."""
    def __init__(self, root, initial, *, method, graph=None, require_initial=False, allow_empty_initial=False):
        self.root, initial = Path(root).absolute(), Path(initial).absolute()
        self.method = method
        self.collecting = method == "m4-source-collection"
        self.pointer = self.root/"current.json"
        self.pending = None
        identity = {"memory": str(initial), "vector_sha256": None, "history_sha256": None, "graph_sha256": None}
        ready = (initial/"vector_database/build_manifest.json").is_file()
        if ready:
            vector, _ = _validate_manifest(initial/"vector_database")
            if file_hash(initial/"history.sqlite3") != vector["source_database_sha256"]:
                raise ValueError("Initial route history differs from its vector index")
            identity.update(vector_sha256=vector["database_content_sha256"], history_sha256=vector["source_database_sha256"])
            report = json.loads((initial/"manifest.json").read_text())
            if report.get("runtime_ready") is not True or report.get("status") != "ready":
                raise ValueError("Initial online memory must be a completed training library")
            if vector["record_count"] == 0 and not (self.collecting or allow_empty_initial):
                raise ValueError("This run requires a nonempty initial index")
            if self.collecting and report.get("collection_protocol") != "sequential_source_collection_v1":
                raise ValueError("Source collection requires its own clean initial memory")
        elif require_initial or graph:
            raise ValueError("Initial training memory is not ready; build the initial distilled experience library first")
        else:
            report = {"method": "M4", "source_bundle_sha256": None, "complete_train": False,
                      "task_order": [], "status": "empty", "runtime_ready": False}
        if graph:
            from experiment.M4.implementation.mccoder.src.graph_memory import validate_snapshot
            identity["graph_sha256"] = validate_snapshot(graph)["snapshot_sha256"]
        if self.pointer.exists():
            self.state = json.loads(self.pointer.read_text())
            if self.state["method"] != method or self.state["initial_identity"] != identity:
                raise ValueError("Online output belongs to a different method or initial library; use a fresh output")
            self._validate_current()
            return
        self.root.mkdir(parents=True, exist_ok=True)
        first = self.root/"revisions/r000000"
        if first.exists():
            raise ValueError("Unpublished initial revision exists; use a fresh online output")
        first.mkdir(parents=True)
        if ready:
            shutil.copy2(initial/"history.sqlite3", first/"history.sqlite3")
            shutil.copytree(initial/"vector_database", first/"vector_database")
        else:
            initialize_database(first/"history.sqlite3")
        write_json(first/"manifest.json", report)
        if graph:
            shutil.copytree(graph, first/"graph")
        self.state = {"protocol": PROTOCOL, "method": method, "initial_identity": identity,
                      "revision": 0, "folder": str(first), "task_order": [], "updates": []}
        self._set_identity(self.state)
        self._write_pointer(self.state)

    @property
    def current(self):
        return Path(self.state["folder"])

    def _set_identity(self, state):
        folder = Path(state["folder"])
        state["history_sha256"] = file_hash(folder/"history.sqlite3")
        vector = folder/"vector_database/build_manifest.json"
        state["vector_manifest_sha256"] = file_hash(vector) if vector.exists() else None
        graph = folder/"graph/manifest.json"
        state["graph_snapshot_sha256"] = json.loads(graph.read_text())["snapshot_sha256"] if graph.exists() else None

    def _validate_current(self):
        actual = dict(self.state)
        self._set_identity(actual)
        if any(actual[k] != self.state[k] for k in ("history_sha256", "vector_manifest_sha256", "graph_snapshot_sha256")):
            raise ValueError("Online memory revision changed outside the recorded update stream")
        if json.loads(self.pointer.read_text()) != self.state:
            raise ValueError("Online memory changed concurrently; tasks must run serially")

    def _write_pointer(self, state):
        staged = self.pointer.with_suffix(".tmp")
        write_json(staged, state)
        os.replace(staged, self.pointer)

    def begin(self, task_id):
        self._validate_current()
        if self.pending is not None:
            raise ValueError("Finish the current online task before preparing the next task")
        if task_id in self.state["task_order"]:
            raise ValueError("Online task was already observed; start a fresh run to repeat it")
        self.pending = task_id
        return {"protocol": PROTOCOL, "revision": self.state["revision"],
                "history_sha256": self.state["history_sha256"],
                "vector_manifest_sha256": self.state["vector_manifest_sha256"],
                "graph_snapshot_sha256": self.state["graph_snapshot_sha256"],
                "previous_task_ids": list(self.state["task_order"])}

    def finish(self, task_id, update, *, folder=None):
        self._validate_current()
        if self.pending != task_id:
            raise ValueError("Online update does not match the pending task")
        state = {**self.state, "task_order": [*self.state["task_order"], task_id],
                 "updates": [*self.state["updates"], {"task_id": task_id, "status": update["status"]}]}
        if folder is not None:
            state.update(folder=str(folder), revision=self.state["revision"]+1)
        self._set_identity(state)
        self._write_pointer(state)
        self.state, self.pending = state, None

    def learn(self, prepared, runtime_response, *, spec, client_factory=production_client,
              embedding_factory, graph_builder=None):
        folder = prepared.task_dir/"online_memory"
        folder.mkdir(exist_ok=True)
        row = {"task_id": prepared.task_id, "status": "pending", "routes": 0,
               "implementation": "not_attached", "calls": [], "protocol": PROTOCOL,
               "before_revision": self.state["revision"], "grade_locked_before_learning": True}
        stage = backend = None
        published = None
        try:
            task = task_evidence(prepared, runtime_response)
            write_json(folder/"evidence.json", task)
            try:
                records = distill_task(task, folder, spec=spec, row=row, client_factory=client_factory)
            except Exception as exc:
                if not self.collecting:
                    raise
                row.update(distillation_error_type=type(exc).__name__, status="distillation_failed")
                records = None
            if records is None and self.collecting:
                # Retain the observed episode even when no experience passes
                # review. Unaccepted summaries never become searchable memory.
                row["distillation_status"] = row["status"]
                row["trajectory_only_reason"] = "no_accepted_experience"
                records = {"schema_version": 1, "paths": [], "events": []}
            if (records is None and row.get("status") == "skipped_no_retrieval_calls"
                    and getattr(graph_builder, "record_empty_graph", False)):
                # A sanctioned zero-retrieval task still supplies a trajectory.
                # Do not invent a documentation route or spend a model/embedding call.
                records = {"schema_version": 1, "paths": [], "events": []}
            graph_only = records is not None and not records["paths"] and getattr(graph_builder, "record_empty_graph", False)
            if records is not None and (records["paths"] or graph_only):
                self._validate_current()
                stage = Path(tempfile.mkdtemp(prefix=".update-", dir=self.root))
                shutil.copy2(self.current/"history.sqlite3", stage/"history.sqlite3")
                previous = self.current/"vector_database"
                if graph_only:
                    shutil.copytree(previous, stage/"vector_database")
                    vector = json.loads((stage/"vector_database/build_manifest.json").read_text())
                    row["graph_trajectory_only"] = True
                    row["embedding"] = {"embedding_usage": {"total_tokens": 0}, "embedding_new_record_count": 0,
                                        "embedding_reused_record_count": vector["record_count"]}
                else:
                    insert_records(stage/"history.sqlite3", events=records["events"], paths=records["paths"])
                    backend = embedding_factory()
                    vector = build_history_vector_database(stage/"history.sqlite3", stage/"vector_database",
                        embedding_backend=backend, reuse_from=previous if previous.is_dir() else None)
                    row["embedding"] = {k: vector[k] for k in
                        ("embedding_usage", "embedding_new_record_count", "embedding_reused_record_count")}
                report = json.loads((self.current/"manifest.json").read_text())
                report.update(status="ready", runtime_ready=True, online_method=self.method,
                              online_task_ids=[*self.state["task_order"], prepared.task_id])
                if self.collecting:
                    report["task_order"] = list(report["online_task_ids"])
                    report["complete_train"] = set(report["task_order"]) == set(report["collection_train_task_ids"])
                write_json(stage/"manifest.json", report)
                target = self.root/"revisions"/f"r{self.state['revision']+1:06d}"
                vector["source_database"] = str(target/"history.sqlite3")
                write_json(stage/"vector_database/build_manifest.json", vector)
                if graph_builder:
                    started = perf_counter()
                    graph = graph_builder(self.current/"graph", stage, task, records, stage/"graph")
                    row["graph"] = {"method": graph["method"], "snapshot_sha256": graph["snapshot_sha256"],
                                    "management": graph.get("management"),
                                    "elapsed_ms": round((perf_counter()-started)*1000, 3)}
                # A crash may have left a revision not referenced by the pointer.
                # Keep it as evidence rather than overwrite it on retry.
                if target.exists():
                    raise ValueError("Unpublished revision exists; inspect it before resuming")
                stage.rename(target)
                published, stage = target, None
                row["status"] = "updated"
            elif records is not None:
                row["status"] = "no_reusable_routes"
        except Exception as exc:
            row.update(status="learning_failed", error_type=type(exc).__name__)
        finally:
            if backend is not None:
                with suppress(Exception):
                    backend.close()
            if stage is not None:
                shutil.rmtree(stage)
            row["learning_calls"] = len(row["calls"])
            row["learning_reflection_calls"] = sum(c.get('kind')=='validation_reflection' for c in row['calls'])
            row["learning_content_review_calls"] = sum(c.get('kind')=='content_review' for c in row['calls'])
            row["learning_reported_tokens"] = sum(c.get("total_tokens") or 0 for c in row["calls"])
            row["learning_usage_missing_calls"] = sum(c.get("total_tokens") is None for c in row["calls"])
            self.finish(prepared.task_id, row, folder=published)
            row["after_revision"] = self.state["revision"]
            row["after_graph_snapshot_sha256"] = self.state["graph_snapshot_sha256"]
            write_json(folder/"update.json", row)
        return row
