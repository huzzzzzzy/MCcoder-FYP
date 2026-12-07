#!/usr/bin/env python
"""M2 common solver with independent semantic acceptance, promoted from M7."""

from __future__ import annotations


import os
from pathlib import Path
import sys
from typing import Any


SCRIPT_DIR = Path(__file__).resolve().parents[1]
M2_ROOT = SCRIPT_DIR.parent
PROJECT_ROOT = next(
    root for root in Path(__file__).resolve().parents
    if (root / "eval_test.py").is_file() and (root / "experiment/shared").is_dir()
)
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiment.M3.M3_base.implementation.mccoder.src.m2_experiment import (  # noqa: E402
    HarnessExperimentSpec,
    M2Experiment,
    PreparedHarnessTask,
)
from experiment.shared.userlib import eval_wmx3_pipeline as shared_wmx3_pipeline  # noqa: E402
from experiment.shared.userlib import llm_connection
from experiment.shared.userlib.llm_registry import LLM_PROVIDER_ENV_VAR




llm_provider = llm_connection.normalize_provider(os.getenv(LLM_PROVIDER_ENV_VAR))
EVAL_MODEL_NAME = llm_connection.model_name(
    os.getenv("MCEVAL_MODEL_NAME"), llm_provider
)
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "run_results/M2/semantic_feedback_v2"
supported_llm_providers = frozenset(llm_connection.load_providers())
supports_partial_resume = False
supports_failed_continuation = True

SPEC = HarnessExperimentSpec(
    agent_name="m2",
    experiment_label="M2",
    script_dir=SCRIPT_DIR,
    doc_root=PROJECT_ROOT / "doc/WMX3_SDK_3.7_Markdown",
    template_path=PROJECT_ROOT / "experiment/shared/userlib" / "WMX3Initialization.cpp",
    prompt_path=(PROJECT_ROOT / "experiment/M3/M3_base") / "prompts/prompt_tool_agent.txt",
    config_path=(PROJECT_ROOT / "experiment/M3/M3_base") / "config.json",
    semantic_review_config_path=PROJECT_ROOT / "experiment/M3/M3_base/review_config.json",
    semantic_review_prompt_path=PROJECT_ROOT / "experiment/M3/M3_base/prompts/reviewer.txt",
    cordis_path=SCRIPT_DIR / "runtime" / "cordis.yml",
    default_output_dir=DEFAULT_OUTPUT_DIR,
    model_name=EVAL_MODEL_NAME,
    model_provider=llm_provider,
)
EXPERIMENT = M2Experiment(SPEC)
llm_name = SPEC.llm_name


def configure_max_steps(max_steps: int | None) -> None:
    """Set the cumulative model-Step limit for tasks in this evaluation run."""
    EXPERIMENT.configure_max_steps(max_steps)


def prepare_task(
    task_id: int,
    message: str,
    difficulty: int | None = None,
    resume_partial: bool = False,
    continue_task: bool = False,
) -> PreparedHarnessTask:
    return EXPERIMENT.prepare_task(
        task_id,
        message,
        difficulty,
        llm_provider=llm_provider,
        resume_partial=resume_partial,
        continue_task=continue_task,
    )


def can_continue_task(
    task_id: int,
    message: str,
    difficulty: int | None = None,
) -> bool:
    return EXPERIMENT.can_continue_task(
        task_id,
        message,
        difficulty,
        llm_provider=llm_provider,
    )


def execute_prepared_eval_task(
    prepared: PreparedHarnessTask,
    *,
    send_code: Any | None = None,
) -> tuple[dict[str, Any], str]:
    return EXPERIMENT.execute_prepared_eval_task(prepared, send_code=send_code)


def execute_prepared_task(prepared: PreparedHarnessTask) -> str:
    return EXPERIMENT.execute_prepared_task(prepared)


def run_eval_task(
    task_id: int,
    instruction: str,
    difficulty: int | None = None,
) -> tuple[dict[str, Any], str]:
    prepared = prepare_task(task_id, instruction, difficulty)
    return execute_prepared_eval_task(prepared)


def on_message(
    task_id: int,
    message: str,
    difficulty: int | None = None,
) -> str:
    prepared = prepare_task(task_id, message, difficulty)
    return execute_prepared_task(prepared)


has_execution_error = shared_wmx3_pipeline.has_execution_error
save_task_outputs = shared_wmx3_pipeline.save_task_outputs


if __name__ == "__main__":
    raise SystemExit(
        "Use `python eval_test.py --agent m2 --llm-provider <provider>` "
        "from the project root."
    )
