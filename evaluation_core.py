import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import contextmanager
import hashlib
import importlib
import os
import random
import re
import shutil
import sys

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
EXPERIMENT_ROOT = os.path.join(REPO_ROOT, "experiment")
RESULTS_ROOT = os.path.join(REPO_ROOT, "run_results")
DEFAULT_DATASET_DIR = os.path.join(
    REPO_ROOT,
    "datasets",
    "MCCoder_186_Tasks",
)

from experiment.shared.userlib.eval_progress import report_progress
from experiment.shared.userlib.eval_wmx3_pipeline import (
    serialized_wmx3_execution,
    wmx3_task_context,
)
from experiment.shared.userlib import llm_connection, llm_registry

from experiment.shared.userlib.llm_registry import LLM_PROVIDER_DEEPSEEK, LLM_PROVIDER_ENV_VAR
import json
from tqdm import tqdm
HARNESS_AGENT_NAMES = ("m2", "m3", "m4")
AGENT_REGISTRY = {
    "m1": {
        "module": "experiment.M1.implementation.app_MCCoder_M1_eval",
        "path": REPO_ROOT,
        "log_root": os.path.join(RESULTS_ROOT, "M1"),
    },
    **{
        name: {
            "module": f"experiment.{name.upper()}.implementation.mccoder.src.app_MCCoder_{name.upper()}_eval",
            "path": REPO_ROOT,
            "log_root": os.path.join(RESULTS_ROOT, name.upper()),
        }
        for name in HARNESS_AGENT_NAMES
    },
}
HARNESS_CONTINUATION_AGENTS = frozenset({"m2"})


def _canonical_json_sha256(value):
    payload = json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def load_task_split_manifest(path, dataset, selection):
    """Validate and project one immutable train/test task split."""
    source = resolve_repo_relative_path(path)
    with open(source, "r", encoding="utf-8") as handle:
        manifest = json.load(handle)
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
        raise ValueError(f"Unsupported task split manifest: {source}")
    dataset_sha = _canonical_json_sha256(dataset)
    if manifest.get("dataset_sha256") != dataset_sha:
        raise ValueError("Task split manifest dataset SHA256 does not match evaluation dataset.")
    train_ids = manifest.get("train_task_ids")
    test_ids = manifest.get("test_task_ids")
    if not isinstance(train_ids, list) or not isinstance(test_ids, list):
        raise ValueError("Task split manifest must contain train_task_ids and test_task_ids.")
    all_ids = [*train_ids, *test_ids]
    if any(isinstance(item, bool) or not isinstance(item, int) for item in all_ids):
        raise ValueError("Task split manifest IDs must be integers.")
    if len(all_ids) != len(set(all_ids)):
        raise ValueError("Task split manifest contains duplicate or overlapping IDs.")
    valid_ids = {item["TaskId"] for item in dataset}
    if set(all_ids) != valid_ids:
        raise ValueError("Task split manifest must partition the complete evaluation dataset.")
    selected = {
        "train": list(train_ids),
        "test": list(test_ids),
        "all": sorted(all_ids),
    }[selection]
    with open(source, "rb") as handle:
        manifest_sha256 = hashlib.sha256(handle.read()).hexdigest()
    return {
        "path": source,
        "sha256": manifest_sha256,
        "split_id": manifest.get("split_id"),
        "selection": selection,
        "task_ids": sorted(selected),
    }

def parse_agent_names(value):
    names = [name.strip().lower() for name in str(value).split(",") if name.strip()]
    if not names:
        raise ValueError("--agent cannot be empty.")
    if names == ["all"]:
        return list(AGENT_REGISTRY)
    invalid_names = [name for name in names if name not in AGENT_REGISTRY]
    if invalid_names:
        valid_names = ", ".join(list(AGENT_REGISTRY) + ["all"])
        raise ValueError(f"Unknown agent(s): {', '.join(invalid_names)}. Valid values: {valid_names}")
    return list(dict.fromkeys(names))


def normalize_model_name(value, provider="deepseek"):
    return llm_connection.model_name(value, provider)


def parse_model_names(value, provider="deepseek"):
    if not value:
        return None
    names = [name.strip() for name in value.split(",") if name.strip()]
    if not names:
        raise ValueError("--model-name cannot be empty")
    if [name.lower() for name in names] == ["all"]:
        return llm_connection.configured_models(provider)
    return list(dict.fromkeys(normalize_model_name(name, provider) for name in names))


def agent_paths():
    return [config["path"] for config in AGENT_REGISTRY.values()]

def normalize_eval_llm_provider(provider):
    return llm_connection.normalize_provider(provider)


def _finalize_loaded_agent(agent, agent_name, llm_provider):
    provider = normalize_eval_llm_provider(llm_provider)
    llm_connection.model_name(agent.EVAL_MODEL_NAME, provider)
    supported_providers = getattr(agent, "supported_llm_providers", None)
    if supported_providers is None:
        supported_providers = frozenset(
            llm_connection.load_providers().keys()
        )
    if supported_providers is not None and provider not in supported_providers:
        supported_text = ", ".join(sorted(str(item) for item in supported_providers))
        spec = getattr(agent, "SPEC", None)
        agent_label = (
            getattr(spec, "agent_name", None)
            or getattr(agent, "__name__", None)
            or agent.__class__.__name__
        )
        raise ValueError(
            f"Agent {agent_label} does not "
            f"support LLM provider {provider!r}. Supported provider(s): "
            f"{supported_text}."
        )
    agent.llm_provider = provider
    return agent


def load_agent(agent_name, model_name=None, llm_provider=LLM_PROVIDER_DEEPSEEK):
    selected_provider = normalize_eval_llm_provider(llm_provider)
    selected_model = llm_connection.model_name(model_name, selected_provider)
    if selected_model is not None:
        os.environ["MCEVAL_MODEL_NAME"] = selected_model
    else:
        os.environ.pop("MCEVAL_MODEL_NAME", None)
    os.environ[LLM_PROVIDER_ENV_VAR] = selected_provider


    agent_config = AGENT_REGISTRY[agent_name]
    module_path = agent_config["path"]
    if not os.path.isdir(module_path):
        raise FileNotFoundError(f"Agent path does not exist: {module_path}")
    for path in agent_paths():
        while path in sys.path:
            sys.path.remove(path)
    sys.path.insert(0, module_path)

    module_name = agent_config["module"]
    existing_module = sys.modules.get(module_name)
    if existing_module is not None:
        module_file = os.path.abspath(existing_module.__file__)
        expected_dir = os.path.abspath(module_path) + os.sep
        if not module_file.startswith(expected_dir):
            del sys.modules[module_name]
        else:
            return _finalize_loaded_agent(
                importlib.reload(existing_module),
                agent_name,
                selected_provider,
            )
    return _finalize_loaded_agent(
        importlib.import_module(module_name),
        agent_name,
        selected_provider,
    )

def agent_log_root(agent_name):
    return AGENT_REGISTRY[agent_name]["log_root"]

def configure_agent_logging(agent_name):
    os.environ["MCCODER_LOG_ROOT"] = agent_log_root(agent_name)


@contextmanager
def local_vm_wmx3_receiver():
    """Route this evaluation run to the local Windows VM receiver."""
    from experiment.shared.userlib.wmx3_local_vm import resolve_vm_endpoint

    host, port = resolve_vm_endpoint()
    previous_target = os.environ.get("WMX3_RECEIVER_TARGET")
    os.environ["WMX3_RECEIVER_TARGET"] = "vm"
    try:
        tqdm.write(f"[WMX3] Windows VM receiver: {host}:{port}")
        yield
    finally:
        if previous_target is None:
            os.environ.pop("WMX3_RECEIVER_TARGET", None)
        else:
            os.environ["WMX3_RECEIVER_TARGET"] = previous_target


@contextmanager
def evaluation_output_directory(agent_names, output_dir=None):
    """Route evaluator and agent artifacts together for the duration of a run."""
    if output_dir is None:
        yield
        return
    if not os.fspath(output_dir).strip():
        raise ValueError("--output-dir must not be empty.")
    output_root = resolve_repo_relative_path(output_dir)
    if os.path.exists(output_root) and not os.path.isdir(output_root):
        raise ValueError(f"--output-dir must be a directory: {output_root}")

    original_configs = {
        name: AGENT_REGISTRY[name] for name in (agent_names or [])
    }
    original_env = os.environ.get("MCCODER_LOG_ROOT")
    try:
        for name, config in original_configs.items():
            AGENT_REGISTRY[name] = {
                **config,
                "log_root": os.path.join(output_root, name.upper()),
            }
        yield
    finally:
        AGENT_REGISTRY.update(original_configs)
        if original_env is None:
            os.environ.pop("MCCODER_LOG_ROOT", None)
        else:
            os.environ["MCCODER_LOG_ROOT"] = original_env


def task_log_directory_name(agent_name, task_id):
    """Return the current task directory name for one task output."""
    if agent_name not in AGENT_REGISTRY:
        raise KeyError(agent_name)
    return f"task{task_id}"


def initialize_agent_experiment(
    agent,
    agent_name,
    llm_name,
    resume,
):
    """Run an optional agent-specific hook once before task threads start."""
    hook = getattr(agent, "initialize_eval_experiment", None)
    if not callable(hook):
        return {"status": "unsupported"}
    kwargs = {
        "agent_name": agent_name,
        "llm_name": llm_name,
        "resume": bool(resume),
    }
    return hook(**kwargs)


def experiment_record_for_output(_agent_name, value):
    """Keep durable evaluator output free of machine-local paths."""
    return value


def finalize_agent_experiment(agent, agent_name, llm_name):
    """Run an optional agent-specific hook after every selected task ends."""
    hook = getattr(agent, "finalize_eval_experiment", None)
    if not callable(hook):
        return {"status": "unsupported"}
    return hook(agent_name=agent_name, llm_name=llm_name)

def append_eval_log(agent_name, llm_name, content):
    log_dir = os.path.join(agent_log_root(agent_name), llm_name)
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "log.txt")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(content)

def has_execution_error(agent, codereturn):
    return bool(agent.has_execution_error(codereturn))

def resolve_repo_relative_path(path):
    expanded_path = os.path.expanduser(path)
    if os.path.isabs(expanded_path):
        return os.path.abspath(expanded_path)
    return os.path.abspath(os.path.join(REPO_ROOT, expanded_path))

def resolve_dataset_dir(dataset_path=None):
    candidates = []
    if dataset_path:
        candidates.append(dataset_path)

    env_dataset_dir = os.getenv("MCEVAL_DATASET_DIR")
    if env_dataset_dir:
        candidates.append(env_dataset_dir)

    candidates.append(DEFAULT_DATASET_DIR)

    seen = set()
    checked_paths = []
    for candidate in candidates:
        if not candidate:
            continue
        resolved = resolve_repo_relative_path(candidate)
        if resolved in seen:
            continue
        seen.add(resolved)
        checked_paths.append(resolved)
        if os.path.isdir(resolved):
            return resolved

    raise FileNotFoundError(
        "Dataset directory not found. Use --dataset-path or "
        "MCEVAL_DATASET_DIR. Tried:\n"
        + "\n".join(f"  {path}" for path in checked_paths)
    )

def load_dataset(dataset_dir):
    """Load and validate numbered per-task JSON files from the configured dataset."""
    task_file_pattern = re.compile(r"^(\d+)_Task\.json$")
    task_files = []
    for filename in os.listdir(dataset_dir):
        match = task_file_pattern.fullmatch(filename)
        if match:
            task_files.append((int(match.group(1)), os.path.join(dataset_dir, filename)))

    if not task_files:
        raise FileNotFoundError(
            f"No numbered task JSON files such as 1_Task.json were found in: {dataset_dir}"
        )

    dataset = []
    seen_task_ids = set()
    for filename_task_id, task_path in sorted(task_files):
        with open(task_path, "r", encoding="utf-8") as file:
            item = json.load(file)

        missing_fields = [
            field
            for field in ("TaskId", "Instruction", "Difficulty")
            if field not in item
        ]
        if missing_fields:
            raise ValueError(
                f"{task_path} is missing required field(s): {', '.join(missing_fields)}"
            )

        task_id = item["TaskId"]
        if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id < 1:
            raise ValueError(f"{task_path}: TaskId must be a positive integer.")
        if task_id != filename_task_id:
            raise ValueError(
                f"Task ID mismatch: filename {filename_task_id}, "
                f"JSON TaskId {task_id} in {task_path}"
            )
        if task_id in seen_task_ids:
            raise ValueError(f"Duplicate TaskId {task_id} in {dataset_dir}")

        seen_task_ids.add(task_id)
        difficulty = item["Difficulty"]
        if type(difficulty) is not int or difficulty not in (1, 2, 3):
            raise ValueError(f"{task_path}: Difficulty must be 1, 2, or 3.")
        dataset.append(item)

    return dataset

def resolve_task_range(dataset, start_id=None, end_id=None):
    dataset_size = len(dataset)
    if dataset_size == 0:
        raise ValueError("Dataset is empty.")

    task_ids = [item["TaskId"] for item in dataset]
    resolved_start_id = min(task_ids) if start_id is None else int(start_id)
    resolved_end_id = max(task_ids) if end_id is None else int(end_id)

    if resolved_start_id < 1:
        raise ValueError("--start-id must be >= 1.")
    if resolved_end_id < 1:
        raise ValueError("--end-id must be >= 1.")
    if resolved_start_id > resolved_end_id:
        raise ValueError("--start-id must be <= --end-id.")
    if resolved_end_id > max(task_ids):
        raise ValueError(f"--end-id must be <= maximum dataset TaskId ({max(task_ids)}).")

    return resolved_start_id, resolved_end_id


def normalize_difficulties(difficulties):
    """None selects all levels; reject invalid programmatic input as well as CLI input."""
    if difficulties is None:
        return None
    if (not isinstance(difficulties, (list, tuple, set)) or not difficulties
            or any(type(value) is not int or value not in (1, 2, 3) for value in difficulties)):
        raise ValueError("--difficulties requires one or more of 1 (easy), 2 (medium), 3 (hard).")
    return sorted(set(difficulties))


def select_dataset_task_ids(dataset, start_id=None, end_id=None, difficulties=None):
    """Filter existing original IDs, never manufacture IDs in gaps or renumber tasks."""
    start_id, end_id = resolve_task_range(dataset, start_id, end_id)
    difficulties = normalize_difficulties(difficulties)
    return sorted(item["TaskId"] for item in dataset
                  if start_id <= item["TaskId"] <= end_id
                  and (difficulties is None or item["Difficulty"] in difficulties))


def select_task_ids(start_id, end_id, sample_size=None, random_seed=None):
    task_ids = list(range(start_id, end_id + 1))
    return sample_task_ids(task_ids, sample_size=sample_size, random_seed=random_seed)

def order_task_ids(dataset, task_ids, task_order="task-id"):
    """Order the final selection without changing sampling or resume membership."""
    if task_order == "task-id":
        return sorted(task_ids)
    if task_order == "difficulty":
        levels = {item["TaskId"]: item["Difficulty"] for item in dataset}
        return sorted(task_ids, key=lambda task_id: (levels[task_id], task_id))
    raise ValueError("--task-order must be task-id or difficulty.")


def sample_task_ids(task_ids, sample_size=None, random_seed=None):
    task_ids = list(task_ids)
    if sample_size is None or sample_size <= 0:
        return task_ids
    if sample_size > len(task_ids):
        raise ValueError(
            f"--sample-size ({sample_size}) must be <= selected task range size ({len(task_ids)})."
        )

    rng = random.Random(random_seed)
    return sorted(rng.sample(task_ids, sample_size))

def task_has_final_result(agent_name, llm_name, task_id):
    """Return True only when a task has a durable success/failed terminal marker."""
    task_dir = os.path.join(
        agent_log_root(agent_name),
        llm_name,
        task_log_directory_name(agent_name, task_id),
    )
    recovery_path = os.path.join(task_dir, "m4_recovery.json")
    if agent_name == "m4" and os.path.isfile(recovery_path):
        with open(recovery_path, encoding="utf-8") as handle:
            if json.load(handle).get("phase") != "complete":
                return False
    return any(
        os.path.isfile(os.path.join(task_dir, filename))
        for filename in ("result_final_success.txt", "result_final_failed.txt")
    )


def task_has_success_result(agent_name, llm_name, task_id):
    """Return whether a task has the durable success marker."""
    task_dir = os.path.join(
        agent_log_root(agent_name),
        llm_name,
        task_log_directory_name(agent_name, task_id),
    )
    return os.path.isfile(os.path.join(task_dir, "result_final_success.txt"))


def semantic_task_summary(agent_name, llm_name, task_id):
    """Read acceptance separately from process success; never turn a missing review into pass."""
    path = os.path.join(agent_log_root(agent_name), llm_name,
                        task_log_directory_name(agent_name, task_id), "execution_report.json")
    try:
        with open(path, encoding="utf-8") as handle:
            report = json.load(handle)
    except (OSError, ValueError):
        return {"status": "not_reviewed", "calls": 0, "tokens": 0}
    verdict = report.get("semantic_validation") or {}
    review = report.get("semantic_review") or {}
    status = (verdict.get("verdict") if verdict.get("model_verdict_submitted")
              else verdict.get("workflow_status", "not_reviewed"))
    return {"status": status, "calls": review.get("review_model_calls", 0),
            "tokens": review.get("review_reported_total_tokens", 0)}


def reset_task_log_directory(agent_name, llm_name, task_id):
    """Delete one existing task directory immediately before rerunning it."""
    if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id < 1:
        raise ValueError(f"TaskId must be a positive integer, got: {task_id!r}")
    if not isinstance(llm_name, str) or not llm_name.strip():
        raise ValueError("Model name must be a non-empty string.")

    log_root = os.path.realpath(agent_log_root(agent_name))
    model_root = os.path.realpath(os.path.join(log_root, llm_name))
    try:
        model_is_contained = (
            model_root != log_root
            and os.path.commonpath((log_root, model_root)) == log_root
        )
    except ValueError:
        model_is_contained = False
    if not model_is_contained:
        raise ValueError(
            f"Refusing to use model output directory outside log root: {model_root}"
        )

    task_dir = os.path.join(
        model_root,
        task_log_directory_name(agent_name, task_id),
    )
    if agent_name == "m4" and os.path.isfile(os.path.join(task_dir, "m4_recovery.json")):
        raise ValueError("M4 task evidence is retained; use --resume/--continue or a fresh output directory")
    resolved_task_dir = os.path.realpath(task_dir)
    try:
        task_is_contained = (
            resolved_task_dir != model_root
            and os.path.commonpath((model_root, resolved_task_dir)) == model_root
        )
    except ValueError:
        task_is_contained = False
    if not task_is_contained:
        raise ValueError(
            f"Refusing to delete task directory outside model output root: "
            f"{resolved_task_dir}"
        )

    if not os.path.lexists(task_dir):
        return False
    if os.path.islink(task_dir):
        raise ValueError(f"Refusing to delete symbolic-link task directory: {task_dir}")
    if not os.path.isdir(task_dir):
        raise NotADirectoryError(
            f"Task output path exists but is not a directory: {task_dir}"
        )

    shutil.rmtree(task_dir)
    return True


def _task_payload(dataset, current_id):
    for item in dataset:
        if item["TaskId"] == current_id:
            return item, item["TaskId"], item["Instruction"], item["Difficulty"]
    raise ValueError(f"TaskId {current_id} is not present in the evaluation dataset.")

def _task_exception_result(exc, phase):
    detail = re.sub(r"\s+", " ", str(exc)).strip()
    return (
        "status: error\n"
        f"error_kind: {phase}\n"
        f"exception_type: {type(exc).__name__}\n"
        f"exception: {detail}\n"
        "llm_time: 0.0s"
    )


def _append_wmx3_timing_summary(prepared, codereturn):
    """Append per-task FIFO/interaction totals without mixing the two clocks."""
    attempts = prepared.result["wmx3_attempts"]
    # Accept wrapped WMX3 results as well as direct attempt records for
    # wmx3_run fields directly on the attempt. Accept both persisted schemas.
    run_results = []
    for attempt in attempts:
        if not isinstance(attempt, dict):
            continue
        nested_result = attempt.get("result")
        run_results.append(
            nested_result if isinstance(nested_result, dict) else attempt
        )
    timings = [
        run_result.get("timing") or {}
        for run_result in run_results
    ]
    queue_seconds = sum(
        float(timing.get("queue_wait_seconds") or 0.0)
        for timing in timings
    )
    interaction_seconds = sum(
        float(timing.get("interaction_seconds") or 0.0)
        for timing in timings
    )
    receiver_seconds = sum(
        float((timing.get("receiver") or {}).get("receiver_total_seconds") or 0.0)
        for timing in timings
    )
    return (
        f"{str(codereturn).rstrip()}\n"
        f"wmx3_attempt_count: {len(timings)}\n"
        f"wmx3_queue_time: {queue_seconds:.6f}s\n"
        f"wmx3_interaction_time: {interaction_seconds:.6f}s\n"
        f"wmx3_receiver_time: {receiver_seconds:.6f}s"
    )


def validate_task_workers(agent, agent_name, workers):
    hook = getattr(agent, "requires_serial_task_execution", None)
    if workers > 1 and callable(hook) and hook():
        raise ValueError(
            f"Agent {agent_name} requires serial execution under its current memory protocol; "
            "use --workers 1. See the method documentation for supported execution modes."
        )


def iter_agent_task_results(
    agent,
    agent_name,
    llm_name,
    dataset,
    selected_task_ids,
    workers=1,
    resume_partial=False,
    continue_failed=False,
):
    """Run full task lifecycles concurrently while gating each WMX3 interaction."""
    validate_task_workers(agent, agent_name, workers)
    prepare_task = getattr(agent, "prepare_task", None)
    execute_prepared_task = getattr(agent, "execute_prepared_task", None)
    execute_prepared_eval_task = getattr(
        agent,
        "execute_prepared_eval_task",
        None,
    )
    if not callable(execute_prepared_task) and callable(
        execute_prepared_eval_task
    ):

        def execute_prepared_task(prepared):
            result, codereturn = execute_prepared_eval_task(prepared)
            llm_seconds = float(
                (result.get("timing") or {}).get("llm_total") or 0.0
            )
            return f"{str(codereturn).rstrip()}\nllm_time: {llm_seconds:.3f}s"

    if not callable(prepare_task) or not callable(execute_prepared_task):
        raise ValueError(
            f"Agent {agent_name} does not support the evaluation pipeline. "
            "The agent must expose prepare_task and execute_prepared_task."
        )

    tqdm.write(
        f"[Pipeline] Agent={agent_name.upper()} | Model={llm_name} | "
        f"Concurrent task workers={workers} | WMX3 concurrency=1 | "
        "WMX3 queue=FIFO | Failure retrieval/correction runs outside the device lock",
        file=sys.stderr,
    )
    task_iterator = iter(selected_task_ids)

    with serialized_wmx3_execution(), ThreadPoolExecutor(
        max_workers=workers,
        thread_name_prefix=f"{agent_name}-task",
    ) as executor:
        pending = {}
        submission_sequence = 0

        def run_task_pipeline(
            current_id,
            task_id,
            instruction,
            difficulty,
            resume_this_task,
            continue_this_task,
        ):
            try:
                if continue_this_task:
                    prepared = prepare_task(
                        task_id,
                        instruction,
                        difficulty,
                        continue_task=True,
                    )
                elif resume_this_task:
                    prepared = prepare_task(
                        task_id,
                        instruction,
                        difficulty,
                        resume_partial=True,
                    )
                else:
                    prepared = prepare_task(
                        task_id,
                        instruction,
                        difficulty,
                    )
            except Exception as exc:
                return _task_exception_result(exc, "parallel_preparation")

            report_progress(
                task_id,
                "task",
                "Preparation complete; this task will enter the WMX3 FIFO queue when needed",
                agent=agent_name,
                model=llm_name,
            )
            try:
                with wmx3_task_context(
                    task_id,
                    agent_name=agent_name,
                    model_name=llm_name,
                ):
                    codereturn = execute_prepared_task(prepared)
                return _append_wmx3_timing_summary(prepared, codereturn)
            except Exception as exc:
                return _task_exception_result(exc, "task_pipeline_execution")

        def submit_next():
            nonlocal submission_sequence
            try:
                current_id = next(task_iterator)
            except StopIteration:
                return False
            _, task_id, instruction, difficulty = _task_payload(dataset, current_id)
            resume_this_task = False
            continue_this_task = bool(continue_failed)
            if agent_name == "m4" and resume_partial:
                recovery_path = os.path.join(agent_log_root(agent_name), llm_name,
                    task_log_directory_name(agent_name, task_id), "m4_recovery.json")
                if os.path.isfile(recovery_path):
                    checker = getattr(agent, "can_continue_task", None)
                    if not callable(checker) or not checker(task_id, instruction, difficulty):
                        raise ValueError("M4 task has no validated recovery boundary; evidence retained")
                    continue_this_task = True
            removed_existing_directory = False
            if not resume_this_task and not continue_this_task:
                removed_existing_directory = reset_task_log_directory(
                    agent_name,
                    llm_name,
                    task_id,
                )
            if continue_this_task:
                report_progress(
                    task_id,
                    "task",
                    "Continuing the blocked Harness Session in place",
                    agent=agent_name,
                    model=llm_name,
                )
            elif resume_this_task:
                report_progress(
                    task_id,
                    "task",
                    "Resuming unfinished task from session_events.jsonl",
                    agent=agent_name,
                    model=llm_name,
                )
            elif removed_existing_directory:
                report_progress(
                    task_id,
                    "task",
                    "Existing task directory found and cleared before rerun",
                    agent=agent_name,
                    model=llm_name,
                )
            report_progress(
                task_id,
                "task",
                f"Submitted to the retrieval/LLM worker pool, Difficulty={difficulty}",
                agent=agent_name,
                model=llm_name,
            )
            future = executor.submit(
                run_task_pipeline,
                current_id,
                task_id,
                instruction,
                difficulty,
                resume_this_task,
                continue_this_task,
            )
            submission_sequence += 1
            pending[future] = (
                submission_sequence,
                current_id,
                task_id,
            )
            return True

        for _ in range(min(workers, len(selected_task_ids))):
            submit_next()

        while pending:
            completed, _ = wait(
                tuple(pending),
                return_when=FIRST_COMPLETED,
            )
            completed_in_submission_order = sorted(
                completed,
                key=lambda future: pending[future][0],
            )
            for future in completed_in_submission_order:
                _, current_id, _ = pending.pop(future)
                codereturn = future.result()
                # Let the caller publish the terminal state and advance its
                # progress bar before the replacement task announces itself.
                # Publish the terminal state before the replacement task
                # announces itself.
                yield current_id, codereturn
                submit_next()

def run(
    agent_names=None,
    model_names=None,
    start_id=None,
    end_id=None,
    dataset_path=None,
    sample_size=None,
    random_seed=None,
    resume=False,
    workers=1,
    llm_provider=LLM_PROVIDER_DEEPSEEK,
    continue_failed=False,
    max_steps=None,
    task_split_manifest=None,
    task_split=None,
    output_dir=None,
    model_config=None,
    difficulties=None,
    task_order="task-id",
):
    """Run evaluation, optionally storing artifacts under output_dir/AGENT/model."""
    with (
        local_vm_wmx3_receiver(),
        llm_connection.use_config(model_config),
        evaluation_output_directory(agent_names, output_dir),
    ):
        return _run(
            agent_names=agent_names,
            model_names=model_names,
            start_id=start_id,
            end_id=end_id,
            dataset_path=dataset_path,
            sample_size=sample_size,
            random_seed=random_seed,
            resume=resume,
            workers=workers,
            llm_provider=llm_provider,
            continue_failed=continue_failed,
            max_steps=max_steps,
            task_split_manifest=task_split_manifest,
            task_split=task_split,
            difficulties=difficulties,
            task_order=task_order,
        )


def _run(
    agent_names=None,
    model_names=None,
    start_id=None,
    end_id=None,
    dataset_path=None,
    sample_size=None,
    random_seed=None,
    resume=False,
    workers=1,
    llm_provider=LLM_PROVIDER_DEEPSEEK,
    continue_failed=False,
    max_steps=None,
    task_split_manifest=None,
    task_split=None,
    difficulties=None,
    task_order="task-id",
):
    if not agent_names:
        raise ValueError(
            "At least one agent must be selected. Use --agent with a registered Agent or all."
        )
    if workers < 1:
        raise ValueError("--workers must be >= 1.")
    if task_order not in ("task-id", "difficulty"):
        raise ValueError("--task-order must be task-id or difficulty.")
    if continue_failed:
        if resume:
            raise ValueError("--continue and --resume cannot be used together.")
        if not agent_names or any(name not in HARNESS_CONTINUATION_AGENTS for name in agent_names):
            raise ValueError(
                "--continue is supported only with registered Harness agents (m2, m4)."
            )
    if max_steps is not None:
        if (
            isinstance(max_steps, bool)
            or not isinstance(max_steps, int)
            or max_steps < 1
        ):
            raise ValueError("--max-steps must be an integer >= 1.")
        if not agent_names or any(name not in HARNESS_AGENT_NAMES for name in agent_names):
            raise ValueError(
                "--max-steps is supported only with registered Harness agents (m2, m3, m4)."
            )
    selected_llm_provider = normalize_eval_llm_provider(llm_provider)
    difficulties = normalize_difficulties(difficulties)

    # Load the numbered per-task JSON files from the configured dataset directory.
    dataset_dir = resolve_dataset_dir(dataset_path)
    dataset = load_dataset(dataset_dir)
    start_id, end_id = resolve_task_range(dataset, start_id=start_id, end_id=end_id)
    range_task_ids = select_dataset_task_ids(dataset, start_id, end_id, difficulties)
    split_info = None
    if task_split_manifest is not None:
        split_info = load_task_split_manifest(task_split_manifest, dataset, task_split or "test")
        split_ids = set(split_info["task_ids"])
        range_task_ids = [task_id for task_id in range_task_ids if task_id in split_ids]
    elif task_split is not None:
        raise ValueError("--task-split requires --task-split-manifest.")
    if not range_task_ids:
        raise ValueError("No tasks match the TaskId range, difficulty filter, and task split.")
    print(
        f"[Selection] Dataset={dataset_dir} | Difficulties={difficulties or [1, 2, 3]} | "
        f"Eligible tasks={len(range_task_ids)} | Task IDs={range_task_ids}",
        flush=True,
    )

    # Draw once per comparison, so fresh Harness runs sample the same task IDs.
    if random_seed is None and sample_size and sample_size > 0:
        random_seed = random.SystemRandom().randrange(2**32)
    if random_seed is not None:
        print(f"[Sampling] Shared seed={random_seed}", flush=True)
    
    selected_model_names = model_names or [None]
    for agent_name in agent_names:
        for selected_model_name in selected_model_names:
            configure_agent_logging(agent_name)
            print(
                f"[Output] Agent={agent_name.upper()} | Root={agent_log_root(agent_name)}",
                flush=True,
            )
            agent = load_agent(
                agent_name,
                selected_model_name,
                selected_llm_provider,
            )
            if agent_name in HARNESS_AGENT_NAMES:
                configure_max_steps = getattr(agent, "configure_max_steps", None)
                if not callable(configure_max_steps):
                    raise ValueError(
                        f"Agent {agent_name} does not expose a maximum-Step configuration hook."
                    )
                configure_max_steps(max_steps)
            configure_task_split = getattr(agent, "configure_task_split", None)
            if callable(configure_task_split):
                configure_task_split(split_info["selection"] if split_info else None)
            configure_split_identity = getattr(agent, "configure_task_split_identity", None)
            if callable(configure_split_identity):
                configure_split_identity(split_info)
            candidate_task_ids = list(range_task_ids)
            base_llm_name = agent.llm_name
            llm_name = base_llm_name
            requested_resume = bool(resume)
            requested_continue = bool(continue_failed)
            effective_resume = requested_resume
            experiment_state = initialize_agent_experiment(
                agent,
                agent_name,
                llm_name,
                effective_resume,
            )
            experiment_output_state = experiment_record_for_output(
                agent_name,
                experiment_state,
            )
            if experiment_state.get("status") != "unsupported":
                experiment_path = experiment_output_state.get(
                    "experiment_memory_path"
                ) or (
                    experiment_output_state.get("experiment_manifest") or {}
                ).get("manifest_path", "n/a")
                print(
                    f"[Experiment Init] Agent={agent_name.upper()} | "
                    f"Model={llm_name} | "
                    f"State={experiment_output_state.get('status')} | "
                    f"Mode={experiment_output_state.get('mode', 'n/a')} | "
                    f"Path={experiment_path}",
                    flush=True,
                )
            effective_workers = workers

            skipped_task_ids = []
            skipped_noncontinuable_ids = []
            pending_task_ids = candidate_task_ids
            if requested_continue:
                continuation_checker = getattr(agent, "can_continue_task", None)
                if (
                    not getattr(agent, "supports_failed_continuation", False)
                    or not callable(continuation_checker)
                ):
                    raise ValueError(
                        f"Agent {agent_name} does not expose failed-task continuation."
                    )
                pending_task_ids = []
                for current_id in candidate_task_ids:
                    _, task_id, instruction, difficulty = _task_payload(
                        dataset,
                        current_id,
                    )
                    if agent_name == "m4" and continuation_checker(task_id, instruction, difficulty):
                        pending_task_ids.append(current_id)
                    elif task_has_success_result(agent_name, llm_name, task_id):
                        skipped_task_ids.append(current_id)
                    elif continuation_checker(task_id, instruction, difficulty):
                        pending_task_ids.append(current_id)
                    else:
                        skipped_noncontinuable_ids.append(current_id)
            elif effective_resume:
                skipped_task_ids = [
                    current_id
                    for current_id in candidate_task_ids
                    if task_has_final_result(
                        agent_name,
                        llm_name,
                        current_id,
                    )
                ]
                skipped_id_set = set(skipped_task_ids)
                pending_task_ids = [
                    current_id
                    for current_id in candidate_task_ids
                    if current_id not in skipped_id_set
                ]

            if (effective_resume or requested_continue) and not pending_task_ids:
                finalize_agent_experiment(agent, agent_name, llm_name)
                print(
                    f"[{'Continue' if requested_continue else 'Resume'}] "
                    f"Agent={agent_name.upper()} | Model={llm_name} | "
                    f"Range tasks={len(candidate_task_ids)} | "
                    f"Successful skipped={len(skipped_task_ids)} | "
                    f"Not continuable={len(skipped_noncontinuable_ids)} | "
                    "No pending tasks.",
                    flush=True,
                )
                continue

            selected_task_ids = (
                list(pending_task_ids)
                if split_info is not None
                else sample_task_ids(
                    pending_task_ids,
                    sample_size=sample_size,
                    random_seed=random_seed,
                )
            )
            selected_task_ids = order_task_ids(dataset, selected_task_ids, task_order)
            print(
                f"[Task Order] Order={task_order} | Task IDs={selected_task_ids}",
                flush=True,
            )
            if effective_resume:
                print(
                    f"[Resume] Agent={agent_name.upper()} | Model={llm_name} | "
                    f"Range tasks={len(candidate_task_ids)} | Completed skipped={len(skipped_task_ids)} | "
                    f"Pending={len(pending_task_ids)} | Selected this run={len(selected_task_ids)}",
                    flush=True,
                )
            elif requested_continue:
                print(
                    f"[Continue] Agent={agent_name.upper()} | Model={llm_name} | "
                    f"Range tasks={len(candidate_task_ids)} | "
                    f"Successful skipped={len(skipped_task_ids)} | "
                    f"Not continuable={len(skipped_noncontinuable_ids)} | "
                    f"Blocked pending={len(pending_task_ids)} | "
                    f"Selected this run={len(selected_task_ids)}",
                    flush=True,
                )

            # Initialize counters for tracking statistics
            total_correct = 0
            total_error = 0
            diff1_correct = 0
            diff1_error = 0
            diff2_correct = 0
            diff2_error = 0
            diff3_correct = 0
            diff3_error = 0
            error_ids = []  # List to store IDs of tasks with errors
            llm_times = []  # List to store LLM execution times
            wmx3_queue_times = []
            wmx3_interaction_times = []
            wmx3_receiver_times = []
            semantic_counts = {key: 0 for key in ("pass", "fail", "inconclusive", "incomplete", "execution_gated", "not_reviewed")}
            semantic_calls = 0
            semantic_tokens = 0
            task_results = iter_agent_task_results(
                agent,
                agent_name,
                llm_name,
                dataset,
                selected_task_ids,
                workers=effective_workers,
                resume_partial=agent_name == "m4" and effective_resume,
                continue_failed=requested_continue,
            )
            # Tasks can finish out of order; each real WMX3 interaction remains
            # FIFO/serial. Update explicitly after result processing so a task's
            # terminal message and the completion counter stay in sync.
            progress_bar = tqdm(
                total=len(selected_task_ids),
                desc=f"Completed Tasks ({llm_name})",
                unit="task",
                dynamic_ncols=True,
            )
            with progress_bar:
                for current_id, codereturn in task_results:
                    _, task_id, _, difficulty = _task_payload(dataset, current_id)
                    # Extract llm_time from codereturn (between "llm_time:" and "s")
                    time_match = re.search(r'llm_time: (\d+\.?\d*)s', codereturn)
                    llm_time = float(time_match.group(1)) if time_match else 0.0
                    llm_times.append(llm_time)
                    queue_time_match = re.search(
                        r"wmx3_queue_time: (\d+\.?\d*)s",
                        codereturn,
                    )
                    interaction_time_match = re.search(
                        r"wmx3_interaction_time: (\d+\.?\d*)s",
                        codereturn,
                    )
                    receiver_time_match = re.search(
                        r"wmx3_receiver_time: (\d+\.?\d*)s",
                        codereturn,
                    )
                    wmx3_queue_time = (
                        float(queue_time_match.group(1))
                        if queue_time_match
                        else 0.0
                    )
                    wmx3_interaction_time = (
                        float(interaction_time_match.group(1))
                        if interaction_time_match
                        else 0.0
                    )
                    wmx3_receiver_time = (
                        float(receiver_time_match.group(1))
                        if receiver_time_match
                        else 0.0
                    )
                    wmx3_queue_times.append(wmx3_queue_time)
                    wmx3_interaction_times.append(wmx3_interaction_time)
                    wmx3_receiver_times.append(wmx3_receiver_time)

                    # Check if codereturn contains error indicators
                    if has_execution_error(agent, codereturn):
                        total_error += 1
                        error_ids.append(current_id)  # Record the ID of the erroneous task
                        # Update difficulty-specific error count
                        if difficulty == 1:
                            diff1_error += 1
                        elif difficulty == 2:
                            diff2_error += 1
                        elif difficulty == 3:
                            diff3_error += 1
                        task_status = "Error"
                        report_progress(
                            task_id,
                            "error",
                            "The execution result contains an error",
                            agent=agent_name,
                            model=llm_name,
                        )
                    else:
                        total_correct += 1
                        # Update difficulty-specific correct count
                        if difficulty == 1:
                            diff1_correct += 1
                        elif difficulty == 2:
                            diff2_correct += 1
                        elif difficulty == 3:
                            diff3_correct += 1
                        task_status = "ExecutionSucceeded" if agent_name in HARNESS_AGENT_NAMES else "Correct"
                        report_progress(
                            task_id,
                            "done",
                            "Execution completed successfully",
                            agent=agent_name,
                            model=llm_name,
                        )

                    # Persist the result before declaring this task complete on
                    # the aggregate progress bar.
                    semantic_text = ""
                    if agent_name in HARNESS_AGENT_NAMES:
                        semantic = semantic_task_summary(agent_name, llm_name, task_id)
                        label = semantic["status"]
                        semantic_counts[label] = semantic_counts.get(label, 0) + 1
                        semantic_calls += semantic["calls"]
                        semantic_tokens += semantic["tokens"]
                        semantic_text = (f", Semantic Status: {label}, "
                                         f"Review Calls: {semantic['calls']}, Review Tokens: {semantic['tokens']}")
                    append_eval_log(
                        agent_name,
                        llm_name,
                        (
                            f"Task ID: {current_id}, Status: {task_status}, "
                            f"Difficulty: {difficulty}, LLM Time: {llm_time:.2f}s, "
                            f"WMX3 Queue Time: {wmx3_queue_time:.2f}s, "
                            f"WMX3 Interaction Time: {wmx3_interaction_time:.2f}s, "
                            f"WMX3 Receiver Time: {wmx3_receiver_time:.2f}s{semantic_text}\n"
                        ),
                    )
                    progress_bar.update(1)

            # After the loop, calculate statistics for overall and difficulty-specific performance
            total_tasks = total_correct + total_error
            total_accuracy = total_correct / total_tasks * 100 if total_tasks > 0 else 0
            total_error_rate = total_error / total_tasks * 100 if total_tasks > 0 else 0
            
            diff1_tasks = diff1_correct + diff1_error
            diff1_accuracy = diff1_correct / diff1_tasks * 100 if diff1_tasks > 0 else 0
            diff1_error_rate = diff1_error / diff1_tasks * 100 if diff1_tasks > 0 else 0
            
            diff2_tasks = diff2_correct + diff2_error
            diff2_accuracy = diff2_correct / diff2_tasks * 100 if diff2_tasks > 0 else 0
            diff2_error_rate = diff2_error / diff2_tasks * 100 if diff2_tasks > 0 else 0
            
            diff3_tasks = diff3_correct + diff3_error
            diff3_accuracy = diff3_correct / diff3_tasks * 100 if diff3_tasks > 0 else 0
            diff3_error_rate = diff3_error / diff3_tasks * 100 if diff3_tasks > 0 else 0
            
            # Calculate average LLM time
            average_llm_time = sum(llm_times) / len(llm_times) if llm_times else 0.0
            total_wmx3_queue_time = sum(wmx3_queue_times)
            total_wmx3_interaction_time = sum(wmx3_interaction_times)
            total_wmx3_receiver_time = sum(wmx3_receiver_times)
            average_wmx3_queue_time = (
                total_wmx3_queue_time / len(wmx3_queue_times)
                if wmx3_queue_times
                else 0.0
            )
            average_wmx3_interaction_time = (
                total_wmx3_interaction_time / len(wmx3_interaction_times)
                if wmx3_interaction_times
                else 0.0
            )
            
            # Prepare log content with statistics, error IDs, and average LLM time
            log_content = f"""
Evaluation Statistics:
Resume Requested: {requested_resume}
Resume Enabled: {effective_resume}
Continue Requested: {requested_continue}
Max Steps Override: {max_steps}
Dataset Directory: {dataset_dir}
Difficulty Filter: {difficulties or [1, 2, 3]}
Task Order: {task_order}
Concurrent Task Workers: {effective_workers}
WMX3 Workers: 1
Skipped Completed Tasks: {len(skipped_task_ids)}
Skipped Task IDs: {skipped_task_ids}
Skipped Noncontinuable Tasks: {len(skipped_noncontinuable_ids)}
Skipped Noncontinuable Task IDs: {skipped_noncontinuable_ids}
Selected Task IDs: {selected_task_ids}
Total Tasks: {total_tasks}
Total Execution Successes: {total_correct}
Total Errors: {total_error}
Execution Success Rate: {total_accuracy:.2f}%
Overall Error Rate: {total_error_rate:.2f}%
Error Task IDs: {error_ids}
Average LLM Time: {average_llm_time:.2f}s
Total WMX3 Queue Time: {total_wmx3_queue_time:.2f}s
Average WMX3 Queue Time Per Task: {average_wmx3_queue_time:.2f}s
Total WMX3 Interaction Time: {total_wmx3_interaction_time:.2f}s
Average WMX3 Interaction Time Per Task: {average_wmx3_interaction_time:.2f}s
Total WMX3 Receiver Time: {total_wmx3_receiver_time:.2f}s

Difficulty 1:
  Correct: {diff1_correct}
  Errors: {diff1_error}
  Accuracy: {diff1_accuracy:.2f}%
  Error Rate: {diff1_error_rate:.2f}%

Difficulty 2:
  Correct: {diff2_correct}
  Errors: {diff2_error}
  Accuracy: {diff2_accuracy:.2f}%
  Error Rate: {diff2_error_rate:.2f}%

Difficulty 3:
  Correct: {diff3_correct}
  Errors: {diff3_error}
  Accuracy: {diff3_accuracy:.2f}%
  Error Rate: {diff3_error_rate:.2f}%
"""
            if agent_name in HARNESS_AGENT_NAMES:
                default_review_owner = "M4" if agent_name == "m4" else "M2"
                review_owner = getattr(agent, "semantic_review_owner", default_review_owner)
                review_integration = importlib.import_module(
                    f"experiment.{review_owner}.implementation.mccoder.src.semantic_review.integration")
                semantic_summary = {"method_version": review_integration.METHOD_VERSION,
                                    "review_owner": review_owner,
                                    "task_count": total_tasks, "verdict_counts": semantic_counts,
                                    "review_model_calls": semantic_calls,
                                    "review_reported_total_tokens": semantic_tokens,
                                    "execution_successes": total_correct,
                                    "legacy_accuracy_fields_measure": "process execution only"}
                if agent_name == "m4":
                    semantic_summary["retrieval_policy"] = "experience_first"
                    semantic_summary["experiment_method_version"] = getattr(agent, "EXPERIMENT_METHOD_VERSION", "m4-experience-first-v4-20261110")
                if agent_name == "m3":
                    semantic_summary["retrieval_policy"] = "reasoningbank_source_query_cosine_top1"
                    semantic_summary["experiment_method_version"] = getattr(agent, "EXPERIMENT_METHOD_VERSION", "m3-reasoningbank-wmx3-v2-matts-20261110")
                log_content += ("\nIndependent Semantic Acceptance:\n"
                                + json.dumps(semantic_summary, ensure_ascii=False, indent=2) + "\n")
                model_root = os.path.join(agent_log_root(agent_name), llm_name)
                os.makedirs(model_root, exist_ok=True)
                with open(os.path.join(model_root, "semantic_review_totals.json"), "w", encoding="utf-8") as handle:
                    json.dump(semantic_summary, handle, ensure_ascii=False, indent=2)
                    handle.write("\n")
            
            # Append the final statistics to the log file only after all tasks are completed
            append_eval_log(agent_name, llm_name, log_content)
            experiment_final_state = finalize_agent_experiment(
                agent,
                agent_name,
                llm_name,
            )
            if experiment_final_state.get("status") != "unsupported":
                append_eval_log(
                    agent_name,
                    llm_name,
                    (
                        "Experiment State:\n"
                        + json.dumps(
                            experiment_record_for_output(
                                agent_name,
                                experiment_final_state,
                            ),
                            ensure_ascii=False,
                            indent=2,
                        )
                        + "\n"
                    ),
                )


# When running as a standalone script
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run the registered MCCoder evaluations with definitions under experiment/."
    )
    parser.add_argument(
        "--agent",
        required=True,
        help=(
            "Agent to run: " + ", ".join(AGENT_REGISTRY) + ", all (M1, M2, M3, M4), or a comma-separated list. M2 includes independent semantic review. "
            "This option is required."
        ),
    )
    parser.add_argument(
        "--model-name",
        default=None,
        help=(
            "Exact remote model ID, comma-separated IDs, or all configured models for the provider. "
            "Compatible model IDs preserve case and slashes. Default: provider default_model."
        ),
    )
    parser.add_argument(
        "--llm-provider",
        default=LLM_PROVIDER_DEEPSEEK,
        help=(
            "Provider from experiment.shared.userlib.llm_registry (deepseek, "
            "openai-compatible, or a custom --model-config route). "
            "Default: deepseek."
        ),
    )
    parser.add_argument(
        "--start-id",
        type=int,
        default=None,
        help="Inclusive lower bound on original TaskId. Default: minimum dataset TaskId. Missing IDs are skipped.",
    )
    parser.add_argument(
        "--end-id",
        type=int,
        default=None,
        help="Inclusive upper bound on original TaskId. Default: maximum dataset TaskId.",
    )
    parser.add_argument(
        "--dataset-path",
        default=None,
        help=(
            "Path to the directory containing numbered task JSON files such as "
            "1_Task.json. Relative paths are resolved from eval_test.py. "
            f"Default: {DEFAULT_DATASET_DIR}."
        ),
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help=(
            "Output root for generated programs, logs, reports, and resume state. "
            "Files are grouped as OUTPUT_DIR/AGENT/model/task<ID>, with the summary "
            "log in the model directory. Relative paths are resolved from eval_test.py. "
            "Default: run_results/<method>/. "
            "Use the same output directory when resuming or continuing a run."
        ),
    )
    parser.add_argument(
        "--sample-size",
        type=int,
        default=5,
        help="Randomly sample after TaskId/difficulty filtering (a task split keeps its existing no-sampling behavior). Use 0 for all eligible tasks. Default: 5.",
    )
    parser.add_argument(
        "--difficulties",
        type=int,
        nargs="+",
        choices=(1, 2, 3),
        default=None,
        help="Difficulty levels to include: 1=easy, 2=medium, 3=hard. Example: --difficulties 1 2. Default: all.",
    )
    parser.add_argument(
        "--task-order",
        choices=("task-id", "difficulty"),
        default="task-id",
        help=(
            "Execution submission order after filtering, resume and sampling: "
            "task-id (default), or difficulty (easy to hard, then ascending TaskId). "
            "Use --workers 1 to finish each task before starting the next."
        ),
    )
    parser.add_argument(
        "--task-split-manifest",
        default=None,
        help=(
            "Optional immutable train/test split manifest. Its dataset SHA must "
            "match this run."
        ),
    )
    parser.add_argument(
        "--task-split",
        choices=("train", "test", "all"),
        default=None,
        help=(
            "Partition selected from --task-split-manifest. Defaults to test."
        ),
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed for reproducible task sampling. Default: random.",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help=(
            "Resume an interrupted evaluation by skipping tasks that already contain "
            "result_final_success.txt or result_final_failed.txt for the selected "
            "agent/model. M4 continues validated checkpoints without resetting budgets. "
            "Other unfinished directories restart unless --continue is used with M2."
        ),
    )
    parser.add_argument(
        "--continue",
        dest="continue_failed",
        action="store_true",
        help=(
            "M2/M4: continue eligible persisted Sessions. M4 requires the original "
            "task budget and memory snapshot. Completed tasks are reused, other tasks are left "
            "untouched, and the configured Harness Step limit is treated as a cumulative "
            "Session total. Cannot be combined with --resume."
        ),
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=None,
        help=(
            "M2/M3/M4: override the cumulative generation model-Step limit for this run. "
            "For --continue, this is the cumulative Session Step target."
        ),
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help=(
            "Number of concurrent full-task threads. Retrieval, LLM generation, "
            "and failure correction run independently in those threads; every "
            "real WMX3 interaction is FIFO-serialized and queue time is excluded "
            "from its interaction timer. Default: 1."
        ),
    )
    parser.add_argument(
        "--model-config",
        default=None,
        help=(
            "Optional provider JSON override; defaults are centralized in "
            "experiment/shared/userlib/llm_registry.py."
        ),
    )
    args = parser.parse_args()
    try:
        if args.model_config:
            os.environ[llm_registry.CONFIG_ENV] = resolve_repo_relative_path(args.model_config)
        agent_names = parse_agent_names(args.agent)
        model_names = parse_model_names(args.model_name, args.llm_provider)
        run(
            agent_names,
            model_names,
            start_id=args.start_id,
            end_id=args.end_id,
            dataset_path=args.dataset_path,
            output_dir=args.output_dir,
            sample_size=args.sample_size,
            random_seed=args.seed,
            resume=args.resume,
            continue_failed=args.continue_failed,
            max_steps=args.max_steps,
            workers=args.workers,
            llm_provider=args.llm_provider,
            task_split_manifest=args.task_split_manifest,
            task_split=args.task_split,
            difficulties=args.difficulties,
            task_order=args.task_order,
        )
    except (ValueError, FileNotFoundError) as exc:
        parser.error(str(exc))
