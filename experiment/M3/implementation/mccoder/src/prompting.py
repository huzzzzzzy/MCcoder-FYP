"""ReasoningBank system-memory injection over the unchanged M2 solver."""
from experiment.M3.M3_base.implementation.mccoder.src.m2_experiment import M2Experiment


MEMORY_INSTRUCTION = (
    "Below are some memory items that I accumulated from past interaction from the environment "
    "that may be helpful to solve the task. You can use it when you feel it's relevant. In each step, "
    "please first explicitly discuss if you want to use each memory item or not, and then take action."
)


class ReasoningPromptExperiment(M2Experiment):
    def prepare_task(self, *args, **kwargs):
        prepared = super().prepare_task(*args, **kwargs)
        block, metadata = self._history_injection(
            prepared.instruction, self._history_top_k(), prepared.task_id)
        if block:
            prepared.system_prompt += "\n\n" + block
        prepared.result.update(
            solver_base="M2", retrieval_history_prompt=metadata,
            retrieval_history_mode=metadata["mode"],
            retrieval_history_vector_top_k=self._history_top_k())
        prepared.event_store.append("retrieval-history/prompt-injection", metadata)
        return prepared


def infrastructure_error(result):
    """Read real M2 failure fields; ordinary task failures remain learnable."""
    kinds = [result.get("task_error_kind"), result.get("error_kind")]
    for key in ("wmx3_run", "wmx3_tool_terminal"):
        value = result.get(key)
        if isinstance(value, dict):
            # Host connection/response timeouts carry this flag. A remote
            # program reaching its own run deadline is a task failure instead.
            if value.get("transport_error") is True:
                return value.get("error_kind") or "wmx3_transport"
            kinds.append(value.get("error_kind"))
    return next((kind for kind in kinds if isinstance(kind, str) and (
        kind in {"harness_infrastructure", "wmx3_connection", "wmx3_transport",
                 "wmx3_configuration", "wmx3_integrity"}
        or kind.startswith("harness_provider_"))), None)
