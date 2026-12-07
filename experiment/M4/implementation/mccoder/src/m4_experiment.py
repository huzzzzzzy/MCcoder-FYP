"""M4-owned experience-first retrieval, execution, acceptance and online learning."""
import json
import os
from pathlib import Path
from threading import Lock

from experiment.M4.implementation.mccoder.base_m2.experience import ExperienceExperiment, disabled_history
from .distilled_graph import append_online_experience, publish_document_memory, validate_shared_index
from .graph_memory import MANAGED_METHOD, GraphError, GraphReader, digest, write_json
from .graph_tools import GRAPH_TOOLS, GraphToolBridge
from .semantic_review.integration import review_execution
from .semantic_review.verifier import load_settings
from .experience_first import ExperienceFirstGraphService
from .m4_wmx3_bridge import M4Wmx3SubmitBridge

PROJECT = Path(__file__).resolve().parents[5]
METHOD_VERSION = "m4-experience-first-v4-20261110"


class M4Experiment(ExperienceExperiment):
    def __init__(self, spec, *, history_embedding_factory=None, history_reader_factory=None,
                 learning_client_factory=None, collection_memory=None, review_spec=None,
                 learning_spec=None, **kwargs):
        if kwargs.get("vector_searcher_factory") is None:
            from .document_search import GraphDocumentSearcher
            kwargs["vector_searcher_factory"] = lambda: GraphDocumentSearcher(doc_root=spec.doc_root)
        super().__init__(spec, **kwargs)
        self.history_embedding_factory = history_embedding_factory
        self.history_reader_factory = history_reader_factory
        self.learning_client_factory = learning_client_factory
        self.review_spec = review_spec or spec
        self.learning_spec = learning_spec or spec
        self.collection_memory = Path(collection_memory).absolute() if collection_memory is not None else None
        self._empty_memory = None
        self._online_store = None
        self._task_split = None
        self._split_manifest_sha = None
        self._split_manifest_path = None
        self._pinned_snapshot = None
        self._graph_bridges = {}
        self._graph_bridge_lock = Lock()

    def retrieval_policy(self):
        return "experience_first"

    def configure_task_split(self, selection):
        if selection not in {None, "train", "test", "all"}:
            raise ValueError("Invalid experience task split")
        self._task_split = selection
        self._split_manifest_sha = None
        self._split_manifest_path = None
        self._pinned_snapshot = None

    def configure_task_split_identity(self, info):
        self._split_manifest_sha = info["sha256"] if info else None
        self._split_manifest_path = info.get("path") if info else None

    def memory_mode(self):
        if self.collection_memory is not None:
            if self._task_split != "train":
                raise GraphError("Sequential source collection requires the train partition")
            return "online"
        config = json.loads(self.spec.config_path.read_text())
        mode = os.getenv("M4_MEMORY_MODE", config.get("memory_mode", "online"))
        if mode not in {"online", "frozen"}:
            raise ValueError("Memory mode must be online or frozen")
        if self._task_split == "all" and mode == "online":
            raise ValueError("Online learning requires separate train/test runs")
        return mode

    def graph_settings(self):
        cfg = json.loads(self.spec.config_path.read_text())["graph"]
        def resolve(value):
            path = Path(value).expanduser()
            return str(path if path.is_absolute() else PROJECT / path)
        local_memory = self.collection_memory or self._empty_memory
        if self._online_store is not None:
            local_memory = self._online_store.current
        if local_memory is not None:
            path, shared, vector = str(local_memory / "graph"), str(local_memory), str(local_memory / "vector_database")
        else:
            path = os.getenv("M4_GRAPH_PATH", cfg.get("path"))
            shared = os.getenv("M4_INITIAL_MEMORY", os.getenv("M4_SHARED_M4_MEMORY", cfg.get("shared_m4_memory")))
            vector = os.getenv("M4_HISTORY_VECTOR_DB")
            if path and shared:
                path, shared = resolve(path), resolve(shared)
                vector = resolve(vector) if vector else str(Path(shared) / "vector_database")
            elif path or shared or vector:
                raise GraphError("Provide both an M4 graph and its matching initial memory")
        return {**cfg, "path": path, "shared_m4_memory": shared, "vector_path": vector,
                "allow_partial_training": os.getenv("M4_ALLOW_PARTIAL_TRAINING") == "1", "task_split": self._task_split}

    def _task_dir(self, task_id):
        if self.collection_memory is not None:
            # Collection output is explicit and never redirected to an older
            # experiment by MCCODER_LOG_ROOT left in the caller's environment.
            return self.spec.default_output_dir / self.spec.llm_name / f"task{int(task_id)}"
        return super()._task_dir(task_id)

    def query_conditions(self, task_id):
        from .experience_management import conditions
        required = conditions(self.graph_settings().get("query_conditions", {}))
        task_file = os.getenv("M4_TASK_CONDITIONS_PATH")
        if task_file:
            payload = json.loads(Path(task_file).expanduser().read_text())
            if payload.get("schema_version") != 1 or not isinstance(payload.get("tasks"), dict):
                raise GraphError("Invalid explicit M4 per-task condition file")
            required.update(conditions(payload["tasks"].get(str(task_id), {})))
        return required

    def _ensure_empty_memory(self, task_id):
        if self.graph_settings()["path"]:
            return
        seed = self._task_dir(task_id).parent / "_initial_memory"
        initial_state = {"initial_state": "documents_only_no_experience",
                         "split_sha256": self._split_manifest_sha}
        report = {"method": "M4", **initial_state, "source_bundle_sha256": digest(initial_state),
                  "source_bundle_kind": "documents_only", "complete_train": False,
                  "task_order": [], "online_task_ids": [], "status": "ready", "runtime_ready": True,
                  "learning_model": {"provider": self.spec.model_provider, "model": self.spec.model_name}}
        if not seed.exists():
            publish_document_memory(self.spec.doc_root, seed, report, self._split_manifest_path)
        elif json.loads((seed / "manifest.json").read_text()) != report:
            raise GraphError("Initial document graph belongs to a different run configuration")
        self._empty_memory = seed

    def _ensure_online_memory(self, task_id):
        if self._online_store is None:
            from experiment.M4.implementation.mccoder.src.online_memory import OnlineRouteMemory
            cfg = self.graph_settings()
            if Path(cfg["vector_path"]) != Path(cfg["shared_m4_memory"]) / "vector_database":
                raise GraphError("M4 initial graph and experience vectors must belong to the same shared memory")
            self._online_store = OnlineRouteMemory(self._task_dir(task_id).parent / "_online_memory",
                cfg["shared_m4_memory"], method="m4-source-collection" if self.collection_memory is not None else "m4",
                graph=cfg["path"], require_initial=True, allow_empty_initial=self._empty_memory is not None)
            self._pinned_snapshot = self._online_store.state["graph_snapshot_sha256"]
        return self._online_store

    def _online_graph_builder(self):
        with self.reader() as reader:
            managed = reader.manifest["method"] == MANAGED_METHOD
        if not managed:
            return append_online_experience
        def builder(*args):
            return append_online_experience(*args)
        builder.record_empty_graph = True
        return builder

    def _online_memory_updated(self):
        self._pinned_snapshot = self._online_store.state["graph_snapshot_sha256"]

    def reader(self):
        cfg = self.graph_settings()
        if not cfg["path"] or not (Path(cfg["path"])/"manifest.json").is_file():
            raise GraphError("M4 learned graph is not ready. Distill training experience once with M4, "
                             "then use the M4 graph builder. The v1 raw-record graph does not complete this stage.")
        reader = GraphReader(cfg["path"], expected_sha256=self._pinned_snapshot)
        try:
            validate_shared_index(reader, cfg["vector_path"])
            reader.validate_documents(self.spec.doc_root)
            if self._split_manifest_sha and reader.manifest["split_sha256"] != self._split_manifest_sha:
                raise GraphError("Evaluation split differs from the graph training split")
            allows_empty = self.collection_memory is not None or self._empty_memory is not None
            if reader.manifest["shared_distillation"]["record_count"] == 0 and not allows_empty:
                raise GraphError("The selected initial graph requires learned experience")
            if not reader.manifest["complete_train"] and not cfg["allow_partial_training"] and not allows_empty:
                raise GraphError("M4 requires complete training for the registered full protocol; "
                                 "M4_ALLOW_PARTIAL_TRAINING=1 explicitly enables a small development comparison")
            self._pinned_snapshot = reader.manifest["snapshot_sha256"]
            return reader
        except Exception:
            reader.close()
            raise

    def _history_top_k(self):
        return 0

    def _history_injection(self, instruction, top_k, task_id):
        _, metadata = disabled_history()
        metadata.update(mode="experience_first_graph_tools", status="available_not_queried",
            selection={"hits": [], "references": [], "queried": False, "query_conditions": self.query_conditions(task_id)})
        return "", metadata

    def prepare_task(self, *args, **kwargs):
        if kwargs.get("continue_task") or kwargs.get("resume_partial"):
            raise GraphError("M4 requires a fresh task; budgets are not restarted")
        online = self.memory_mode() == "online"
        number = args[0] if args else kwargs["task_id"]
        self._ensure_empty_memory(number)
        if online:
            self._ensure_online_memory(number)
        with self.reader() as reader:
            manifest = reader.manifest
            if self.collection_memory is not None:
                if number not in manifest["train_task_ids"]:
                    raise GraphError("A source collector cannot execute held-out tasks")
        before = self._online_store.begin(number) if online else None
        try:
            prepared = super().prepare_task(*args, **kwargs)
        except Exception:
            if online:
                self._online_store.pending = None
            raise
        prepared.result["online_memory"] = {"mode": self.memory_mode(), "before": before,
                                            "status": "pending" if online else "frozen_no_update"}
        prepared.result["evaluation_protocol"] = "prequential_online_v1" if online else "frozen_train_memory"
        if not online and self._empty_memory is not None:
            prepared.result["evaluation_protocol"] = "frozen_empty_memory"
        if online:
            write_json(prepared.task_dir / "memory_before.json", before)
        if self.collection_memory is not None:
            prepared.result["source_collection"] = {"protocol": "sequential_source_collection_v1",
                "sequence_index": len(before["previous_task_ids"]), "memory_before": before,
                "human_guidance": False, "fresh_task_session": True}
            prepared.result["evaluation_protocol"] = "sequential_source_collection_v1"
        folder = prepared.task_dir / "graph"
        folder.mkdir(parents=True, exist_ok=True)
        write_json(folder / "selection.json", prepared.result["retrieval_history_prompt"]["selection"])
        write_json(folder / "settings.json", {**self.graph_settings(), "effective_query_conditions": self.query_conditions(prepared.task_id)})
        prepared.result.update(experiment_method_version=METHOD_VERSION, retrieval_policy="experience_first",
            retrieval_method="experience_first_graph_tools", memory_method_version=manifest["method"],
            knowledge_access="graph_tools_only", agent_flow=[*GRAPH_TOOLS, "read", "write", "edit", "wmx3_submit"],
            retrieval_tools={name: "M4 native " + name for name in GRAPH_TOOLS},
            graph_tools={"mode": "experience_first_graph_tools", "calls": 0, "embedding_api_calls": 0,
                         "vector_query_count": 0, "by_tool": {name: 0 for name in GRAPH_TOOLS}},
            graph_memory={"snapshot_sha256": manifest["snapshot_sha256"], "corpus_sha256": manifest["corpus_sha256"],
                "complete_train": manifest["complete_train"],
                "development_only": self._empty_memory is None and not manifest["complete_train"],
                "frozen": self.memory_mode() == "frozen", "representation": "distilled_experience", "retrieval_policy": "experience_first",
                "shared_vector_content_sha256": manifest["shared_distillation"]["vector_content_sha256"]})
        prepared.task_prompt = (f"Task:\n{prepared.instruction.strip()}\n\n"
            "First search existing experiences with graph_search(kind=experience). Read a returned experience's "
            "summary, steps or relevant code with graph_read. Briefly identify reusable parts, task differences "
            "and any remaining information gaps. Retrieve API/type/document/sample content as needed. "
            "A verified empty experience search completes the initial experience stage. "
            "An unsuitable experience may be discarded; do not force its motion pattern or parameters onto this task.\n\n"
            "read accesses only Program.cpp and ProgramTemplate.cpp; write/edit only Program.cpp. "
            "Use the latest runtime-budget. Submit, independently assess and repair within the same step and submission allowance.")
        if self.collection_memory is not None:
            prepared.task_prompt += (
                "\n\nThis is an ordered source-collection stream. The pinned graph contains only previously completed "
                "source tasks and accepted experiences. Reuse applicable prior experiences; graph_search(kind=trajectory, "
                "mode=keyword), graph_expand and graph_read can inspect relevant prior attempts, code and feedback. "
                "The first task has no historical experience and must work from the available documents. "
                "Do not assume that previous success proves applicability, and do not request human correction. "
                "Your completed trace will be archived and reviewed before the next task starts.")
        prepared.system_prompt += "\n\n" + (Path(__file__).parents[1] / "runtime/graph_policy.txt").read_text()
        prepared.event_store.append("graph-tools/available", {"tools": list(GRAPH_TOOLS),
            "mandatory_initial_experience_search": True, "mandatory_initial_experience_read_if_found": True,
            "mandatory_api_document_read_after_experience": False,
            "snapshot_sha256": manifest["snapshot_sha256"], "query_conditions": self.query_conditions(prepared.task_id)})
        return prepared

    def _new_wmx3_bridge(self, prepared, send_code):
        if not load_settings(self.spec.semantic_review_config_path)["automatic_semantic_repair"]:
            raise ValueError("M4 requires its enabled automatic acceptance/repair policy")
        prepared.result["semantic_repair"] = {"enabled": True,
            "max_submissions": prepared.settings.max_correction_attempts + 1,
            "max_coding_steps": prepared.settings.max_tool_rounds_per_candidate,
            "budget_policy": "shared_with_build_and_run_repairs; one coding Turn"}
        def ready():
            with self._graph_bridge_lock:
                bridge = self._graph_bridges.get(id(prepared))
            return bridge is not None and bridge.service.experience_ready
        def review(sha):
            verdict, output, _ = review_execution(self, prepared, expected_sha256=sha)
            return verdict, output
        return M4Wmx3SubmitBridge(task_id=prepared.task_id, agent_name=prepared.spec.agent_name,
            model_name=prepared.spec.model_name, task_dir=prepared.task_dir,
            max_correction_attempts=prepared.settings.max_correction_attempts, event_store=prepared.event_store,
            send_code=send_code, prior_attempts=prepared.prior_wmx3_attempts,
            experience_ready=ready, review_submission=review)

    def _harness_environment(self, prepared, wmx3_bridge, vector_bridge):
        env = super()._harness_environment(prepared, wmx3_bridge, vector_bridge)
        env["M4_MAX_WMX3_SUBMISSIONS"] = str(prepared.settings.max_correction_attempts + 1)
        env.update(M4_GRAPH_TOOL_URL="", M4_GRAPH_TOOL_TOKEN="", M4_GRAPH_SNAPSHOT_SHA256="")
        with self._graph_bridge_lock:
            bridge = self._graph_bridges.get(id(prepared))
        if bridge is not None:
            if bridge.url is None:
                raise RuntimeError("Graph tools bridge must be started before Harness")
            env.update(M4_GRAPH_TOOL_URL=bridge.url, M4_GRAPH_TOOL_TOKEN=bridge.token,
                       M4_GRAPH_SNAPSHOT_SHA256=bridge.service.snapshot_sha)
            bridge.service.document_search = vector_bridge.search
        return env

    def _save_and_return(self, prepared, codereturn):
        with self._graph_bridge_lock:
            bridge = self._graph_bridges.get(id(prepared))
        if bridge is not None:
            # Freeze tool accounting before saving the outcome and performing
            # post-task learning. Retrieval must never see the next revision.
            bridge.close()
            prepared.result["graph_tools"] = bridge.service.snapshot()
            write_json(prepared.task_dir / "graph/tool_summary.json", prepared.result["graph_tools"])
        result, response = super()._save_and_return(prepared, codereturn)
        if prepared.result["online_memory"]["mode"] == "online":
            from .learn_m2_trajectories import production_client
            from experiment.shared.userlib.embedding_api import build_embedding_client
            from experiment.shared.userlib import eval_wmx3_pipeline
            update = self._online_store.learn(prepared, codereturn, spec=self.learning_spec,
                client_factory=self.learning_client_factory or production_client,
                embedding_factory=self.history_embedding_factory or build_embedding_client,
                graph_builder=self._online_graph_builder())
            result["online_memory"].update(status=update["status"], update=update)
            self._online_memory_updated()
            prepared.event_store.append("online-memory/update", update)
            eval_wmx3_pipeline.save_task_outputs(result, prepared.task_dir, response, program_already_persisted=True)
        return result, response

    def _project_bridge_snapshot(self, prepared, snapshot):
        super()._project_bridge_snapshot(prepared, snapshot)
        raw_attempts = snapshot.get("attempts", [])
        for raw, projected in zip(raw_attempts, prepared.result["wmx3_attempts"]):
            for key in ("semantic_review", "acceptance", "submission_error_kind"):
                if key in raw:
                    projected[key] = raw[key]
        for correction in prepared.result["correction"]["history"]:
            previous = raw_attempts[correction["candidate_index"] - 1]
            correction["failure_kind"] = previous.get("submission_error_kind") or previous.get("error_kind")

    def _attach_semantic_review(self, prepared, codereturn):
        from .semantic_review.integration import attach_review
        return attach_review(self, prepared, prepared.result, codereturn)

    def execute_prepared_eval_task(self, prepared, *, send_code=None):
        cfg = self.graph_settings()
        task_settings = json.loads((prepared.task_dir / "graph/settings.json").read_text())
        if task_settings != {**cfg, "effective_query_conditions": self.query_conditions(prepared.task_id)}:
            raise GraphError("M4 graph configuration changed after preparation")
        service = ExperienceFirstGraphService(graph=cfg["path"], vector_path=cfg["vector_path"],
            doc_root=self.spec.doc_root, task_id=prepared.task_id, instruction=prepared.instruction,
            query_conditions=task_settings["effective_query_conditions"], settings=cfg,
            embedding_factory=self.history_embedding_factory, vector_reader_factory=self.history_reader_factory,
            log_dir=prepared.task_dir / "graph/calls", event_store=prepared.event_store)
        if service.snapshot_sha != prepared.result["graph_memory"]["snapshot_sha256"]:
            raise GraphError("M4 graph snapshot changed after preparation")
        bridge = GraphToolBridge(service)
        with self._graph_bridge_lock:
            self._graph_bridges[id(prepared)] = bridge
        try:
            bridge.start()
            prepared.event_store.append("graph-tools/bridge-start", {"authenticated": True, "snapshot_sha256": service.snapshot_sha})
            return super().execute_prepared_eval_task(prepared, send_code=send_code)
        finally:
            bridge.close()
            with self._graph_bridge_lock:
                self._graph_bridges.pop(id(prepared), None)
