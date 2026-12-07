"""Console progress reporting that cooperates with the evaluation tqdm bar."""

from __future__ import annotations

from datetime import datetime
import sys

from tqdm import tqdm


STAGE_LABELS = {
    "task": "Task Scheduling",
    "retrieval": "Retrieval",
    "llm": "LLM Generation",
    "validation": "Code Validation",
    "wmx3_queue": "WMX3 Queue",
    "wmx3": "WMX3 Execution",
    "correction": "Retrieval/Correction",
    "retrieval_agent": "Retrieval Agent",
    "code_generation_agent": "Code Generation Agent",
    "experience_agent": "Experience Agent",
    "postprocess": "Post-processing",
    "done": "Task Complete",
    "error": "Task Error",
}


def report_progress(task_id, stage, detail="", *, agent=None, model=None):
    """Write one line without corrupting an active tqdm progress display."""
    stage_label = STAGE_LABELS.get(str(stage), str(stage))
    fields = [datetime.now().strftime("%H:%M:%S"), f"Task ID={task_id}"]
    if agent:
        fields.append(f"Agent={str(agent).upper()}")
    if model:
        fields.append(f"Model={model}")
    fields.append(f"Stage={stage_label}")
    if detail:
        fields.append(str(detail))
    # tqdm itself renders on stderr by default. Using the same stream and
    # tqdm's shared output lock keeps worker-thread messages from overwriting
    # or splitting the live progress bar.
    tqdm.write("[Progress] " + " | ".join(fields), file=sys.stderr)
