"""Registered M4 solver with owned graph, runtime and acceptance resources."""
import os
from pathlib import Path

from experiment.M4.implementation.mccoder.base_m2.experience import HarnessExperimentSpec
from experiment.shared.userlib import llm_connection, eval_wmx3_pipeline
from experiment.shared.userlib.llm_registry import LLM_PROVIDER_ENV_VAR
from .m4_experiment import M4Experiment, METHOD_VERSION

PROJECT = Path(__file__).resolve().parents[5]
SCRIPT_DIR = Path(__file__).resolve().parents[1]
METHOD_ROOT = SCRIPT_DIR.parents[1]
DOC_ROOT = PROJECT / "doc/WMX3_SDK_3.7_M4_Snapshot"
llm_provider = llm_connection.normalize_provider(os.getenv(LLM_PROVIDER_ENV_VAR))
EVAL_MODEL_NAME = llm_connection.model_name(os.getenv("MCEVAL_MODEL_NAME"), llm_provider)
DEFAULT_OUTPUT_DIR = PROJECT / "run_results/M4/online_test"
supported_llm_providers = frozenset(llm_connection.load_providers())
supports_partial_resume = False
supports_failed_continuation = False
semantic_review_owner = "M4"
EXPERIMENT_METHOD_VERSION = METHOD_VERSION

SPEC = HarnessExperimentSpec(agent_name="m4", experiment_label="M4", script_dir=SCRIPT_DIR,
    doc_root=DOC_ROOT,
    template_path=PROJECT / "experiment/shared/userlib/WMX3Initialization.cpp",
    prompt_path=METHOD_ROOT / "prompts/prompt_tool_agent.txt",
    config_path=METHOD_ROOT / "config.json", cordis_path=SCRIPT_DIR / "runtime/cordis.yml",
    default_output_dir=DEFAULT_OUTPUT_DIR, model_name=EVAL_MODEL_NAME, model_provider=llm_provider,
    generation_config_path=METHOD_ROOT / "base_generation_config.json",
    history_mode="experience_first_graph_tools",
    semantic_review_root=SCRIPT_DIR / "src/semantic_review",
    semantic_review_config_path=METHOD_ROOT / "review_config.json",
    semantic_review_prompt_path=METHOD_ROOT / "prompts/reviewer.txt",
    extra_fingerprint_paths=tuple(Path(__file__).with_name(name) for name in
        ("app_MCCoder_M4_eval.py", "m4_experiment.py", "experience_first.py", "m4_wmx3_bridge.py",
         "graph_memory.py", "build_graph.py", "distilled_graph.py", "document_refresh.py",
         "graph_tools.py", "experience_management.py", "trajectory_graph.py", "document_search.py",
         "retrieval_history_vector.py", "retrieval_history.py", "online_memory.py",
         "learn_m2_trajectories.py", "experience_review.py", "training_sources.py",
         "annotate_history_sample.py", "import_retrieval_routes.py", "task_code.py",
         "learn_individual_experiences.py")) + (
            SCRIPT_DIR / "runtime/m2_plugin.ts", SCRIPT_DIR / "runtime/experience_first.ts",
            SCRIPT_DIR / "runtime/budget_state.ts", SCRIPT_DIR / "runtime/tool_surface.ts",
            SCRIPT_DIR / "runtime/graph_policy.txt", METHOD_ROOT / "config.json",
            SCRIPT_DIR / "runtime/base_m2_plugin.ts",
            SCRIPT_DIR / "base_m2/experience.py"))
EXPERIMENT = M4Experiment(SPEC)
llm_name = SPEC.llm_name


def requires_serial_task_execution():
    return EXPERIMENT.memory_mode() == "online"


def configure_max_steps(value):
    EXPERIMENT.configure_max_steps(value)


def configure_task_split(value):
    EXPERIMENT.configure_task_split(value)


def configure_task_split_identity(value):
    EXPERIMENT.configure_task_split_identity(value)


def prepare_task(task_id, instruction, difficulty=None, resume_partial=False, continue_task=False):
    return EXPERIMENT.prepare_task(task_id, instruction, difficulty, llm_provider=llm_provider,
                                  resume_partial=resume_partial, continue_task=continue_task)


def execute_prepared_eval_task(prepared, *, send_code=None):
    return EXPERIMENT.execute_prepared_eval_task(prepared, send_code=send_code)


def execute_prepared_task(prepared):
    return EXPERIMENT.execute_prepared_task(prepared)


def run_eval_task(task_id, instruction, difficulty=None):
    return execute_prepared_eval_task(prepare_task(task_id, instruction, difficulty))


def on_message(task_id, instruction, difficulty=None):
    return execute_prepared_task(prepare_task(task_id, instruction, difficulty))


has_execution_error = eval_wmx3_pipeline.has_execution_error
save_task_outputs = eval_wmx3_pipeline.save_task_outputs
