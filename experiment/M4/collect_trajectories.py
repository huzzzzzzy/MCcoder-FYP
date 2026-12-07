"""Collect an ordered source stream, learning between tasks. Preview by default."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from dataclasses import replace
import json
import os
from pathlib import Path

from .implementation.mccoder.src.build_graph import DOC_PATHS
from .implementation.mccoder.src.distilled_graph import publish_document_memory
from .implementation.mccoder.src.graph_memory import GraphError, digest, file_hash, write_json
from .implementation.mccoder.src.m4_experiment import M4Experiment

PROJECT = Path(__file__).resolve().parents[2]
PROTOCOL = "sequential_source_collection_v1"


def atomic_json(path, value):
    path = Path(path)
    temporary = path.with_suffix(path.suffix + ".tmp")
    write_json(temporary, value)
    os.replace(temporary, path)


def collection_plan(spec, dataset_path, split_manifest, *, task_ids=None, max_steps=24, workers=1):
    """Freeze task order and inputs without contacting models or creating output."""
    import evaluation_core as eval_test
    if workers != 1:
        raise ValueError("Sequential source collection requires --workers 1")
    if type(max_steps) is not int or max_steps < 1:
        raise ValueError("max_steps must be a positive integer")
    dataset_path, split_manifest = Path(dataset_path).resolve(), Path(split_manifest).resolve()
    if dataset_path != split_manifest.parent:
        raise ValueError("Source tasks and their split manifest must be in the same dataset directory")
    dataset = eval_test.load_dataset(str(dataset_path))
    info = eval_test.load_task_split_manifest(str(split_manifest), dataset, "train")
    split = json.loads(split_manifest.read_text())
    order = list(split["train_task_ids"] if task_ids is None else task_ids)
    if (not order or any(type(i) is not int for i in order) or len(set(order)) != len(order)
            or not set(order) <= set(info["task_ids"])):
        raise ValueError("Source task IDs must be unique members of the train partition")
    by_id = {row["TaskId"]: row for row in dataset}
    tasks = [{"task_id": i, "instruction": by_id[i]["Instruction"], "difficulty": by_id[i]["Difficulty"],
              "task_json_sha256": file_hash(dataset_path / f"{i}_Task.json")} for i in order]
    documents = {}
    for relative in DOC_PATHS:
        path = spec.doc_root / relative
        for item in (sorted(path.rglob("*.md")) if path.is_dir() else [path]):
            documents[str(item.relative_to(spec.doc_root))] = file_hash(item)
    code_paths = {*spec.extra_fingerprint_paths, Path(__file__), spec.template_path, spec.prompt_path,
                  spec.config_path, spec.generation_config_path, spec.semantic_review_config_path,
                  spec.semantic_review_prompt_path}
    return {"schema_version": 1, "protocol": PROTOCOL, "model": spec.model_name,
            "provider": spec.model_provider, "max_steps": max_steps, "workers": 1,
            "task_order": order, "tasks": tasks, "dataset_path": str(dataset_path),
            "split_manifest": str(split_manifest), "split_sha256": info["sha256"],
            "train_task_ids": list(split["train_task_ids"]), "initial_state": "documents_only_no_experience",
            "doc_root": str(spec.doc_root), "document_files": documents,
            "implementation_files": {str(p): file_hash(p) for p in sorted(p for p in code_paths if p is not None)},
            "human_guidance": False,
            "update_order": "read_previous_snapshot; solve; persist_grade; distill_review; publish; next_task"}


def create_collection_memory(spec, plan, output):
    """Build a clean document graph and a verified zero-record history locally."""
    report = {"method": "M4", "collection_protocol": PROTOCOL, "initial_state": plan["initial_state"],
              "source_bundle_sha256": digest(plan), "source_bundle_kind": "collection_plan",
              "complete_train": False, "task_order": [], "online_task_ids": [],
              "collection_train_task_ids": plan["train_task_ids"], "status": "ready", "runtime_ready": True,
              "learning_model": {"provider": spec.model_provider, "model": spec.model_name}}
    return publish_document_memory(spec.doc_root, output, report, plan["split_manifest"])


@contextmanager
def collection_lock(output):
    """Avoid two collectors mutating one private stream."""
    import fcntl
    with (Path(output) / ".collection.lock").open("a") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("Another collector is using this output directory") from None
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def validate_resume(journal, plan, experiment):
    """Resume only a committed prefix; never delete/replay a partial task."""
    if journal.get("plan_sha256") != digest(plan) or journal.get("plan") != plan:
        raise ValueError("Collection plan, task order, model, documents or implementation changed")
    rows = journal.get("tasks", [])
    if any(row.get("learning_status") != "updated" for row in rows):
        raise ValueError("A source publication failed; inspect it before resuming the stream")
    done = [r["task_id"] for r in rows]
    if done != plan["task_order"][:len(done)]:
        raise ValueError("Collection journal is not a prefix of the frozen task order")
    store = experiment._ensure_online_memory(plan["task_order"][0])
    if store.state["task_order"] != done:
        raise ValueError("Memory publication and journal differ; inspect interrupted task before resuming")
    with experiment.reader():
        pass
    previous = []
    for row in rows:
        result_path = Path(row["task_dir"]) / "source_result.json"
        if not result_path.is_file() or file_hash(result_path) != row["result_sha256"]:
            raise ValueError("A completed source result changed or is missing")
        result = json.loads(result_path.read_text())
        if result["online_memory"]["before"]["previous_task_ids"] != previous:
            raise ValueError("Source result has a different memory ancestry")
        previous.append(row["task_id"])
    if rows and store.state["graph_snapshot_sha256"] != rows[-1]["after_graph_snapshot_sha256"]:
        raise ValueError("Current graph differs from the last committed source result")
    for number in plan["task_order"][len(done):]:
        if experiment._task_dir(number).exists():
            raise ValueError("An unfinished task directory exists; collection will not reset its budget or erase it")
    return len(done)


def collect(spec, plan, output, *, resume=False, experiment_factory=M4Experiment, send_code=None):
    """Run complete task/learning lifecycles serially, keeping every outcome."""
    from experiment.shared.userlib.eval_wmx3_pipeline import wmx3_task_context
    output = Path(output).absolute()
    if output.is_symlink():
        raise ValueError("Collection output cannot be a symlink")
    if resume:
        if not (output / "collection_manifest.json").is_file():
            raise ValueError("No committed collection exists to resume")
    else:
        output.mkdir(parents=True, exist_ok=False)
    with collection_lock(output):
        manifest_path = output / "collection_manifest.json"
        if resume:
            journal = json.loads(manifest_path.read_text())
        else:
            journal = {"schema_version": 1, "protocol": PROTOCOL, "plan": plan,
                       "plan_sha256": digest(plan), "status": "initializing", "tasks": []}
            atomic_json(manifest_path, journal)
            create_collection_memory(spec, plan, output / "initial_memory")
        run_spec = replace(spec, default_output_dir=output / "tasks")
        experiment = experiment_factory(run_spec, collection_memory=output / "initial_memory")
        experiment.configure_task_split("train")
        experiment.configure_task_split_identity({"sha256": plan["split_sha256"]})
        experiment.configure_max_steps(plan["max_steps"])
        start = validate_resume(journal, plan, experiment)
        journal["status"] = "running"
        atomic_json(manifest_path, journal)
        try:
            for task in plan["tasks"][start:]:
                number = task["task_id"]
                if experiment._task_dir(number).exists():
                    raise ValueError("Refusing to overwrite an existing source task")
                prepared = experiment.prepare_task(number, task["instruction"], task["difficulty"],
                                                   llm_provider=spec.model_provider)
                prepared.result["source_collection"]["collection_plan_sha256"] = digest(plan)
                with wmx3_task_context(number, agent_name="m4", model_name=spec.model_name):
                    result, _ = experiment.execute_prepared_eval_task(prepared, send_code=send_code)
                # Keep evaluation records separate from the solver-only evidence
                # consumed by the learner in online_memory/task_evidence.
                result_path = prepared.task_dir / "source_result.json"
                atomic_json(result_path, result)
                update = result["online_memory"]["update"]
                row = {"task_id": number, "task_dir": str(prepared.task_dir),
                       "result_sha256": file_hash(result_path), "memory_before": result["online_memory"]["before"],
                       "learning_status": update["status"], "trajectory_only": update.get("graph_trajectory_only", False),
                       "after_revision": update["after_revision"],
                       "after_graph_snapshot_sha256": update["after_graph_snapshot_sha256"]}
                journal["tasks"].append(row)
                journal["final_memory"] = str(experiment._online_store.current)
                atomic_json(manifest_path, journal)
                if update["status"] != "updated":
                    raise RuntimeError("Source learning/publication failed; inspect evidence before continuing")
                print(f"Collected task {number}: memory revision {row['after_revision']}", flush=True)
            journal["status"] = "complete"
            atomic_json(manifest_path, journal)
        except BaseException as exc:
            journal.update(status="interrupted", error_type=type(exc).__name__)
            atomic_json(manifest_path, journal)
            raise
        return journal


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-path", type=Path, default=PROJECT / "datasets/unified_tasks")
    parser.add_argument("--task-split-manifest", type=Path, default=PROJECT / "datasets/unified_tasks/split_manifest.json")
    parser.add_argument("--task-ids", help="Explicit source task order, for example 1,9,12; default: manifest train order")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--llm-provider", default="deepseek")
    parser.add_argument("--model-name", default=None, help="Exact model ID; default: provider default_model")
    parser.add_argument("--max-steps", type=int, default=24)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--call-api", action="store_true", help="Run coding/learning models, embeddings and the WMX3 VM")
    parser.add_argument("--resume", action="store_true", help="Continue a committed task prefix; no partial-task budget reset")
    args = parser.parse_args(argv)
    if args.resume and not args.call_api:
        parser.error("--resume requires --call-api")
    import evaluation_core as eval_test
    agent = eval_test.load_agent("m4", args.model_name, args.llm_provider)
    order = None if args.task_ids is None else [int(i.strip()) for i in args.task_ids.split(",")]
    plan = collection_plan(agent.SPEC, args.dataset_path, args.task_split_manifest,
                           task_ids=order, max_steps=args.max_steps, workers=args.workers)
    if not args.call_api:
        print(json.dumps({"status": "preview", "output": str(args.output.absolute()), "plan": plan},
                         ensure_ascii=False, indent=2))
        return
    journal = collect(agent.SPEC, plan, args.output, resume=args.resume)
    print(json.dumps({"status": journal["status"], "tasks": len(journal["tasks"]),
                      "final_memory": journal["final_memory"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
