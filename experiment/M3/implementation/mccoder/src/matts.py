"""MaTTS independent candidates and same-session refinement on the M2 runtime."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import random
import shutil
from types import SimpleNamespace

from experiment.M3.M3_base.implementation.mccoder.src.execution_events import summarize_harness_events
from experiment.M3.M3_base.implementation.mccoder.src.wmx3_bridge import Wmx3SubmitBridge, _submission_response
from experiment.shared.userlib import eval_wmx3_pipeline
from ..vendor.reasoning_bank.WebArena.prompts.memory_instruction import SEQUENTIAL_PROMPT, SEQUENTIAL_FOLLOWING_PROMPT
from .learning import saved_evidence
from .memory import write_json
from .prompting import ReasoningPromptExperiment, infrastructure_error


class RefinementBridge(Wmx3SubmitBridge):
    """Reopen the same workspace after a completed Turn, enforcing each stage's budget."""
    def __init__(self, *args, submissions_per_stage, **kwargs):
        super().__init__(*args, **kwargs)
        self.submissions_per_stage = submissions_per_stage
        self.round_start = 0

    def begin_refinement(self):
        with self._condition:
            if self._active_attempt_id is not None:
                raise ValueError("Cannot refine while a VM submission is active")
            previous = (deepcopy(self._terminal_response), self._terminal_codereturn)
            self.round_start = len(self._attempts)
            self.max_correction_attempts = (None if self.submissions_per_stage is None else
                                            self.round_start + self.submissions_per_stage - 1)
            self._terminal_response = None
            self._terminal_codereturn = None
            return previous

    def finish_refinement(self, previous):
        with self._condition:
            if len(self._attempts) != self.round_start:
                return
            old_terminal, old_response = previous
            if old_terminal is None or self._terminal_response is not None:
                return
            last_hash = self._attempts[-1]["code_sha256"] if self._attempts else None
            current_hash = hashlib.sha256((self.task_dir / "Program.cpp").read_bytes()).hexdigest()
            if current_hash == last_hash:
                self._terminal_response, self._terminal_codereturn = old_terminal, old_response
            else:
                response, text = self._budget_failure("unsubmitted_refinement", "Refinement changed code without executing it.")
                self._terminal_response, self._terminal_codereturn = response, text

    def _budget_failure(self, kind, message, attempt_id="matts-host-limit"):
        outcome = eval_wmx3_pipeline.validation_failure_outcome([message], error_kind=kind)
        response = _submission_response(status="terminal_failure", attempt_id=attempt_id,
            candidate_index=len(self._attempts), submission=None, error_kind=kind, repairable=False,
            diagnostics=message)
        return response, outcome.codereturn

    def _execute_submission(self, attempt_id, expected_sha256):
        if self.submissions_per_stage is not None and len(self._attempts) - self.round_start >= self.submissions_per_stage:
            return self._budget_failure("matts_submission_budget", "MaTTS stage exhausted its actual submission budget.", attempt_id)
        return super()._execute_submission(attempt_id, expected_sha256)


class RefiningSession:
    def __init__(self, session, bridge, prepared, settings):
        self.session, self.bridge, self.prepared, self.settings = session, bridge, prepared, settings

    def run(self, prompt):
        events = []
        final_response, finish_reason = "", "error"
        rounds = []
        self.prepared.result["matts_refinement"] = rounds
        for index in range(self.settings["scaling_factor"]):
            previous = self.bridge.begin_refinement() if index else None
            if index:
                source = SEQUENTIAL_PROMPT if index == 1 else SEQUENTIAL_FOLLOWING_PROMPT
                prompt = source.split("Output must stay")[0].strip() + (
                    "\nContinue in this same WMX3 Session and workspace with the native tools. "
                    "Check the original task, units, axes, IO, motion order and execution observations. "
                    "If you change Program.cpp, submit the changed code. If the existing executed code is correct, "
                    "you may confirm it without another device submission. Use only the visible task and tool feedback.")
            write_json(self.prepared.task_dir / f"matts_round{index + 1:02}/prompt.json", {"prompt": prompt})
            row = {"round": index + 1, "session_id": getattr(self.session, "id", None), "status": "error"}
            rounds.append(row)
            try:
                result = self.session.run(prompt)
                events.extend(result.events)
                final_response, finish_reason = result.final_response, result.finish_reason
                row.update(status=finish_reason, final_response=final_response,
                           generation_metrics=summarize_harness_events(result.events))
            except Exception as exc:
                row["error_type"] = type(exc).__name__
                row["usage_status"] = "partial_turn_usage_unavailable"
                finish_reason = "error"
            finally:
                if previous is not None:
                    self.bridge.finish_refinement(previous)
                row["cumulative_device_submissions"] = len(self.bridge.snapshot()["attempts"])
                write_json(self.prepared.task_dir / f"matts_round{index + 1:02}/result.json", row)
                self.prepared.event_store.append("matts/refinement-round", row)
            if finish_reason != "completed":
                break
        return SimpleNamespace(events=events, finish_reason=finish_reason, final_response=final_response)


class RefiningHarness:
    def __init__(self, harness, bridge, prepared, settings):
        self.harness, self.bridge, self.prepared, self.settings = harness, bridge, prepared, settings

    def start_session(self, session_id):
        return RefiningSession(self.harness.start_session(session_id), self.bridge, self.prepared, self.settings)

    def close(self):
        self.harness.close()


class ScalingCandidate(ReasoningPromptExperiment):
    def __init__(self, spec, *, folder, memory_block, memory_metadata, matts_settings, **kwargs):
        super().__init__(spec, **kwargs)
        self.folder = Path(folder)
        self.memory_block, self.memory_metadata = memory_block, memory_metadata
        self.matts_settings = matts_settings

    def _task_dir(self, task_id):
        return self.folder

    def _load_settings(self):
        limit = self.matts_settings["max_submissions_per_stage"]
        return replace(super()._load_settings(), max_correction_attempts=None if limit is None else limit - 1)

    def _history_injection(self, instruction, top_k, task_id):
        metadata = deepcopy(self.memory_metadata)
        metadata.update(embedding_api_calls=0, vector_query_count=0, reused_parent_retrieval=True)
        return self.memory_block, metadata

    def _history_top_k(self):
        return 1

    def _attach_semantic_review(self, prepared, response):
        # Final independent acceptance runs once after choosing the actual output.
        return prepared.result, response

    def _new_wmx3_bridge(self, prepared, send_code):
        if self.matts_settings["mode"] != "sequential":
            return super()._new_wmx3_bridge(prepared, send_code)
        return RefinementBridge(task_id=prepared.task_id, agent_name=prepared.spec.agent_name,
            model_name=prepared.spec.model_name, task_dir=prepared.task_dir,
            max_correction_attempts=prepared.settings.max_correction_attempts,
            submissions_per_stage=self.matts_settings["max_submissions_per_stage"],
            event_store=prepared.event_store, send_code=send_code)

    def _new_harness(self, prepared, wmx3_bridge, vector_bridge):
        harness = super()._new_harness(prepared, wmx3_bridge, vector_bridge)
        if self.matts_settings["mode"] == "sequential":
            return RefiningHarness(harness, wmx3_bridge, prepared, self.matts_settings)
        return harness


def promote_candidate(parent, candidate, *, selected=True):
    """Preserve the chosen submitted code/logs and its host evidence under the public task root."""
    preserved = {key: parent.result[key] for key in (
        "reasoningbank", "experiment_method_version", "evaluation_protocol", "retrieval_method",
        "retrieval_history_prompt", "retrieval_history_mode", "retrieval_history_vector_top_k")}
    for path in candidate.task_dir.iterdir():
        if path.name == "execution_events.jsonl":
            continue
        target = parent.task_dir / path.name
        if path.is_dir():
            shutil.copytree(path, target, dirs_exist_ok=True)
        else:
            shutil.copy2(path, target)
    parent.generated_code, parent.submitted_sha256 = candidate.generated_code, candidate.submitted_sha256
    if parent.generated_code is not None:
        (parent.task_dir / "Program.cpp").write_text(parent.generated_code, encoding="utf-8")
    parent.result.update(candidate.result)
    parent.result.update(preserved)
    for line in (candidate.task_dir / "execution_events.jsonl").read_text().splitlines():
        event = json.loads(line)
        if event["type"] == "wmx3/result":
            parent.event_store.append(event["type"], event["data"])
    event_type = "matts/selected-trajectory" if selected else "matts/incomplete-candidate"
    parent.event_store.append(event_type, {"source": str(candidate.task_dir),
                                          "code_sha256": candidate.submitted_sha256})


def execute_scaled(experiment, prepared, *, send_code=None):
    active = experiment._active
    settings = active["settings"]["matts"]
    factor = settings["scaling_factor"]
    sequential = settings["mode"] == "sequential"
    count = 1 if sequential else factor
    candidates, evidences, responses = [], [], []
    metrics = prepared.result["matts"]
    total_generation = {}
    for index in range(count):
        folder = prepared.task_dir / f"matts/candidate{index + 1:02}"
        actor = ScalingCandidate(experiment.spec, folder=folder, memory_block=active["memory_block"],
            memory_metadata=prepared.result["retrieval_history_prompt"], matts_settings=settings,
            harness_factory=experiment.harness_factory, vector_searcher_factory=experiment.vector_searcher_factory)
        actor.configure_max_steps(prepared.settings.max_tool_rounds_per_candidate)
        candidate = actor.prepare_task(prepared.task_id, prepared.instruction, prepared.difficulty,
                                       llm_provider=prepared.provider)
        result, response = actor.execute_prepared_eval_task(candidate, send_code=send_code)
        for key, value in result["session_metrics"].items():
            if type(value) in (int, float):
                total_generation[key] = total_generation.get(key, 0) + value
        failure = infrastructure_error(result)
        if failure:
            # Do not compare or learn from an incomplete provider/environment run.
            promote_candidate(prepared, candidate, selected=False)
            prepared.result["session_metrics"] = total_generation
            metrics.update(status="infrastructure_error", failed_candidate=index + 1,
                           total_generation_metrics=total_generation,
                           total_device_submissions=sum(row["device_submissions"] for row in metrics["candidates"])
                           + len(result["wmx3_attempts"]))
            prepared.result["matts"] = metrics
            write_json(prepared.task_dir / "matts/summary.json", metrics)
            return experiment._finish_failure(prepared, result.get("task_error") or response,
                                               error_kind=failure)
        candidates.append(candidate)
        responses.append(response)
        evidence = saved_evidence(candidate, response, active["settings"]["max_learning_input_bytes"] // 2)
        evidences.append(evidence)
        write_json(folder / "matts_evidence.json", evidence)
        metrics["candidates"].append({"index": index + 1, "directory": str(folder),
            "code_sha256": candidate.submitted_sha256, "native_success": evidence["native_task_success"],
            "device_submissions": len(result["wmx3_attempts"]), "generation_metrics": result["session_metrics"],
            "refinement_rounds": result.get("matts_refinement", [])})
        metrics.update(status="generating", total_generation_metrics=total_generation,
                       total_device_submissions=sum(row["device_submissions"] for row in metrics["candidates"]))
        write_json(prepared.task_dir / "matts/summary.json", metrics)
    active["parallel_evidences"] = evidences if not sequential and count > 1 else None
    prepared.result["session_metrics"] = total_generation
    prepared.llm_time = sum(candidate.llm_time for candidate in candidates)
    learner = experiment.learner(active["folder"], active["metrics"], active["settings"])
    try:
        if sequential or count == 1:
            selected = 0
        elif settings["parallel_selection"] == "random":
            seed = f"{settings['selection_seed']}:{prepared.task_id}"
            selected = random.Random(seed).randrange(count)
        else:
            selected = learner.select_candidate(evidences)
    except Exception as exc:
        metrics.update(status="selection_failed", error_type=type(exc).__name__)
        write_json(prepared.task_dir / "matts/summary.json", metrics)
        return experiment._finish_failure(prepared, "MaTTS could not select a final trajectory.",
                                           error_kind="matts_selection_failed")
    promote_candidate(prepared, candidates[selected])
    prepared.result["session_metrics"] = total_generation
    prepared.result["matts"] = metrics
    metrics.update(status="completed", selected_candidate=selected + 1,
                   selected_code_sha256=prepared.submitted_sha256,
                   output_metric="final_refined" if sequential else settings["parallel_selection"])
    write_json(prepared.task_dir / "matts/summary.json", metrics)
    return experiment._save_and_return(prepared, responses[selected])
