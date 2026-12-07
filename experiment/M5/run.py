"""Run the M5 development study. Preview a stage without API or VM calls by default."""
from __future__ import annotations

import argparse
import fcntl
import json
from dataclasses import replace
from pathlib import Path
from time import perf_counter

from experiment.M3.implementation.mccoder.src.prompting import infrastructure_error
from experiment.M4 import collect_trajectories
from experiment.M4.collect_trajectories import (
    atomic_json as atomic_write, collection_lock, collection_plan, create_collection_memory,
)
from experiment.M4.implementation.mccoder.src.distilled_graph import shared_identity
from experiment.M4.implementation.mccoder.src.graph_memory import GraphReader, file_hash
from experiment.M4.implementation.mccoder.src.m4_experiment import M4Experiment
from experiment.M4.implementation.mccoder.src.task_code import extract_task_sections
from experiment.M4.implementation.mccoder.base_m2.m2_experiment import _runtime_fingerprint
from experiment.shared.userlib import eval_wmx3_pipeline, llm_connection
from experiment.shared.userlib.embedding_api import DEFAULT_REMOTE_MODEL
from experiment.shared.userlib.vm_keepawake import keep_vm_awake
from experiment.shared.userlib.wmx3_local_vm import probe_vm_connection, resolve_vm_endpoint

ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / "datasets/M5_Development"
ORDER_FILE = DATASET / "run_order.txt"
ROUTE = Path(__file__).with_name("model_routes.json")
PROVIDER = "openai-compatible"
SOURCE_MODEL = "deepseek-v4.1-flash"
MAX_STEPS = 24
PROTOCOL = "m5_cross_model_memory_v1"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_cascade(path):
    tiers = read(path).get("cascade")
    if not isinstance(tiers, list) or len(tiers) < 2:
        raise ValueError("M5 cascade requires at least two tiers in the model config")
    for tier in tiers:
        if (not isinstance(tier, dict) or set(tier) != {"model", "max_steps"}
                or not isinstance(tier["model"], str)
                or type(tier["max_steps"]) is not int or tier["max_steps"] < 1):
            raise ValueError("Each M5 cascade tier needs a model ID and a positive step budget")
    model_names = [llm_connection.model_name(tier["model"], PROVIDER) for tier in tiers]
    if len(set(model_names)) != len(model_names):
        raise ValueError("M5 cascade models must be distinct")
    if sum(tier["max_steps"] for tier in tiers) > MAX_STEPS:
        raise ValueError(f"M5 cascade allows at most {MAX_STEPS} coding steps across all tiers")
    return [{**tier, "model": model} for tier, model in zip(tiers, model_names)]


def make_spec():
    from evaluation_core import load_agent

    spec = load_agent("m4", SOURCE_MODEL, PROVIDER).SPEC
    return replace(spec, agent_name="m5", experiment_label="M5", extra_fingerprint_paths=(*spec.extra_fingerprint_paths,
                       Path(__file__), Path(collect_trajectories.__file__)))


def schedule(source, probes, continuation):
    comparison = []
    for index, number in enumerate(probes):
        arms = ("inherited", "empty") if index % 2 == 0 else ("empty", "inherited")
        comparison.extend({"arm": arm, "task_id": number} for arm in arms)
    return {"source": [{"arm": "source", "task_id": number} for number in source],
            "comparison": comparison,
            "continuation": [{"arm": "online", "task_id": number} for number in continuation]}


def prepare_plan(source_spec, study_plan=None):
    dataset = DATASET
    if study_plan is None:
        order = [int(item) for item in ORDER_FILE.read_text().strip().split(",")]
        if len(order) != 12 or len(set(order)) != 12:
            raise ValueError("M5 requires the frozen 12-task development order")
        source, probes, continuation = order[:5], order[5:10], order[10:12]
    else:
        dataset = study_plan.parent
        stages = read(study_plan)
        fields = ("source", "comparison", "continuation")
        if (not isinstance(stages, dict) or set(stages) != set(fields)
                or any(not isinstance(stages[field], list) for field in fields)
                or not stages["source"] or not stages["comparison"]):
            raise ValueError("Study plan requires source, comparison and continuation task lists; "
                             "source and comparison must be nonempty")
        source, probes, continuation = (stages[field] for field in fields)
    # collection_plan validates the dataset hash and disjoint task IDs before any solver calls.
    plan = collection_plan(source_spec, dataset, dataset / "split_manifest.json",
                           task_ids=[*source, *probes, *continuation], max_steps=MAX_STEPS)
    plan["m5_schedule"] = schedule(source, probes, continuation)
    return plan


class M5Experiment(M4Experiment):
    def __init__(self, spec, *, arm, initial, fixed_spec, **kwargs):
        self.arm = arm
        self.initial = initial
        super().__init__(spec, collection_memory=initial if arm == "source" else None,
                         review_spec=fixed_spec, learning_spec=fixed_spec, **kwargs)
        if arm == "empty":
            self._empty_memory = initial

    def memory_mode(self):
        return "online" if self.arm in {"source", "online"} else "frozen"

    def _task_dir(self, task_id):
        return self.spec.default_output_dir / self.spec.llm_name / f"task{int(task_id)}"

    def graph_settings(self):
        settings = super().graph_settings()
        if self._online_store is None:
            settings.update(path=str(self.initial / "graph"), shared_m4_memory=str(self.initial),
                            vector_path=str(self.initial / "vector_database"))
        settings["allow_partial_training"] = True
        return settings

    def _save_and_return(self, prepared, response):
        failure = infrastructure_error(prepared.result)
        if failure:
            atomic_write(prepared.task_dir / "m5_infrastructure.json", {"error_kind": failure})
            raise RuntimeError(f"Task {prepared.task_id} encountered {failure}; inspect its recovery checkpoint")
        return super()._save_and_return(prepared, response)


def memory_identity(folder):
    with GraphReader(folder / "graph") as reader:
        _, _, index = shared_identity(folder)
        if reader.manifest["shared_distillation"] != index:
            raise ValueError("M5 graph, history and vectors do not represent one published revision")
        return {"graph_sha256": reader.manifest["snapshot_sha256"],
                "history_sha256": index["history_sha256"],
                "vector_manifest_sha256": index["vector_manifest_sha256"],
                "experience_count": index["record_count"]}


def source_snapshot(root, plan):
    progress = read(root / "source/progress.json")
    jobs = plan["m5_schedule"]["source"]
    if progress["status"] != "complete" or len(progress["rows"]) != len(jobs):
        raise ValueError("Complete the Flash source stage before running a target")
    validate_rows(root / "source", jobs, progress["rows"])
    receipt = read(root / "source/snapshot.json")
    if (receipt["seed"] != progress["rows"][-1]["after"]
            or receipt["task_ids"] != [job["task_id"] for job in jobs]):
        raise ValueError("Flash source receipt does not match the completed source journal")
    seed = root / "source" / receipt["relative_revision"]
    if not seed.resolve().is_relative_to((root / "source").resolve()):
        raise ValueError("Flash source revision is outside its stage directory")
    if memory_identity(seed) != receipt["seed"]:
        raise ValueError("Flash source memory has changed")
    if not receipt["seed"]["experience_count"]:
        raise ValueError("Flash produced no approved experience; inspect source/ before comparing targets")
    return seed, receipt


def validate_rows(folder, jobs, rows):
    if [{key: row[key] for key in ("arm", "task_id")} for row in rows] != jobs[:len(rows)]:
        raise ValueError("M5 results are not a prefix of the planned task order")
    for row in rows:
        result = folder / row["result"]
        if not result.resolve().is_relative_to(folder.resolve()) or file_hash(result) != row["result_sha256"]:
            raise ValueError("A completed M5 task result changed or moved")


def cascade_handoff(folder, row):
    result_path = folder / row["result"]
    result = read(result_path)
    run = result.get("wmx3_run") or {}
    attempts = result.get("wmx3_attempts") or []
    last_attempt = attempts[-1] if attempts else {}
    verdict = result.get("semantic_validation") or last_attempt.get("semantic_review") or {}
    handoff = {"previous_model": row["arm"], "submissions": row["submissions"],
               "failure": run.get("error_kind") or row["acceptance"].get("status") or "no_passing_submission"}
    diagnostics = {phase: str((run.get(phase) or {}).get("stderr") or "")[-1800:]
                   for phase in ("build", "run")}
    handoff.update(diagnostics={phase: value for phase, value in diagnostics.items() if value},
                   semantic_reason=str(verdict.get("reason") or "")[:1800])
    program = result_path.with_name("Program.cpp")
    if (attempts and program.is_file() and program.stat().st_size <= 64_000
            and file_hash(program) == last_attempt["code_sha256"]):
        try:
            sections = extract_task_sections(program.read_text(encoding="utf-8-sig"))
        except (UnicodeDecodeError, ValueError):
            sections = None
        if sections and len(json.dumps(sections, ensure_ascii=False).encode("utf-8")) <= 10_000:
            handoff["submitted_task_sections"] = sections
    return handoff


def run_stage(folder, jobs, tasks, actors, stage_plan, *, send_code=None, check_vm=probe_vm_connection,
              cascade=False):
    """Commit one result at a time and reuse only the verified completed prefix."""
    folder.mkdir(parents=True, exist_ok=True)
    journal_file = folder / "progress.json"
    journal = read(journal_file) if journal_file.exists() else {"plan": stage_plan, "rows": [], "status": "ready"}
    if journal["plan"] != stage_plan:
        raise ValueError("M5 stage inputs changed; use a new batch or restore the recorded settings")
    rows = journal["rows"]
    validate_rows(folder, jobs, rows)
    stopped_early = cascade and rows and rows[-1]["task_passed"] is not False
    if journal["status"] == "complete" and len(rows) != len(jobs) and not stopped_early:
        raise ValueError("M5 completed stage is missing task results")
    journal.update(status="running", error=None)
    atomic_write(journal_file, journal)
    try:
        for job in jobs[len(rows):]:
            if cascade and rows and rows[-1]["task_passed"] is not False:
                break
            arm, number = job["arm"], job["task_id"]
            actor, item = actors[arm], tasks[number]
            task_dir = actor._task_dir(number)
            previous = [row for row in rows if row["arm"] == arm]
            before = previous[-1]["after"] if previous else stage_plan["initial_memory"][arm]
            if task_dir.exists():
                raise ValueError(f"{arm} task {number} has an unfinished run at {task_dir}; "
                                 "review that attempt or choose a fresh batch")
            if actor.memory_mode() == "online":
                store = actor._ensure_online_memory(number)
                prefix = [row["task_id"] for row in previous]
                if store.state["task_order"] != prefix:
                    raise ValueError("The online memory sequence differs from the M5 journal")
                if memory_identity(store.current) != before:
                    raise ValueError("The online snapshot differs from the previous M5 task")
            check_vm()
            print(json.dumps({"stage": folder.name, **job, "model": actor.spec.model_name}), flush=True)
            started = perf_counter()
            prepared = actor.prepare_task(number, item["instruction"], item["difficulty"],
                                          llm_provider=actor.spec.model_provider)
            if prepared.result["graph_memory"]["snapshot_sha256"] != before["graph_sha256"]:
                raise ValueError("The task did not start from its expected memory")
            if cascade and rows:
                handoff = cascade_handoff(folder, rows[-1])
                atomic_write(task_dir / "m5_cascade_handoff.json", handoff)
                prepared.task_prompt += (
                    "\n\nA previous model failed on this same task. Use the following diagnostics and any "
                    "submitted code as evidence when useful. The original task requirements still apply. "
                    "Recheck the implementation and submit your own candidate.\n"
                    + json.dumps(handoff, ensure_ascii=False))
            with eval_wmx3_pipeline.wmx3_task_context(number, agent_name="m5", model_name=actor.spec.model_name):
                result, _ = actor.execute_prepared_eval_task(prepared, send_code=send_code)
            status = result["online_memory"]["status"]
            valid = {"frozen_no_update"} if actor.memory_mode() == "frozen" else {"updated", "no_reusable_routes"}
            if status not in valid:
                raise RuntimeError(f"{arm} task {number} stopped with memory status {status}")
            after = memory_identity(actor._online_store.current if actor._online_store else actor.initial)
            if actor.memory_mode() == "frozen" and after != before:
                raise ValueError("M5 frozen memory changed during evaluation")
            report = read(task_dir / "execution_report.json")
            execution_ok = (result.get("wmx3_run") or {}).get("ok", False)
            acceptance = report.get("acceptance") or {}
            if cascade and not acceptance and result.get("wmx3_attempts"):
                acceptance = result["wmx3_attempts"][-1].get("acceptance") or {}
            passed = acceptance.get("passed") if execution_ok else False
            if cascade and execution_ok and acceptance.get("status") not in {"pass", "fail"}:
                passed = None
            path = task_dir / "m5_result.json"
            atomic_write(path, result)
            rows.append({**job, "before": before, "after": after, "learning_status": status,
                         "elapsed_seconds_this_invocation": round(perf_counter() - started, 3),
                         "execution_ok": execution_ok,
                         "acceptance": acceptance, "task_passed": passed,
                         "submissions": report.get("attempt_count", len(report.get("attempts", []))),
                         "solver_usage": result.get("session_metrics", {}),
                         "review_tokens": result.get("semantic_review", {}).get("review_reported_total_tokens"),
                         "learning_usage": result["online_memory"].get("update", {}).get("learning_reported_tokens"),
                         "experience_ids_read": result.get("graph_tools", {}).get("experience_first", {}).get("experience_ids_read", []),
                         "result": str(path.relative_to(folder)), "result_sha256": file_hash(path)})
            atomic_write(journal_file, journal)
    except BaseException as exc:
        journal.update(status="interrupted", error=type(exc).__name__)
        atomic_write(journal_file, journal)
        raise
    journal["status"] = "complete"
    atomic_write(journal_file, journal)
    return rows


def comparison_results(rows):
    pairs = {}
    for row in rows:
        pairs.setdefault(str(row["task_id"]), {})[row["arm"]] = row["task_passed"]
    counts = {"inherited_wins": 0, "empty_wins": 0, "ties": 0, "inconclusive": 0}
    for outcome in pairs.values():
        inherited, empty = outcome["inherited"], outcome["empty"]
        if inherited is None or empty is None:
            counts["inconclusive"] += 1
        elif inherited == empty:
            counts["ties"] += 1
        else:
            counts["inherited_wins" if inherited else "empty_wins"] += 1
    return {"pairs": pairs, **counts}


def run_cascade(folder, jobs, tasks, plan, fixed_spec, seed, receipt, tiers, routes):
    folder.mkdir(exist_ok=True)
    cascade_plan = {"stage": "cascade", "jobs": jobs, "tiers": tiers, "routes": routes,
                    "memory": receipt}
    plan_file = folder / "plan.json"
    if plan_file.is_file() and read(plan_file) != cascade_plan:
        raise ValueError("M5 cascade settings changed; the existing run is pinned to its original tiers")
    atomic_write(plan_file, cascade_plan)
    results = []
    for task in jobs:
        number = task["task_id"]
        task_folder = folder / f"task{number}"
        tier_jobs = [{"arm": tier["model"], "task_id": number} for tier in tiers]
        actors = {}
        for tier in tiers:
            model = tier["model"]
            actor = M5Experiment(replace(fixed_spec, model_name=model, default_output_dir=task_folder),
                                 arm="inherited", initial=seed, fixed_spec=fixed_spec)
            actor.configure_task_split("train")
            actor.configure_task_split_identity({"sha256": plan["split_sha256"]})
            actor.configure_max_steps(tier["max_steps"])
            actors[model] = actor
        task_plan = {**cascade_plan, "jobs": tier_jobs,
                     "initial_memory": {model: receipt["seed"] for model in actors}}
        rows = run_stage(task_folder, tier_jobs, tasks, actors, task_plan, cascade=True)
        last = rows[-1]
        results.append({"task_id": number, "task_passed": last["task_passed"],
                        "models_used": [row["arm"] for row in rows],
                        "coding_steps": sum(row["solver_usage"].get("main_model_calls", 0) for row in rows)})
    summary = {"stage": "cascade", "status": "complete", "output": str(folder), "tasks": results,
               "passed": sum(row["task_passed"] is True for row in results),
               "inconclusive": sum(row["task_passed"] is None for row in results),
               "attempts": sum(len(row["models_used"]) for row in results)}
    atomic_write(folder / "summary.json", summary)
    return summary


def execute(root, stage, plan, fixed_spec, target_spec, routes, *, tiers=None):
    from evaluation_core import local_vm_wmx3_receiver

    jobs = stage_jobs(plan, stage)
    base_plan = {"protocol": PROTOCOL, "source": plan, "fixed_model_route": routes["fixed"],
                 "runtime": _runtime_fingerprint(fixed_spec), "embedding_model": DEFAULT_REMOTE_MODEL,
                 "receiver": list(resolve_vm_endpoint())}
    base_file = root / "plan.json"
    if base_file.exists():
        if read(base_file) != base_plan:
            raise ValueError("M5 batch inputs changed; restore the recorded settings")
    elif stage == "source":
        if any(path.name != ".collection.lock" for path in root.iterdir()):
            raise ValueError("Choose an empty output directory for a new M5 batch")
        atomic_write(base_file, base_plan)
    else:
        raise ValueError("Run the Flash source stage before starting a target model")

    tasks = {task["task_id"]: task for task in plan["tasks"]}
    if stage == "cascade":
        seed, receipt = source_snapshot(root, plan)
        with local_vm_wmx3_receiver(), keep_vm_awake({}):
            return run_cascade(root / "cascade", jobs, tasks, plan, fixed_spec, seed, receipt, tiers, routes["cascade"])
    empty = root / "source/initial_memory"
    if stage == "source":
        folder = root / "source"
        if not empty.exists():
            source_ids = [job["task_id"] for job in jobs]
            source_plan = {**plan, "task_order": source_ids, "tasks": plan["tasks"][:len(source_ids)]}
            create_collection_memory(fixed_spec, source_plan, empty)
        spec, initial = fixed_spec, {"source": empty}
        stage_plan = {"protocol": PROTOCOL, "stage": stage, "jobs": jobs}
        receipt = None
    else:
        seed, receipt = source_snapshot(root, plan)
        spec = target_spec
        target = root / "targets" / spec.llm_name
        folder = target / stage
        initial = {"inherited": seed, "empty": empty} if stage == "comparison" else {"online": seed}
        stage_plan = {"protocol": PROTOCOL, "stage": stage, "target_route": routes["target"],
                      "source_receipt": receipt, "jobs": jobs}
        if stage == "continuation":
            paired = read(target / "comparison/progress.json")
            pair_jobs = plan["m5_schedule"]["comparison"]
            if (paired["status"] != "complete" or len(paired["rows"]) != len(pair_jobs)
                    or paired["plan"]["target_route"] != routes["target"]
                    or paired["plan"]["source_receipt"] != receipt):
                raise ValueError("Complete the frozen comparison for this target before online continuation")
            validate_rows(target / "comparison", pair_jobs, paired["rows"])
    stage_plan["initial_memory"] = {arm: memory_identity(memory) for arm, memory in initial.items()}
    if any(stage_plan["initial_memory"][arm]["experience_count"] for arm in ("source", "empty") if arm in initial):
        raise ValueError("M5's empty control must have zero approved experience records")
    actors = {}
    for arm, memory in initial.items():
        output = folder / arm if stage == "comparison" else folder
        actors[arm] = M5Experiment(replace(spec, default_output_dir=output), arm=arm,
                                  initial=memory, fixed_spec=fixed_spec)
        actors[arm].configure_task_split("train")
        actors[arm].configure_task_split_identity({"sha256": plan["split_sha256"]})
        actors[arm].configure_max_steps(MAX_STEPS)
    with local_vm_wmx3_receiver(), keep_vm_awake({}):
        rows = run_stage(folder, jobs, tasks, actors, stage_plan)
    summary = {"stage": stage, "status": "complete", "runs": len(rows), "output": str(folder)}
    if stage == "source":
        actor = actors["source"]
        store = actor._ensure_online_memory(jobs[0]["task_id"])
        identity = memory_identity(store.current)
        if identity != rows[-1]["after"]:
            raise ValueError("Flash current revision does not match its last committed result")
        atomic_write(folder / "snapshot.json", {"seed": identity,
            "relative_revision": str(store.current.relative_to(folder)),
            "task_ids": [job["task_id"] for job in jobs]})
        summary["approved_experiences"] = identity["experience_count"]
    elif stage == "comparison":
        summary.update(comparison_results(rows))
    else:
        summary["approved_experiences_before"] = rows[0]["before"]["experience_count"]
        summary["approved_experiences_after"] = rows[-1]["after"]["experience_count"]
    atomic_write(folder / "summary.json", summary)
    return summary


def stage_jobs(plan, stage):
    if stage == "cascade":
        return [{"arm": "cascade", "task_id": job["task_id"]} for job in plan["m5_schedule"]["comparison"]
                if job["arm"] == "inherited"]
    return plan["m5_schedule"][stage]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--stage", choices=("source", "comparison", "continuation", "cascade"), default="source")
    parser.add_argument("--target-model", default="deepseek-v4-pro", help="Exact model ID exposed by the API")
    parser.add_argument("--target-provider", choices=(PROVIDER,), help=argparse.SUPPRESS)
    parser.add_argument("--model-config", type=Path, default=ROUTE)
    parser.add_argument("--study-plan", type=Path,
                        help="Custom task schedule JSON beside the task files and split manifest")
    parser.add_argument("--call-api", action="store_true", help="Run models, embeddings and the Windows VM")
    args = parser.parse_args(argv)
    args.model_config = args.model_config.expanduser().resolve()
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env", override=False)
    root = args.output.expanduser().resolve()
    with llm_connection.use_config(args.model_config):
        fixed = make_spec()
        study_plan = args.study_plan.expanduser().resolve() if args.study_plan else None
        try:
            plan = prepare_plan(fixed, study_plan)
        except (OSError, ValueError) as error:
            parser.error(str(error))
        if not stage_jobs(plan, args.stage):
            parser.error(f"The study plan has no tasks for the {args.stage} stage")
        tiers = load_cascade(args.model_config) if args.stage == "cascade" else None
        target = None
        if args.stage in {"comparison", "continuation"}:
            target = replace(fixed, model_name=llm_connection.model_name(args.target_model, PROVIDER))
        if target and target.model_name == fixed.model_name:
            parser.error("M5 target must be a different model")
        if not args.call_api:
            preview = {"status": "preview", "output": str(root), "stage": args.stage,
                "solver": tiers[0]["model"] if tiers else (target or fixed).model_name,
                "solver_provider": PROVIDER,
                "fixed_review_and_learning_model": fixed.model_name, "max_steps": MAX_STEPS,
                "jobs": stage_jobs(plan, args.stage)}
            if tiers:
                preview["cascade"] = tiers
            print(json.dumps(preview, ensure_ascii=False, indent=2))
            return 0
        fixed_connection = llm_connection.resolve_connection(fixed.model_provider, fixed.model_name)
        fixed_connection.api_key()
        routes = {"fixed": fixed_connection.public_record()}
        if target:
            target_connection = llm_connection.resolve_connection(target.model_provider, target.model_name)
            target_connection.api_key()
            routes["target"] = target_connection.public_record()
        if tiers:
            routes["cascade"] = [llm_connection.resolve_connection(PROVIDER, tier["model"]).public_record()
                                 for tier in tiers]
        if args.stage != "source" and not (root / "plan.json").exists():
            parser.error("Run --stage source first with the same --output")
        lock_file = ROOT / "run_results/.paired_vm_stream.lock"
        lock_file.parent.mkdir(parents=True, exist_ok=True)
        with lock_file.open("a") as vm_lock:
            fcntl.flock(vm_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            root.mkdir(parents=True, exist_ok=True)
            with collection_lock(root):
                summary = execute(root, args.stage, plan, fixed, target, routes, tiers=tiers)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
