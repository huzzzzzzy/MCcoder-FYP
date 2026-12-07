"""Solve WMX3 tasks and generate reports using the M6 Harness."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from uuid import uuid4

from dotenv import load_dotenv


M6 = Path(__file__).resolve().parent
FYP = M6.parents[1] if M6.parent.name == "experiment" else None
RUNTIME = M6 / "agent_base/harness_agent"
REPORTING = M6 / "agent_base/reporting"
sys.path.insert(0, str(M6))
sys.path.insert(0, str(RUNTIME / "python/sdk/src"))
if FYP is not None:
    sys.path.insert(0, str(FYP))

from deepseek_harness import DeepSeekHarness  # noqa: E402
from deepseek_harness.errors import HarnessError  # noqa: E402
from agent_base.reporting.tools import REFERENCE_RUN, RUN_LABEL, ReportTools, publish, source, task_ids  # noqa: E402
from wmx3_corpus import DEFAULT_DOC_ROOT  # noqa: E402


OUTPUT_FOLDERS = ("figures", "evidence", "harness_sessions", "workspace")
REPORT_FILES = ("report.md", "report.pdf")
DEFAULT_MODEL = "deepseek-flash"


def run_mode(args: argparse.Namespace, runs: dict) -> str:
    if getattr(args, "solve", False):
        return "solve"
    if args.candidate_cpp is not None:
        return "candidate"
    if len(runs) > 1:
        return "comparison"
    return "saved-run" if runs else "reference"


def configure(args: argparse.Namespace) -> dict:
    runs = {}
    for item in args.run:
        label, separator, value = item.partition("=")
        if not separator or not RUN_LABEL.fullmatch(label) or label in runs or not value.strip():
            raise ValueError(f"Expected a unique LABEL=PATH: {item!r}")
        directory = Path(value).expanduser().resolve(strict=True)
        if not directory.is_dir() or not (ids := task_ids(directory)):
            raise ValueError(f"Run {label} must directly contain task<ID> directories: {directory}")
        if args.task_id is not None and args.task_id not in ids:
            raise ValueError(f"Run {label} has no task{args.task_id} directory")
        runs[label] = directory
    if args.dataset is None:
        raise ValueError("Pass --dataset when running M6 outside the FYP package")
    dataset = args.dataset.expanduser().resolve(strict=True)
    if not dataset.is_dir():
        raise ValueError("Dataset must be a directory")
    if args.task_id is not None:
        if args.task_id < 1:
            raise ValueError("--task-id must be a positive integer")
        source(dataset, f"{args.task_id}_Task.json")
    elif not runs:
        raise ValueError("Provide --task-id or at least one --run")
    if args.candidate_cpp is not None and (args.task_id is None or runs):
        raise ValueError("Use --candidate-cpp with --task-id and without --run")
    if args.entry_function and args.candidate_cpp is None:
        raise ValueError("--entry-function requires --candidate-cpp")
    if getattr(args, "solve", False):
        if args.task_id is None or runs or args.candidate_cpp is not None:
            raise ValueError("Use --solve with --task-id, without --run or --candidate-cpp")
        source(dataset, f"{args.task_id}_Program.cpp")
    output = args.output_dir
    if output is None:
        root = FYP if FYP is not None else M6
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        scope = f"task-{args.task_id:03d}" if args.task_id is not None else "multi-task"
        output = root / "run_results/M6/runs" / scope / f"{timestamp}-{run_mode(args, runs)}-{uuid4().hex[:8]}"
    output = output.expanduser().resolve()
    if any(output.is_relative_to(root) for root in (*runs.values(), dataset)):
        raise ValueError("Choose a new output directory outside all input directories")
    return {"runs": {label: str(path) for label, path in runs.items()}, "task_id": args.task_id,
            "dataset": str(dataset), "output": str(output)}


def run_agent(args: argparse.Namespace) -> Path:
    config = configure(args)
    prompt = (args.prompt or "").strip()
    if not prompt:
        if args.task_id is None:
            raise ValueError("Provide a nonempty report request")
        prompt = "根据题目和日志选择能说明本题行为的图表，生成一份简洁的中文报告。"
    if args.max_steps is not None and args.max_steps < 1:
        raise ValueError("--max-steps must be a positive integer")
    load_dotenv(M6 / ".env", override=False)
    if FYP is not None:
        load_dotenv(FYP / ".env", override=False)
    if not os.getenv("DEEPSEEK_API_KEY", "").strip():
        raise ValueError("Set DEEPSEEK_API_KEY in the environment, M6 .env or FYP .env")
    if not (RUNTIME / "node_modules/tsx").exists():
        raise ValueError("Install the bundled Harness dependencies in M6/agent_base/harness_agent")
    output = Path(config["output"])
    model = args.model or os.getenv("M6_REPORT_MODEL") or DEFAULT_MODEL
    manifest = {
        "schema_version": 1,
        "run_id": output.name,
        "mode": run_mode(args, config["runs"]),
        "status": "running",
        "started_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "task_id": args.task_id,
        "model": model,
        "inputs": {
            "dataset": config["dataset"],
            "saved_runs": config["runs"].copy(),
            "candidate_cpp": str(args.candidate_cpp.expanduser().resolve()) if args.candidate_cpp else None,
        },
    }
    if args.candidate_cpp is not None:
        manifest["inputs"]["entry_function"] = args.entry_function
    output.mkdir(parents=True, exist_ok=False)
    manifest_path = output / "run_manifest.json"

    def record_phase(phase: str) -> None:
        manifest["phase"] = phase
        publish(manifest_path, json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", replace=True)

    record_phase("setup")
    try:
        for folder in OUTPUT_FOLDERS:
            (output / folder).mkdir()
        solve = getattr(args, "solve", False)
        candidate = args.candidate_cpp
        entry = args.entry_function
        if solve:
            from agent_base.reporting.task_execution import SOLVER_ENTRY

            record_phase("generation")
            candidate = solve_candidate(args, config, model)
            entry = SOLVER_ENTRY
        if candidate is not None:
            from agent_base.reporting.task_execution import run_candidate

            record_phase("execution")
            candidate_run = output / "candidate"
            outcome = run_candidate(Path(config["dataset"]), args.task_id, candidate.expanduser(),
                                    candidate_run, entry, with_api=solve)
            config["runs"]["m6"] = str(candidate_run)
            manifest["execution_status"] = {"phase": outcome.get("phase"), "status": outcome.get("status")}
        record_phase("reporting")
        report = generate_report(args, config, prompt, model)
        manifest.update(status="completed", phase="complete", primary_report=report.name)
        return report
    except KeyboardInterrupt:
        manifest["status"] = "interrupted"
        raise
    except Exception as error:
        manifest.update(status="failed", error_type=type(error).__name__)
        raise
    finally:
        manifest["finished_at_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        manifest["artifacts"] = [name for name in (*REPORT_FILES, *OUTPUT_FOLDERS, "candidate")
                                 if (output / name).exists()]
        publish(manifest_path, json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", replace=True)


def solve_candidate(args: argparse.Namespace, config: dict, model: str) -> Path:
    from wmx3_corpus import WMX3Corpus

    sdk = WMX3Corpus(args.sdk_docs)
    dataset = Path(config["dataset"])
    definition = json.loads(source(dataset, f"{args.task_id}_Task.json").read_bytes())
    if definition.get("TaskId") != args.task_id or not definition.get("Instruction"):
        raise ValueError("The dataset task ID or instruction is invalid")
    solver_config = {**config, "sdk_docs": str(sdk.root)}
    retrieved = ReportTools(solver_config).search_sdk(definition["Instruction"])
    excerpts = "\n\n".join(f"SDK source: {hit['path']}\n{hit['excerpt']}" for hit in retrieved["hits"])
    request = (f"WMX3 task {args.task_id}\n\n{definition['Instruction']}\n\n"
               f"SDK excerpts\n{excerpts}\n\nSave the candidate as Solution.cpp.")
    result = run_harness(args, solver_config, model, "solve_prompt.md", request)
    candidate = Path(config["output"]) / "workspace" / "Solution.cpp"
    if not candidate.exists() and result.finish_reason == "done":
        code = re.fullmatch(r"```(?:cpp|c\+\+)\s*\n(.+?)\n```", result.final_response.strip(), re.DOTALL)
        if code:
            publish(candidate, code[1] + "\n")
    if not candidate.is_file() or not candidate.stat().st_size:
        raise RuntimeError(f"No candidate was saved. Harness finish reason: {result.finish_reason}.")
    return candidate


def run_harness(args, config: dict, model: str, prompt_file: str, request: str):
    output = Path(config["output"])
    workspace = output / "workspace"
    persona = (REPORTING / prompt_file).read_text(encoding="utf-8")
    sessions = output / "harness_sessions"
    if "sdk_docs" in config:
        sessions = sessions / "solver"
    with TemporaryDirectory(prefix="m6-report-plots-") as cache:
        env = {
            "DSH_MODEL": model,
            "DSH_SYSTEM_PROMPT": persona,
            "M6_REPORT_PYTHON": sys.executable,
            "M6_REPORT_INPUTS": json.dumps(config, ensure_ascii=False),
            "M6_REPORT_MAX_STEPS": "" if args.max_steps is None else str(args.max_steps),
            "MPLCONFIGDIR": cache,
        }
        if os.getenv("MCCODER_THINKING") == "disabled" and "MCCODER_REASONING_EFFORT" not in os.environ:
            env["MCCODER_REASONING_EFFORT"] = "off"
        with DeepSeekHarness(
            model=model,
            cwd=str(workspace),
            runtime_cwd=str(RUNTIME),
            session_root=str(sessions),
            cordis=str(REPORTING / "cordis.yml"),
            launch_args_override=("node", "--import", "tsx", str(RUNTIME / "runtime.ts")),
            env=env,
            request_timeout_seconds=float(os.getenv("MCCODER_LLM_TIMEOUT", "300")),
            shutdown_timeout_seconds=3,
        ) as harness:
            return harness.run(request)


def generate_report(args: argparse.Namespace, config: dict, prompt: str, model: str) -> Path:
    output = Path(config["output"])
    labels = ", ".join(config["runs"]) or REFERENCE_RUN
    request = f"Configured run labels: {labels}\n"
    if args.task_id is not None:
        request += f"Selected dataset task ID: {args.task_id}\n"
    request += f"\nReport request:\n{prompt}"
    result = run_harness(args, config, model, "report_prompt.md", request)
    report = output / "report.md"
    if not report.is_file():
        raise RuntimeError(f"No report was exported. Harness finish reason: {result.finish_reason}. Session: {result.session_id}")
    if args.task_id is not None and len(config["runs"]) <= 1:
        pdf = output / "report.pdf"
        if not pdf.is_file():
            raise RuntimeError("The single-task report has no PDF")
        return pdf
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="append", default=[], metavar="LABEL=PATH",
                        help="Completed model-run directory containing task<ID> subdirectories. Repeat to compare.")
    parser.add_argument("--task-id", type=int,
                        help="Analyze one dataset task. Add --solve to generate and run C++.")
    parser.add_argument("--solve", action="store_true",
                        help="Use M6 SDK search and its own solver to generate, run and report a task.")
    parser.add_argument("--sdk-docs", type=Path, default=DEFAULT_DOC_ROOT,
                        help="SDK Markdown root for --solve. Defaults to the bundled SDK 3.7 corpus.")
    parser.add_argument("--candidate-cpp", type=Path, help="Execute this C++ candidate once on the configured Windows VM, then report.")
    parser.add_argument("--entry-function", help="For a C++ fragment, call this int function taking a CoreMotion reference from the dataset template.")
    parser.add_argument("--dataset", type=Path, default=FYP / "datasets/MCCoder_186_Tasks" if FYP else None,
                        help="Dataset revision used in all input runs. Required outside the FYP package.")
    parser.add_argument("--output-dir", type=Path,
                        help="A new report directory. Defaults to run_results/M6/runs/{task-NNN,multi-task}/<run-id>.")
    parser.add_argument("--prompt", help="Natural-language report request. Optional with --task-id.")
    parser.add_argument("--model", help=f"DeepSeek model. Defaults to M6_REPORT_MODEL or {DEFAULT_MODEL}.")
    parser.add_argument("--max-steps", type=int, help="Optional model-step limit. Unlimited by default.")
    args = parser.parse_args()
    try:
        print(run_agent(args))
    except (HarnessError, OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"M6: {error}\n")


if __name__ == "__main__":
    main()
