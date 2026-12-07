"""Attach the promoted M7 acceptance step to every common M2 solver variant."""
from pathlib import Path
import json

from experiment.shared.userlib import eval_wmx3_pipeline
from .evidence import collect_evidence, write_json
from .verifier import SemanticVerifier, load_settings, production_client

METHOD_VERSION = "m2-semantic-v1-20261025"


def _identity(experiment, evidence, settings):
    return {"task": evidence.task, "execution": evidence.execution,
            "model": experiment.spec.model_name, "provider": experiment.spec.model_provider,
            "settings": settings, "method_version": METHOD_VERSION}


def _same_inputs(output, evidence, identity):
    """Reuse an already attempted review on repeated saves, without another billable call."""
    try:
        if json.loads((output / "review_input.json").read_text()) != identity:
            return False
        for key, value in evidence.texts.items():
            if (output / "evidence" / f"{key}.txt").read_bytes() != value.encode("utf-8"):
                return False
        for key, value in evidence.logs.items():
            if (output / "evidence" / f"{key}.tsv").read_bytes() != value.encode("utf-8"):
                return False
        return (output / "semantic_verdict.json").is_file()
    except (OSError, ValueError):
        return False


def attach_review(experiment, prepared, result, codereturn):
    roots = [prepared.task_dir / "semantic_review"]
    roots.extend(sorted(prepared.task_dir.glob("semantic_review_[0-9]*")))
    output = roots[0]
    reused = False
    try:
        settings = load_settings()
        evidence = collect_evidence({"TaskId": prepared.task_id, "Instruction": prepared.instruction},
                                    prepared.task_dir, max_source_bytes=settings["max_source_bytes"])
        identity = _identity(experiment, evidence, settings)
        for previous in reversed(roots):
            if previous.exists() and _same_inputs(previous, evidence, identity):
                output = previous
                verdict = json.loads((output / "semantic_verdict.json").read_text())
                reused = True
                break
        else:
            number = 1
            while output.exists():
                number += 1
                output = prepared.task_dir / f"semantic_review_{number:02d}"
            reviewer = SemanticVerifier(model=experiment.spec.model_name, provider=experiment.spec.model_provider,
                                        settings=settings,
                                        client_factory=experiment.review_client_factory or production_client)
            verdict = reviewer.review(evidence, output)
            write_json(output / "review_input.json", identity)
    except Exception as exc:
        verdict = {"schema_version": 2, "task_id": prepared.task_id, "verdict": "inconclusive",
                   "reason": "独立验收准备或记录未完成，没有正式模型判断。",
                   "workflow_status": "incomplete", "model_verdict_submitted": False,
                   "checks_source": "host_fallback", "verdict_source": "preparation_error",
                   "error_type": type(exc).__name__, "checks": [], "calls": [],
                   "reported_total_tokens": 0, "usage_missing_calls": 0,
                   "original_score_changed": False,
                   "limitations": ["原执行状态保留；本次任务语义尚未验收。"]}
        if (output / "semantic_verdict.json").exists():
            number = 2
            while (prepared.task_dir / f"semantic_review_{number:02d}").exists():
                number += 1
            output = prepared.task_dir / f"semantic_review_{number:02d}"
        write_json(output / "semantic_verdict.json", verdict)
    result["method_version"] = METHOD_VERSION
    result["semantic_validation"] = verdict
    submitted = verdict["model_verdict_submitted"]
    result["acceptance"] = {
        "source": "independent_semantic_review", "status": verdict["verdict"],
        "completed": submitted,
        "passed": verdict["verdict"] == "pass" if submitted else None,
        "execution_and_strict_scores_changed": False,
    }
    generation = dict(result.get("session_metrics", {}))
    generated_tokens = sum(generation.get(key, 0) or 0 for key in (
        "main_model_input_tokens", "main_model_output_tokens", "compaction_input_tokens", "compaction_output_tokens"))
    result["semantic_review"] = {
        "mode": "independent_post_execution_review", "solver_base": "M2",
        "method_version": METHOD_VERSION, "automatic_semantic_repair": False,
        "review_workflow_status": verdict["workflow_status"],
        "model_verdict_submitted": submitted, "reused_existing_review": reused,
        "generation_metrics": generation, "review_model_calls": len(verdict["calls"]),
        "review_reported_total_tokens": verdict["reported_total_tokens"],
        "review_usage_missing_calls": verdict["usage_missing_calls"],
        "generation_plus_review_reported_tokens": generated_tokens + verdict["reported_total_tokens"],
        "verdict_path": str(output / "semantic_verdict.json"),
    }
    ace = result.get("ace")
    if isinstance(ace, dict) and isinstance(ace.get("generator_plus_learning_reported_tokens"), int):
        result["semantic_review"]["generation_learning_and_review_reported_tokens"] = (
            ace["generator_plus_learning_reported_tokens"] + verdict["reported_total_tokens"])
    eval_wmx3_pipeline.save_task_outputs(result, prepared.task_dir, codereturn,
                                         program_already_persisted=True)
    write_json(prepared.task_dir / "semantic_review_summary.json", result["semantic_review"])
    return result, codereturn
