"""Unified evaluation entry for the ReasoningBank WMX3 adaptation."""
from __future__ import annotations

import os
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[5]
BASE_M2_ROOT = PROJECT_ROOT / "experiment/M3/M3_base"
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiment.M3.M3_base.implementation.mccoder.src.experience import HarnessExperimentSpec
from experiment.shared.userlib import eval_wmx3_pipeline, llm_connection
from experiment.shared.userlib.llm_registry import LLM_PROVIDER_ENV_VAR
from .m3_experiment import M3Experiment, METHOD_VERSION

llm_provider = llm_connection.normalize_provider(os.getenv(LLM_PROVIDER_ENV_VAR))
EVAL_MODEL_NAME = llm_connection.model_name(os.getenv("MCEVAL_MODEL_NAME"), llm_provider)
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "run_results/M3/online_test"
supported_llm_providers = frozenset(llm_connection.load_providers())
supports_partial_resume = False
supports_failed_continuation = False
EXPERIMENT_METHOD_VERSION = METHOD_VERSION
_source_root = Path(__file__).parent
_vendor_root = _source_root.parent / "vendor/reasoning_bank"
SPEC = HarnessExperimentSpec(
    agent_name="m3", experiment_label="M3", script_dir=_source_root.parent,
    doc_root=PROJECT_ROOT / "doc/WMX3_SDK_3.7_Markdown",
    template_path=PROJECT_ROOT / "experiment/shared/userlib/WMX3Initialization.cpp",
    prompt_path=BASE_M2_ROOT / "prompts/prompt_tool_agent.txt",
    config_path=PROJECT_ROOT / "experiment/M3/config.json",
    cordis_path=BASE_M2_ROOT / "implementation/mccoder/runtime/cordis.yml",
    generation_config_path=BASE_M2_ROOT / "config.json",
    history_mode="disabled", default_output_dir=DEFAULT_OUTPUT_DIR,
    model_name=EVAL_MODEL_NAME, model_provider=llm_provider,
    extra_fingerprint_paths=tuple(sorted(_source_root.glob("*.py"))) + tuple(sorted(_vendor_root.rglob("*.py"))) + (
        _vendor_root / "UPSTREAM.json", PROJECT_ROOT / "experiment/M3/config.json",
        BASE_M2_ROOT / "implementation/mccoder/src/experience.py"),
)
EXPERIMENT = M3Experiment(SPEC)
llm_name = SPEC.llm_name


def requires_serial_task_execution():
    # The common experiment instance owns one active task and one run-local bank.
    return True


configure_task_split = EXPERIMENT.configure_task_split
configure_max_steps = EXPERIMENT.configure_max_steps
can_continue_task = EXPERIMENT.can_continue_task
execute_prepared_eval_task = EXPERIMENT.execute_prepared_eval_task
execute_prepared_task = EXPERIMENT.execute_prepared_task
has_execution_error = eval_wmx3_pipeline.has_execution_error
save_task_outputs = eval_wmx3_pipeline.save_task_outputs


def prepare_task(task_id, message, difficulty=None, resume_partial=False, continue_task=False):
    return EXPERIMENT.prepare_task(task_id, message, difficulty, llm_provider=llm_provider,
                                   resume_partial=resume_partial, continue_task=continue_task)


def run_eval_task(task_id, instruction, difficulty=None):
    return execute_prepared_eval_task(prepare_task(task_id, instruction, difficulty))


def on_message(task_id, message, difficulty=None):
    return execute_prepared_task(prepare_task(task_id, message, difficulty))


if __name__ == "__main__":
    raise SystemExit("Use python eval_test.py --agent m3 from the project root.")
