"""Build a ReasoningBank seed from verified unguided M2 traces; preview by default."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from experiment.shared.userlib.curated_training_sources import DEFAULT_TRAINING_SET, load_training_set
from experiment.M3.M3_base.implementation.mccoder.src.training_trajectories import validate_learning_model
from .learning import evidence_view, production_client, production_embeddings
from .m3_experiment import METHOD_VERSION, M3Experiment, empty_metrics
from .memory import ReasoningMemory, digest, write_json


def training_evidence(task, settings):
    source = task["training_source"]
    if source.get("has_engineer_guidance") is not False or source.get("actual_guidance"):
        raise ValueError(f"M3 unguided initialization rejects engineer-guided task {task['task_id']}")
    return evidence_view(task_id=task["task_id"], instruction=task["instruction"], code=task["final_code"],
        attempts=task["attempts"], records=task["sessions"][0]["records"], terminal_response=task["terminal_response"],
        sources=[{"trajectory_file": source["trajectory_file"], "sha256": source["trajectory_sha256"],
                  "has_engineer_guidance": False}], max_bytes=settings["max_learning_input_bytes"] // 2,
        source_task_ids=source.get("duplicate_task_ids", []))


def build_from_training_set(training_set, output, *, spec, task_ids=None, call_api=False,
                            client_factory=production_client, embedding_factory=production_embeddings):
    manifest, sources = load_training_set(training_set)
    wanted = set(task_ids) if task_ids is not None else set(manifest["task_order"])
    if not wanted or not wanted <= set(manifest["task_order"]):
        raise ValueError("M3 seed tasks must belong to the declared training partition")
    experiment = M3Experiment(spec, learning_client_factory=client_factory, embedding_factory=embedding_factory)
    settings = experiment.memory_settings()
    preflight = []
    # Validate source hashes, identity, model and guidance before creating output or calling services.
    for task in sources:
        if task["task_id"] in wanted:
            validate_learning_model([task], spec)
            evidence = training_evidence(task, settings)
            preflight.append({"task_id": task["task_id"], "evidence_sha256": digest(evidence),
                              "input_bytes": len(json.dumps(evidence, ensure_ascii=False).encode()),
                              "has_engineer_guidance": False})
    output = Path(output).expanduser().absolute()
    output.mkdir(parents=True, exist_ok=False)
    report = {"method": "M3", "method_version": METHOD_VERSION,
              "status": "preview", "runtime_ready": False, "protocol": "unguided_trajectory_bootstrap_v1",
              "source_bundle_sha256": manifest["bundle_sha256"], "task_order": [row["task_id"] for row in preflight],
              "complete_train": wanted == set(manifest["task_order"]), "has_engineer_guidance": False,
              "learning_model": {"provider": spec.model_provider, "model": spec.model_name},
              "settings": settings, "preflight": preflight, "tasks": [],
              "learning_calls": 0, "learning_reported_tokens": 0, "embedding_calls": 0,
              "device_calls": 0, "generation_calls": 0}
    store = ReasoningMemory(output / "memory.sqlite3.partial")
    try:
        if call_api:
            store.initialize(experiment.embedding_identity(settings), run_identity={
                "source_bundle_sha256": manifest["bundle_sha256"], "task_order": report["task_order"]})
        for task in sources:
            if task["task_id"] not in wanted:
                continue
            evidence = training_evidence(task, settings)
            folder = output / f"task{task['task_id']}" / "reasoningbank"
            write_json(folder / "evidence.json", evidence)
            metrics = empty_metrics()
            report["tasks"].append({"task_id": task["task_id"], "metrics": metrics})
            if not call_api:
                metrics["status"] = "preview"
                continue
            learner = experiment.learner(folder, metrics, settings)
            entry = learner.extract(evidence)
            metrics["update"] = store.commit(snapshot=store.snapshot(), task_id=task["task_id"],
                evidence_sha256=digest(evidence), status="updated", entry=entry)
            metrics["status"] = "updated"
            write_json(folder / "update.json", metrics)
        if call_api:
            snapshot = store.snapshot()
            write_json(output / "memory_frozen.json", snapshot)
            store.path.rename(output / "memory.sqlite3")
            report.update(status="ready", runtime_ready=True, snapshot_sha256=snapshot["sha256"],
                          memory_item_count=snapshot["memory_item_count"])
    except Exception as exc:
        report.update(status="failed", error_type=type(exc).__name__)
        if report["tasks"] and report["tasks"][-1]["metrics"]["status"] == "pending":
            report["tasks"][-1]["metrics"]["status"] = "learning_failed"
    finally:
        learning = [call for row in report["tasks"] for call in row["metrics"]["learning_calls"]]
        embeddings = [call for row in report["tasks"] for call in row["metrics"]["embedding_calls"]]
        report.update(learning_calls=len(learning), learning_reported_tokens=sum(call["total_tokens"] or 0 for call in learning),
                      learning_usage_missing_calls=sum(call["total_tokens"] is None for call in learning),
                      embedding_calls=len(embeddings), embedding_usage_missing_calls=sum(call["usage"] is None for call in embeddings))
        write_json(output / "manifest.json", report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--training-set", type=Path, default=DEFAULT_TRAINING_SET)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--task-ids", type=int, nargs="+")
    parser.add_argument("--call-api", action="store_true")
    parser.add_argument("--model", default=None, help="Exact model ID; default: provider default_model")
    parser.add_argument("--provider", default="deepseek")
    args = parser.parse_args()
    import eval_test
    spec = eval_test.load_agent("m3", args.model, args.provider).SPEC
    report = build_from_training_set(args.training_set, args.output, spec=spec,
                                     task_ids=args.task_ids, call_api=args.call_api)
    print(json.dumps({key: report[key] for key in ("status", "runtime_ready", "learning_calls", "embedding_calls", "device_calls")}))
    return int(report["status"] == "failed")


if __name__ == "__main__":
    raise SystemExit(main())
