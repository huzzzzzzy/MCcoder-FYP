"""Experience-only extension points over the common M2 solver.

Generation, native tools, retrieval, submission, repair, continuation and metrics
remain implemented by M2Experiment. Experience changes only the fresh task prompt.
"""
from dataclasses import dataclass
from pathlib import Path

from .m2_experiment import HarnessExperimentSpec as M2Spec, M2Experiment, PreparedHarnessTask


@dataclass(frozen=True, slots=True)
class HarnessExperimentSpec(M2Spec):
    history_mode: str = "disabled"
    history_vector_path: Path | None = None
    history_vector_env: str | None = None


def disabled_history():
    return "", {"mode": "disabled", "status": "disabled", "top_k": 0,
                "candidate_count": 0, "matched_count": 0, "hit_count": 0,
                "implementation_count": 0, "selected_code_ids": [], "selected_path_ids": [],
                "embedding_api_calls": 0, "vector_query_count": 0, "embedding_elapsed_ms": 0.0,
                "embedding_usage": None, "embedding_usage_status": "not_called",
                "injection_bytes": 0, "injection_sha256": None, "injected": False,
                "truncated": False, "elapsed_ms": 0.0, "error": None}


class ExperienceExperiment(M2Experiment):
    def _history_injection(self, instruction, top_k, task_id):
        return disabled_history()

    def _history_top_k(self):
        return 0

    def _continuation_state(self, **kwargs):
        state = super()._continuation_state(**kwargs)
        changed = [key for key in state.fingerprint_changes
                   if key.startswith("experience_source_")]
        if changed:
            raise ValueError("Experience configuration changed; start a fresh task: " + ", ".join(changed))
        return state

    def prepare_task(self, *args, **kwargs):
        prepared = super().prepare_task(*args, **kwargs)
        top_k = self._history_top_k()
        if prepared.continuing:
            block = ""
            metadata = {"mode": self.spec.history_mode, "status": "retained_in_session",
                        "top_k": top_k, "injected": False, "reused_existing_prompt": True}
        else:
            block, metadata = self._history_injection(prepared.instruction, top_k, prepared.task_id)
        if block:
            # Keep the complete M2 prompt intact and append only reference data.
            prepared.task_prompt += "\n\n" + block
        prepared.result.update({"solver_base": "M2", "retrieval_history_prompt": metadata,
                                "retrieval_history_mode": metadata["mode"],
                                "retrieval_history_vector_top_k": top_k})
        if not prepared.continuing:
            prepared.event_store.append("retrieval-history/prompt-injection", metadata)
        return prepared
