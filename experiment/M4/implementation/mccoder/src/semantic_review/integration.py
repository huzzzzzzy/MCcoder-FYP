"""M4 acceptance during submission, with final persistence before learning."""
from pathlib import Path
import hashlib
import json

from experiment.shared.userlib import eval_wmx3_pipeline
from .evidence import collect_evidence, write_json
from .verifier import SemanticVerifier, load_settings, production_client

METHOD_VERSION = "m4-semantic-v1-20261110"


def _identity(review_spec, evidence, settings, prompt):
    return {"task": evidence.task, "execution": evidence.execution,
            "model": review_spec.model_name, "provider": review_spec.model_provider,
            "settings": settings, "method_version": METHOD_VERSION,
            "review_owner": "M4", "reviewer_prompt": prompt}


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


def review_execution(experiment, prepared, *, expected_sha256=None):
    """Judge the current execution; repeated persistence reuses identical inputs."""
    roots = [prepared.task_dir / "semantic_review"]
    roots.extend(sorted(prepared.task_dir.glob("semantic_review_[0-9]*")))
    output = roots[0]
    reused = False
    try:
        review_spec = getattr(experiment, "review_spec", experiment.spec)
        config_path = getattr(review_spec, "semantic_review_config_path", None)
        prompt_path = getattr(review_spec, "semantic_review_prompt_path", None)
        from .verifier import ROOT
        prompt_path = prompt_path or ROOT / "prompts/reviewer.txt"
        settings = load_settings(config_path) if config_path is not None else load_settings()
        evidence = collect_evidence({"TaskId": prepared.task_id, "Instruction": prepared.instruction},
                                    prepared.task_dir, max_source_bytes=settings["max_source_bytes"])
        if expected_sha256 is not None:
            raw = (prepared.task_dir / "Program.cpp").read_bytes()
            code = evidence.texts.get("program", "").encode("utf-8")
            source_hashes = {hashlib.sha256(code).hexdigest(), hashlib.sha256(b"\xef\xbb\xbf" + code).hexdigest()}
            if hashlib.sha256(raw).hexdigest() != expected_sha256 or expected_sha256 not in source_hashes:
                raise ValueError("Current source differs from the submitted program")
        identity = _identity(review_spec, evidence, settings, prompt_path.read_text(encoding="utf-8"))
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
            reviewer = SemanticVerifier(model=review_spec.model_name, provider=review_spec.model_provider,
                                        settings=settings,
                                        client_factory=experiment.review_client_factory or production_client,
                                        prompt_path=prompt_path)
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
    return verdict, output, reused


def _recorded_review(prepared, result):
    """Use the last submitted candidate's review, even after unsubmitted edits."""
    attempts = result.get("wmx3_attempts") or []
    record = attempts[-1].get("semantic_review") if attempts else None
    if not record:
        return None
    output = (prepared.task_dir / record["directory"]).resolve()
    if not output.is_relative_to(prepared.task_dir.resolve()):
        raise ValueError("Recorded review escapes task directory")
    verdict = json.loads((output / "semantic_verdict.json").read_text())
    if not verdict.get("model_verdict_submitted"):
        return verdict, output, True
    code = (output / "evidence/program.txt").read_bytes()
    # The source snapshot is decoded as UTF-8-sig by the evidence reader.
    hashes = {hashlib.sha256(code).hexdigest(), hashlib.sha256(b"\xef\xbb\xbf" + code).hexdigest()}
    if attempts[-1]["code_sha256"] not in hashes:
        raise ValueError("Recorded review does not match the last submitted program")
    execution = json.loads((output / "execution.json").read_text())
    if execution["attempt_id"] != attempts[-1]["attempt_id"]:
        raise ValueError("Recorded review does not match the last execution")
    return verdict, output, True


def _review_history(task_dir):
    roots = [task_dir / "semantic_review", *sorted(task_dir.glob("semantic_review_[0-9]*"))]
    history = []
    for root in roots:
        path = root / "semantic_verdict.json"
        if path.is_file():
            verdict = json.loads(path.read_text())
            history.append({"directory": str(root.relative_to(task_dir)),
                "verdict": verdict["verdict"], "model_calls": len(verdict["calls"]),
                "reported_total_tokens": verdict["reported_total_tokens"],
                "usage_missing_calls": verdict["usage_missing_calls"]})
    return history


def attach_review(experiment, prepared, result, codereturn):
    recorded = _recorded_review(prepared, result)
    verdict, output, reused = recorded or review_execution(experiment, prepared)
    history = _review_history(prepared.task_dir)
    total_calls = sum(item["model_calls"] for item in history)
    total_tokens = sum(item["reported_total_tokens"] for item in history)
    missing_calls = sum(item["usage_missing_calls"] for item in history)
    result["method_version"] = METHOD_VERSION
    result["semantic_validation"] = verdict
    submitted = verdict["model_verdict_submitted"]
    result["acceptance"] = {
        "source": "independent_semantic_review", "status": verdict["verdict"],
        "review_owner": "M4",
        "completed": submitted,
        "passed": verdict["verdict"] == "pass" if submitted else None,
        "execution_and_strict_scores_changed": False,
    }
    generation = dict(result.get("session_metrics", {}))
    generated_tokens = sum(generation.get(key, 0) or 0 for key in (
        "main_model_input_tokens", "main_model_output_tokens", "compaction_input_tokens", "compaction_output_tokens"))
    result["semantic_review"] = {
        "mode": "independent_submission_review" if recorded else "independent_post_execution_review", "solver_base": "M2",
        "review_owner": "M4", "review_module": __name__,
        "method_version": METHOD_VERSION,
        "automatic_semantic_repair": result.get("semantic_repair", {}).get("enabled", False),
        "review_workflow_status": verdict["workflow_status"],
        "model_verdict_submitted": submitted, "reused_existing_review": reused,
        "generation_metrics": generation, "review_model_calls": total_calls,
        "review_reported_total_tokens": total_tokens,
        "review_usage_missing_calls": missing_calls,
        "generation_plus_review_reported_tokens": generated_tokens + total_tokens,
        "reviews": history,
        "verdict_path": str(output / "semantic_verdict.json"),
    }
    if recorded:
        reviewed_sha = (result["wmx3_attempts"][-1]["code_sha256"])
        current = prepared.task_dir / "Program.cpp"
        result["semantic_review"].update(reviewed_code_sha256=reviewed_sha,
            current_program_matches_reviewed_code=current.is_file() and
                hashlib.sha256(current.read_bytes()).hexdigest() == reviewed_sha)
    ace = result.get("ace")
    if isinstance(ace, dict) and isinstance(ace.get("generator_plus_learning_reported_tokens"), int):
        result["semantic_review"]["generation_learning_and_review_reported_tokens"] = (
            ace["generator_plus_learning_reported_tokens"] + total_tokens)
    eval_wmx3_pipeline.save_task_outputs(result, prepared.task_dir, codereturn,
                                         program_already_persisted=True)
    write_json(prepared.task_dir / "semantic_review_summary.json", result["semantic_review"])
    return result, codereturn
