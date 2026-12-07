"""ReasoningBank single-trajectory online learning over the M2 solver."""
from __future__ import annotations

import json
import os
from pathlib import Path
from time import perf_counter

from experiment.M3.M3_base.implementation.mccoder.src.m2_experiment import _runtime_fingerprint
from experiment.shared.userlib import eval_wmx3_pipeline, llm_connection
from .learning import (RETRIEVAL_INSTRUCTION, ReasoningLearning, production_client,
                       production_embeddings, saved_evidence)
from .memory import ReasoningMemory, digest, run_lock, write_json
from .prompting import MEMORY_INSTRUCTION, ReasoningPromptExperiment, infrastructure_error


METHOD_VERSION = "m3-reasoningbank-wmx3-v4-step-budget-20261116"


def empty_metrics():
    return {"status": "pending", "learning_calls": [], "embedding_calls": []}


class M3Experiment(ReasoningPromptExperiment):
    def __init__(self, spec, *, learning_client_factory=production_client,
                 embedding_factory=production_embeddings, **kwargs):
        super().__init__(spec, **kwargs)
        self.learning_client_factory = learning_client_factory
        self.embedding_factory = embedding_factory
        self._task_split = None
        self._active = None
        self._run_lock = None

    def configure_task_split(self, selection):
        if selection not in {None, "train", "test", "all"}:
            raise ValueError("Invalid M3 task split")
        self._task_split = selection

    def memory_settings(self):
        cfg = json.loads(self.spec.config_path.read_text())["reasoningbank"]
        mode = os.getenv("M3_MEMORY_MODE", cfg["mode"])
        if mode not in {"online", "frozen"}:
            raise ValueError("M3_MEMORY_MODE must be online or frozen")
        if self._task_split == "all" and mode == "online":
            raise ValueError("M3 online learning requires separate train/test runs")
        for key in ("learning_max_tokens", "max_learning_input_bytes", "embedding_dimensions"):
            if type(cfg.get(key)) is not int or cfg[key] < 1:
                raise ValueError(f"Invalid M3 setting {key}")
        if type(cfg.get("retrieval_top_k")) is not int or cfg["retrieval_top_k"] != 1:
            raise ValueError("This M3 protocol follows the official top-1 source-task retrieval")
        if not isinstance(cfg.get("embedding_model"), str) or not cfg["embedding_model"].strip():
            raise ValueError("Invalid M3 embedding model")
        scaling = {"mode": "none", "scaling_factor": 1, "parallel_selection": "bon",
                   "selection_seed": 42, "max_submissions_per_stage": None, **cfg.get("matts", {})}
        scaling["mode"] = os.getenv("M3_MATTS_MODE", scaling["mode"])
        scaling["parallel_selection"] = os.getenv("M3_MATTS_SELECTION", scaling["parallel_selection"])
        for key, variable in (("scaling_factor", "M3_MATTS_K"), ("selection_seed", "M3_MATTS_SEED"),
                              ("max_submissions_per_stage", "M3_MATTS_SUBMISSIONS")):
            if variable in os.environ:
                scaling[key] = int(os.environ[variable])
            if key == "max_submissions_per_stage" and scaling[key] is None:
                continue
            if type(scaling[key]) is not int or scaling[key] < (0 if key == "selection_seed" else 1):
                raise ValueError(f"Invalid MaTTS setting {key}")
        if scaling["mode"] not in {"none", "parallel", "sequential"}:
            raise ValueError("M3_MATTS_MODE must be none, parallel or sequential")
        if scaling["mode"] == "none" and scaling["scaling_factor"] != 1:
            raise ValueError("MaTTS scaling factor above one requires parallel or sequential mode")
        if scaling["parallel_selection"] not in {"bon", "random"}:
            raise ValueError("M3_MATTS_SELECTION must be bon or random")
        return {**cfg, "mode": mode, "task_split": self._task_split, "matts": scaling}

    @staticmethod
    def embedding_identity(settings):
        return {"provider": "shared-openai-compatible", "model": settings["embedding_model"],
                "dimensions": settings["embedding_dimensions"]}

    def learner(self, folder, metrics, settings):
        return ReasoningLearning(self.spec, settings, folder, metrics,
                                 client_factory=self.learning_client_factory,
                                 embedding_factory=self.embedding_factory)

    def _history_top_k(self):
        return self.memory_settings()["retrieval_top_k"]

    def _history_injection(self, instruction, top_k, task_id):
        active = self._active
        snapshot = active["snapshot"]
        visible = [entry for entry in snapshot["entries"] if task_id not in entry["source_task_ids"]
                   and " ".join(entry["query"].split()) != " ".join(instruction.split())]
        selected = []
        if visible:
            learner = self.learner(active["folder"], active["metrics"], active["settings"])
            query = learner.embed(f"Instruct: {RETRIEVAL_INSTRUCTION}\nQuery: {instruction}", "retrieval_query")
            selected = active["store"].retrieve(snapshot, query, task_id=task_id,
                                                instruction=instruction, top_k=top_k)
        lineage = sorted({source for entry in selected for source in entry["source_task_ids"]})
        items = [item for entry in selected for item in entry["memory_items"]]
        block = ""
        if items:
            block = MEMORY_INSTRUCTION + "\n\n"
            block += "\n\n".join(f"# Memory Item {index}\n## Title {item['title']}\n"
                                  f"## Description {item['description']}\n## Content {item['content']}"
                                  for index, item in enumerate(items, 1))
        metadata = {"mode": "reasoningbank", "memory_mode": active["settings"]["mode"],
                    "status": "ok" if selected else "empty", "top_k": top_k,
                    "matched_count": len(selected), "hit_count": len(selected),
                    "memory_items": items, "source_task_ids": lineage,
                    "selected_task_ids": [entry["task_id"] for entry in selected],
                    "scores": [entry["score"] for entry in selected], "snapshot_sha256": snapshot["sha256"],
                    "injected": bool(block), "injection_role": "system" if block else None,
                    "injection_sha256": digest(block),
                    "injection_bytes": len(block.encode()),
                    "embedding_api_calls": len(active["metrics"]["embedding_calls"]),
                    "vector_query_count": int(bool(visible)), "store_path": str(active["store"].path)}
        write_json(active["folder"] / "retrieval.json", metadata)
        active["memory_block"] = block
        return block, metadata

    def prepare_task(self, task_id, message, difficulty=None, *, llm_provider=None,
                     resume_partial=False, continue_task=False):
        if resume_partial or continue_task:
            raise ValueError("M3 requires fresh tasks; continuation is unsupported")
        if self._active is not None:
            raise ValueError("M3 tasks must finish serially before preparing another task")
        settings = self.memory_settings()
        scaling = settings["matts"]
        common_submissions = self._load_settings().max_submissions
        if (scaling["mode"] != "none" and common_submissions is not None
                and (scaling["max_submissions_per_stage"] is None
                     or scaling["max_submissions_per_stage"] > common_submissions)):
            raise ValueError("MaTTS per-stage submissions exceed the common M2 budget")
        root = self._task_dir(task_id).parent / "_reasoningbank"
        lock = run_lock(root)
        lock.__enter__()
        self._run_lock = lock
        try:
            store = ReasoningMemory(root / "memory.sqlite3")
            generation = self._load_settings()
            connection = llm_connection.resolve_connection(
                llm_provider or self.spec.model_provider, self.spec.model_name,
                context_window_tokens=generation.context_window_tokens,
                max_output_tokens=generation.main_model_max_tokens)
            identity = {"settings": settings, "provider": self.spec.model_provider,
                        "model": self.spec.model_name, "runtime": _runtime_fingerprint(self.spec),
                        "method_version": METHOD_VERSION, "connection": connection.public_record(),
                        "generation_settings_sha256": digest(repr(generation))}
            store.initialize(self.embedding_identity(settings), initial=os.getenv("M3_INITIAL_MEMORY"), run_identity=identity)
            snapshot = store.snapshot()
            if settings["mode"] == "online" and task_id in {row["task_id"] for row in snapshot["observations"]}:
                raise ValueError("M3 task was already observed; use a fresh run for repeated evaluation")
            folder = self._task_dir(task_id) / "reasoningbank"
            self._active = {"task_id": task_id, "store": store, "snapshot": snapshot,
                            "folder": folder, "settings": settings, "metrics": empty_metrics()}
            prepared = super().prepare_task(task_id, message, difficulty, llm_provider=llm_provider)
            prepared.result["reasoningbank"] = self._active["metrics"]
            prepared.result["reasoningbank"].update(mode=settings["mode"], method_version=METHOD_VERSION,
                                                    snapshot_sha256=snapshot["sha256"])
            prepared.result["experiment_method_version"] = METHOD_VERSION
            prepared.result["evaluation_protocol"] = "prequential_online_v1" if settings["mode"] == "online" else "frozen_train_memory"
            prepared.result["retrieval_method"] = "reasoningbank_source_query_cosine_top1"
            stage_submissions = prepared.settings.max_submissions
            if scaling["mode"] != "none":
                stage_submissions = scaling["max_submissions_per_stage"]
            prepared.result["matts"] = {**scaling, "status": "pending", "candidates": [],
                "steps_per_stage": prepared.settings.max_tool_rounds_per_candidate,
                "total_generator_step_limit": prepared.settings.max_tool_rounds_per_candidate * scaling["scaling_factor"],
                "total_device_submission_limit": (None if stage_submissions is None else
                                                  stage_submissions * scaling["scaling_factor"])}
            write_json(folder / "settings.json", settings)
            write_json(folder / "memory_before.json", snapshot)
            store.backup(folder / "memory_before.sqlite3")
            return prepared
        except Exception:
            self.close()
            raise

    def close(self):
        self._active = None
        if self._run_lock is not None:
            lock, self._run_lock = self._run_lock, None
            lock.__exit__(None, None, None)

    def can_continue_task(self, *args, **kwargs):
        return False

    def execute_prepared_eval_task(self, prepared, *, send_code=None):
        try:
            if self._active is None or self._active["task_id"] != prepared.task_id:
                raise ValueError("M3 prepared task has no active serial run")
            scaling = self._active["settings"]["matts"]
            if scaling["mode"] != "none":
                from .matts import execute_scaled
                return execute_scaled(self, prepared, send_code=send_code)
            return super().execute_prepared_eval_task(prepared, send_code=send_code)
        finally:
            self.close()

    def _save_and_return(self, prepared, codereturn):
        failure = infrastructure_error(prepared.result)
        if failure:
            # A broken provider stream is infrastructure evidence, not a task
            # failure from which to spend review/extraction calls or learn.
            active = self._active
            metrics = active["metrics"]
            metrics.update(status="infrastructure_error", learning_seconds=0.0,
                           learning_reported_tokens=0, grade_locked_before_learning=False,
                           skipped_reason=failure, independent_review_completed=False)
            prepared.result["acceptance"] = {
                "source": "infrastructure_gate", "status": "incomplete",
                "completed": False, "passed": None,
                "execution_and_strict_scores_changed": False,
            }
            prepared.result["method_version"] = METHOD_VERSION
            write_json(active["folder"] / "update.json", metrics)
            write_json(active["folder"] / "memory_after.json", active["store"].snapshot())
            active["store"].backup(active["folder"] / "memory_after.sqlite3")
            prepared.event_store.append("reasoningbank/learning-skipped", metrics)
            eval_wmx3_pipeline.save_task_outputs(
                prepared.result, prepared.task_dir, codereturn, program_already_persisted=True)
            return prepared.result, codereturn
        result, response = super()._save_and_return(prepared, codereturn)
        active = self._active
        metrics, settings, store = active["metrics"], active["settings"], active["store"]
        review = result.get("acceptance") or {}
        review_completed = review.get("completed") is True
        metrics.update(grade_locked_before_learning=review_completed,
                       independent_review_completed=review_completed)
        started = perf_counter()
        evidence = None
        try:
            if settings["mode"] == "frozen":
                metrics["status"] = "frozen_no_update"
            else:
                parallel = active.get("parallel_evidences")
                evidence = ({"task_id": prepared.task_id, "trajectories": parallel} if parallel else
                            saved_evidence(prepared, codereturn, settings["max_learning_input_bytes"] // 2))
                write_json(active["folder"] / "evidence.json", evidence)
                learner = self.learner(active["folder"], metrics, settings)
                entry = learner.extract_parallel(parallel) if parallel else learner.extract(evidence)
                metrics["update"] = store.commit(snapshot=active["snapshot"], task_id=prepared.task_id,
                                                  evidence_sha256=digest(evidence), status="updated", entry=entry)
                metrics["status"] = "updated"
        except Exception as exc:
            metrics.update(status="learning_failed", error_type=type(exc).__name__)
            # Keep the old lessons while recording that this task has been observed.
            try:
                metrics["update"] = store.commit(snapshot=active["snapshot"], task_id=prepared.task_id,
                    evidence_sha256=digest(evidence or {"task_id": prepared.task_id, "response": codereturn}),
                    status="learning_failed")
            except Exception as publication_error:
                metrics["publication_error_type"] = type(publication_error).__name__
        metrics["learning_seconds"] = perf_counter() - started
        metrics["learning_reported_tokens"] = sum(call["total_tokens"] or 0 for call in metrics["learning_calls"])
        metrics["learning_usage_missing_calls"] = sum(call["total_tokens"] is None for call in metrics["learning_calls"])
        metrics["embedding_usage_missing_calls"] = sum(call["usage"] is None for call in metrics["embedding_calls"])
        generator = prepared.result.get("session_metrics", {})
        metrics["generator_plus_learning_reported_tokens"] = metrics["learning_reported_tokens"] + sum(
            generator.get(key, 0) or 0 for key in ("main_model_input_tokens", "main_model_output_tokens",
                                                  "compaction_input_tokens", "compaction_output_tokens"))
        scaling = prepared.result["matts"]
        if scaling["mode"] == "none":
            scaling.update(status="disabled", total_device_submissions=len(prepared.result.get("wmx3_attempts", [])),
                           total_generation_metrics=generator)
        scaling["control_and_memory_model_calls"] = len(metrics["learning_calls"])
        scaling["control_and_memory_reported_tokens"] = metrics["learning_reported_tokens"]
        scaling["memory_update_status"] = metrics["status"]
        write_json(prepared.task_dir / "matts/summary.json", scaling)
        semantic = result.get("semantic_review", {})
        if isinstance(semantic.get("review_reported_total_tokens"), int):
            semantic["generation_learning_and_review_reported_tokens"] = (
                metrics["generator_plus_learning_reported_tokens"] + semantic["review_reported_total_tokens"])
            write_json(prepared.task_dir / "semantic_review_summary.json", semantic)
        write_json(active["folder"] / "update.json", metrics)
        write_json(active["folder"] / "memory_after.json", store.snapshot())
        store.backup(active["folder"] / "memory_after.sqlite3")
        prepared.event_store.append("reasoningbank/learning-end", metrics)
        eval_wmx3_pipeline.save_task_outputs(result, prepared.task_dir, response, program_already_persisted=True)
        return result, response
