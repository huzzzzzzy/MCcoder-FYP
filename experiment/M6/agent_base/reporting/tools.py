"""Read saved MCCoder runs and render evidence-backed Markdown reports."""

from __future__ import annotations

from hashlib import sha256
from html import escape
from io import BytesIO
import json
from math import isfinite
from os import link
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
from urllib.parse import quote


SDK_WORD = re.compile(r"[a-zA-Z0-9_]+")
CAMEL_CASE = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")
TASK_DIRECTORY = re.compile(r"task([1-9][0-9]*)")
RUN_LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,23}")
REFERENCE_RUN = "reference"
EVIDENCE_ID = re.compile(r"(?:comparison|task-[A-Za-z0-9_-]+|trace-[a-f0-9]{16}|chart-[a-z_]+-(?:count|percent))")
EXECUTION = "execution_report.json"
REVIEW = "semantic_review/semantic_verdict.json"
METRICS = ("build", "execution", "semantic_review")
METRIC_TITLES = {"build": "Compilation outcomes", "execution": "Process execution outcomes",
                 "semantic_review": "Independent semantic review outcomes"}
DIGITAL_SIGNAL = re.compile(r"(in|out)_\d+\.\d+")
MSVC_DIAGNOSTIC = re.compile(
    r"(?P<file>[\w.-]+\.(?:cpp|c|h|hpp))\((?P<line>\d+)(?:,\d+)?\):\s*"
    r"(?P<message>(?:fatal )?error [A-Z]+\d+:.*)", re.IGNORECASE,
)


def source(root: Path, relative: str) -> Path:
    path = root / relative
    if not path.resolve().is_relative_to(root) or not path.is_file():
        raise FileNotFoundError(f"Evidence file is missing or outside its input directory: {relative}")
    return path


def read_record(root: Path, relative: str) -> tuple[dict, dict | None]:
    try:
        path = source(root, relative)
    except FileNotFoundError:
        return {}, None
    raw = path.read_bytes()
    record = json.loads(raw)
    if not isinstance(record, dict):
        raise ValueError(f"Expected a JSON object in {relative}")
    return record, {"path": str(path), "sha256": sha256(raw).hexdigest()}


def publish(path: Path, content: str | bytes, *, replace: bool = False) -> None:
    temporary = None
    try:
        with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content.encode("utf-8") if isinstance(content, str) else content)
        if replace:
            temporary.replace(path)
        else:
            link(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def md_text(value: str) -> str:
    single_line = " ".join(value.split())
    return re.sub(r"([\\`*_\[\]#|~])", r"\\\1", escape(single_line, quote=False))


def sdk_words(text: str) -> list[str]:
    return SDK_WORD.findall(CAMEL_CASE.sub(" ", text).lower())


def task_ids(run: Path) -> set[int]:
    return {
        int(match[1]) for path in run.iterdir()
        if (match := TASK_DIRECTORY.fullmatch(path.name)) and path.is_dir() and not path.is_symlink()
    }


def stage_outcome(stage: dict | None) -> str:
    code = (stage or {}).get("returncode")
    return ("pass" if code == 0 else "fail") if type(code) is int else "unknown"


def first_compiler_diagnostic(build: dict) -> dict | None:
    for channel in ("stderr", "stdout"):
        for line in str(build.get(channel) or "").splitlines():
            if match := MSVC_DIAGNOSTIC.search(line):
                return {
                    "file": match["file"],
                    "line": int(match["line"]),
                    "message": match["message"].strip()[:360],
                }
    return None


def read_task(task: Path | None) -> tuple[dict, dict, dict, dict]:
    execution, execution_source = read_record(task, EXECUTION) if task is not None else ({}, None)
    embedded = execution.get("semantic_validation")
    if isinstance(embedded, dict) and "verdict" in embedded:
        review, review_source = embedded, {**execution_source, "field": "semantic_validation"}
    elif task is not None:
        review, review_source = read_record(task, REVIEW)
    else:
        review, review_source = {}, None
    verdict = review.get("verdict")
    if (execution.get("semantic_review") or {}).get("current_program_matches_reviewed_code") is False:
        verdict = "unknown"
    elif review.get("model_verdict_submitted") is False:
        verdict = "unknown"
    elif verdict == "inconclusive":
        verdict = "insufficient_evidence"
    elif verdict not in ("pass", "fail", "insufficient_evidence"):
        verdict = "unknown"
    return {
        "build": stage_outcome(execution.get("build")),
        "execution": stage_outcome(execution.get("run")),
        "semantic_review": verdict,
    }, {"execution_report": execution_source, "semantic_verdict": review_source}, execution, review


def summarize_trace(frame) -> dict:
    import pandas as pd

    endpoints = frame.iloc[[0, -1]]
    values = {}
    for name in frame.columns:
        first, last = pd.to_numeric(endpoints[name], errors="coerce").tolist()
        if isfinite(first) and isfinite(last):
            values[name] = {"first": first, "last": last}
    cycle = values.pop("CYCLE", None)
    transitions = {}
    if cycle is not None:
        cycles = pd.to_numeric(frame["CYCLE"], errors="coerce")
        for name in values:
            if not DIGITAL_SIGNAL.fullmatch(name):
                continue
            digital = pd.to_numeric(frame[name], errors="coerce")
            previous = digital.shift()
            changes = cycles[digital.isin([0, 1]) & previous.isin([0, 1]) & digital.ne(previous)].dropna()
            changes = changes[changes.map(isfinite)]
            transitions[name] = {"count": len(changes), "events": [
                {"offset": int(sample) - int(cycle["first"]), "value": int(digital[index])}
                for index, sample in changes.iloc[:12].items()
            ]}
    return {"samples": len(frame), "cycle": cycle, "signals": values, "transitions": transitions}


class ReportTools:
    def __init__(self, config: dict):
        self.runs = {label: Path(path).resolve(strict=True) for label, path in config["runs"].items()}
        self.dataset = Path(config["dataset"]).resolve(strict=True)
        self.output = Path(config["output"]).resolve(strict=True)
        self.selected_task_id = config.get("task_id")
        self.sdk_docs = config.get("sdk_docs")

    def search_sdk(self, query: str) -> dict:
        from rank_bm25 import BM25Okapi
        from wmx3_corpus import WMX3Corpus

        if not self.sdk_docs:
            raise ValueError("SDK search is available during M6 solving")
        query = query.strip()
        words = sdk_words(query)
        if not words:
            raise ValueError("Provide a task description or SDK symbols")
        corpus = WMX3Corpus(Path(self.sdk_docs))
        topics = list(corpus.topics())
        if not topics:
            raise ValueError("The WMX3 SDK contains no searchable topics")
        index = BM25Okapi([sdk_words(f"{topic.title} {topic.path} " * 3 + topic.markdown)
                           for topic in topics])
        queries = [words]
        queries.extend(sdk_words(part) for part in re.split(r"[.;\n]+", query)
                       if len(sdk_words(part)) >= 3)
        selected = {}
        for terms in queries[:7]:
            ranks = sorted(zip(index.get_scores(terms), topics), key=lambda match: (-match[0], match[1].path))
            for score, topic in ranks[:2]:
                if score > 0:
                    selected.setdefault(topic.path, topic)
        hits = [{"path": topic.path, "title": topic.title, "excerpt": topic.markdown[:2200],
                 "sha256": sha256((corpus.root / topic.path).read_bytes()).hexdigest()}
                for topic in list(selected.values())[:10]]
        result = {"query": query, "hits": hits}
        identity = sha256(query.encode("utf-8")).hexdigest()[:16]
        publish(self.output / "evidence" / f"sdk-search-{identity}.json",
                json.dumps(result, ensure_ascii=False, indent=2) + "\n", replace=True)
        return result

    def workspace_path(self, path: str) -> Path:
        relative = Path(path)
        if (relative.is_absolute() or not relative.parts or
                any(part.startswith(".") for part in relative.parts) or
                "\\" in path or "\x00" in path):
            raise ValueError("Use a relative workspace path with visible file and directory names")
        workspace = self.output / "workspace"
        destination = workspace / relative
        if not destination.resolve().is_relative_to(workspace):
            raise ValueError("The file must stay within this run's workspace")
        return destination

    def write_workspace_file(self, path: str, content: str, overwrite: bool = False) -> dict:
        destination = self.workspace_path(path)
        data = content.encode("utf-8")
        if len(data) > 64 * 1024:
            raise ValueError("Workspace text writes are limited to 64 KiB")
        destination.parent.mkdir(parents=True, exist_ok=True)
        publish(destination, data, replace=overwrite)
        return {"file": destination.relative_to(self.output).as_posix(),
                "bytes": len(data), "sha256": sha256(data).hexdigest()}

    def read_workspace_file(self, path: str) -> dict:
        destination = self.workspace_path(path)
        with destination.open(encoding="utf-8") as stream:
            content = stream.read(12 * 1024 + 1)
        return {"file": destination.relative_to(self.output).as_posix(), "content": content[:12 * 1024],
                "truncated": len(content) > 12 * 1024}

    def task_directory(self, run: str, task_id: int) -> Path:
        if run not in self.runs or type(task_id) is not int or task_id < 1:
            raise ValueError("Use a configured run label and a positive integer task ID")
        root = self.runs[run]
        path = root / f"task{task_id}"
        if path.is_symlink() or not path.is_dir():
            raise FileNotFoundError(f"{run} has no task{task_id} directory")
        return path

    def evidence_path(self, evidence_id: str) -> Path:
        if not EVIDENCE_ID.fullmatch(evidence_id):
            raise ValueError(f"Invalid evidence ID: {evidence_id!r}")
        return self.output / "evidence" / f"{evidence_id}.json"

    def task_input(self, run: str, task_id: int) -> Path | None:
        if self.selected_task_id is not None and task_id != self.selected_task_id:
            raise ValueError(f"This request is for task {self.selected_task_id}")
        if not self.runs and run == REFERENCE_RUN and type(task_id) is int and task_id > 0:
            source(self.dataset, f"{task_id}_Task.json")
            return None
        return self.task_directory(run, task_id)

    def read_traces(self, task_id: int, execution: dict, execution_source: dict | None):
        from ..mceval_metrics import read_normalized_log, select_returned_log_content

        inputs, references, notes = {}, {"reference": None, "candidate": None}, {}
        reference_name = f"{task_id}_CanonicalCode_log.txt"
        try:
            path = source(self.dataset, reference_name)
            raw = path.read_bytes()
        except OSError as error:
            notes["reference"] = str(error)
        else:
            inputs["reference"] = raw
            references["reference"] = {"path": str(path), "sha256": sha256(raw).hexdigest()}
        if execution_source is None:
            notes["candidate"] = "No candidate execution report is available."
        else:
            try:
                inputs["candidate"] = select_returned_log_content(execution)
                references["candidate"] = execution_source
            except ValueError as error:
                notes["candidate"] = str(error)

        frames = {}
        for label, content in inputs.items():
            try:
                frame = read_normalized_log(content)
                if frame.empty or "CYCLE" not in frame:
                    raise ValueError("The trace has no recorded cycles")
            except (OSError, ValueError) as error:
                notes[label] = str(error)
            else:
                frames[label] = frame
        return frames, references, notes

    def save_evidence(self, evidence_id: str, data: dict) -> dict:
        path = self.evidence_path(evidence_id)
        if not path.exists():
            publish(path, json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
        return {"evidence_id": evidence_id, "file": path.relative_to(self.output).as_posix()}

    def compare_runs(self) -> dict:
        saved = self.evidence_path("comparison")
        if saved.exists():
            comparison, _ = read_record(self.output, "evidence/comparison.json")
        else:
            comparison = self.read_comparison()
        handle = self.save_evidence("comparison", comparison)
        return {
            **handle, "scope": comparison["scope"], "task_count": len(comparison["task_ids"]),
            "task_ids_preview": comparison["task_ids"][:20], "runs": comparison["runs"],
            "disagreement_task_ids_preview": comparison["disagreements"][:20],
        }

    def read_comparison(self) -> dict:
        if not self.runs:
            raise ValueError("Provide saved runs to compare outcomes")
        available = {name: task_ids(path) for name, path in self.runs.items()}
        matched_ids = set.intersection(*available.values())
        if self.selected_task_id is not None:
            matched_ids.intersection_update({self.selected_task_id})
        matched = sorted(matched_ids)
        if not matched:
            raise ValueError("The configured runs have no task IDs in common")
        aggregate = {}
        rows = {task_id: {} for task_id in matched}
        for label, ids in available.items():
            counts = {metric: dict.fromkeys(("pass", "fail", "insufficient_evidence", "unknown"), 0)
                      for metric in METRICS}
            for task_id in matched:
                outcomes, refs, _, _ = read_task(self.task_directory(label, task_id))
                rows[task_id][label] = {"outcomes": outcomes, "sources": refs}
                for metric, outcome in outcomes.items():
                    counts[metric][outcome] += 1
            aggregate[label] = {"matched": len(matched), "excluded": len(ids) - len(matched), "counts": counts}
        return {
            "kind": "comparison",
            "scope": "Task IDs are matched across the supplied runs. Cross-run comparisons require the same benchmark revision. "
                     "Build, process execution and independent semantic review are separate outcomes.",
            "task_ids": matched, "runs": aggregate, "rows": rows,
            "disagreements": [task_id for task_id, row in rows.items()
                              if any({item["outcomes"][metric] for item in row.values()} >= {"pass", "fail"}
                                     for metric in METRICS)],
        }

    def get_task_evidence(self, run: str, task_id: int) -> dict:
        task = self.task_input(run, task_id)
        evidence_id = f"task-{run}-{task_id}"
        path = self.evidence_path(evidence_id)
        if path.exists():
            data, _ = read_record(self.output, path.relative_to(self.output).as_posix())
        else:
            outcomes, refs, execution, review = read_task(task)
            question, refs["task_definition"] = read_record(self.dataset, f"{task_id}_Task.json")
            refs["generated_code"] = None
            refs["solution"] = None
            if task is not None:
                try:
                    program_path = source(task, "Program.cpp")
                except FileNotFoundError:
                    pass
                else:
                    refs["generated_code"] = {"path": str(program_path), "sha256": sha256(program_path.read_bytes()).hexdigest()}
                submission, submission_source = read_record(task, "submission.json")
                if submission_source:
                    solution_path = source(task, "Solution.cpp")
                    solution_hash = sha256(solution_path.read_bytes()).hexdigest()
                    if (submission.get("task_id") != task_id or solution_hash != submission.get("solution_sha256")
                            or (refs["task_definition"] or {}).get("sha256") != submission.get("task_definition_sha256")
                            or (refs["generated_code"] or {}).get("sha256") != submission.get("program_sha256")):
                        raise ValueError("Task definition or candidate source does not match the submission record")
                    refs["solution"] = {"path": str(solution_path), "sha256": solution_hash}
                    refs["submission"] = submission_source
            frames, trace_sources, trace_notes = self.read_traces(task_id, execution, refs["execution_report"])
            refs["traces"] = trace_sources
            metrics = execution.get("mceval_metrics") or {}
            data = {"kind": "task", "run": run, "task_id": task_id, "outcomes": outcomes,
                    "instruction": str(question.get("Instruction") or "")[:1600],
                    "trajectory_check": {key: metrics[key] for key in (
                        "passed", "endpoint_ok", "dtw_zero", "dtw_distances", "reason") if key in metrics},
                    "traces": {label: summarize_trace(frame) for label, frame in frames.items()},
                    "trace_notes": trace_notes,
                    "review_reason": str(review.get("reason") or "")[:1600],
                    "review_limitations": [str(x)[:350] for x in (review.get("limitations") or [])[:5]],
                    "error_kind": execution.get("error_kind"),
                    "error": str(execution.get("error") or "")[:800],
                    "sources": refs}
            for stage in ("build", "run"):
                stage_result = execution.get(stage) or {}
                data[f"{stage}_stderr_tail"] = str(stage_result.get("stderr") or "")[-900:]
            if outcomes["build"] == "fail":
                data["compile_diagnostic"] = first_compiler_diagnostic(execution["build"])
                data["execution_skipped_after_build"] = execution.get("run") is None
            data["run_stdout_tail"] = str((execution.get("run") or {}).get("stdout") or "")[-900:]
        return {**self.save_evidence(evidence_id, data), **{key: value for key, value in data.items() if key != "sources"}}

    def plot_trace(self, run: str, task_id: int, signal: str | None = None,
                   x_signal: str | None = None, signals: list[str] | None = None) -> dict:
        from matplotlib import pyplot as plt
        import numpy as np
        import pandas as pd

        task = self.task_input(run, task_id)
        if signals is not None and (not isinstance(signals, list) or signal is not None or x_signal is not None
                                    or not 1 <= len(signals) <= 4
                                    or any(not isinstance(name, str) or not name for name in signals)
                                    or len(set(signals)) != len(signals)):
            raise ValueError("Choose one to four distinct signals for the shared-cycle plot")
        parameters = [run, task_id, signal]
        if x_signal is not None:
            parameters.append(x_signal)
        if signals is not None:
            parameters.append(signals)
        plot_key = sha256(json.dumps(parameters).encode()).hexdigest()[:16]
        evidence_id = f"trace-{plot_key}"
        evidence = self.evidence_path(evidence_id)
        if evidence.exists():
            data, _ = read_record(self.output, evidence.relative_to(self.output).as_posix())
            source(self.output, data["figure"])
            return {**self.save_evidence(evidence_id, data), **{key: value for key, value in data.items() if key != "sources"}}

        execution, execution_source = read_record(task, EXECUTION) if task is not None else ({}, None)
        frames, references, trace_notes = self.read_traces(task_id, execution, execution_source)
        candidate_issue = trace_notes.get("candidate")
        if not frames:
            raise ValueError("No usable reference or candidate trace is available")
        options = set().union(*(frame.columns for frame in frames.values()))
        commanded = sorted(c for c in options if re.fullmatch(r"CMDPOS\d+", c))
        io_signals = sorted(c for c in options if DIGITAL_SIGNAL.fullmatch(c))
        selected = signals if signals is not None else ([signal] if signal else (commanded or io_signals)[:4])
        if not selected or any(name not in options or name == "CYCLE" for name in selected):
            raise ValueError(f"Choose a recorded signal from {sorted(options - {'CYCLE'})}")
        if x_signal is not None:
            if signal is None or x_signal == signal or x_signal not in options or x_signal == "CYCLE":
                raise ValueError("Choose two distinct recorded signals for a signal-to-signal plot")
            if not any({x_signal, signal}.issubset(frame.columns) for frame in frames.values()):
                raise ValueError("No trace records both selected signals")

        figure_rel = f"figures/{evidence_id}.png"
        x_axis = x_signal or "Cycle offset from the first recorded sample in each log"
        figure_size = (7, 6) if x_signal else (9, 2.4 * len(selected) + 1)
        fig, axes = plt.subplots(len(selected), 1, squeeze=False, sharex=True,
                                 figsize=figure_size, layout="constrained")
        try:
            records = {}
            for label, frame in frames.items():
                if frame.empty or "CYCLE" not in frame:
                    raise ValueError(f"{label} trace has no recorded cycles")
                cycles = pd.to_numeric(frame["CYCLE"], errors="raise").to_numpy(dtype=float)
                if not np.isfinite(cycles).all() or not (np.diff(cycles) > 0).all():
                    raise ValueError(f"{label} trace cycles must be finite and strictly increasing")
                horizontal = cycles - cycles[0]
                if x_signal is not None:
                    if x_signal not in frame:
                        records[label] = {"samples": len(cycles), "signals": []}
                        continue
                    horizontal = pd.to_numeric(frame[x_signal], errors="raise").to_numpy(dtype=float)
                    if not np.isfinite(horizontal).all():
                        raise ValueError(f"{label} signal {x_signal} contains invalid samples")
                plotted = []
                for axis, name in zip(axes[:, 0], selected):
                    axis.set_ylabel(name)
                    if name not in frame:
                        continue
                    values = pd.to_numeric(frame[name], errors="raise").to_numpy(dtype=float)
                    if not np.isfinite(values).all():
                        raise ValueError(f"{label} signal {name} contains invalid samples")
                    use_step = not x_signal and DIGITAL_SIGNAL.fullmatch(name)
                    plot = axis.step if use_step else axis.plot
                    style = {"color": "#8caac3", "linewidth": 2.5} if label == "reference" else {
                        "color": "#0c4277", "linewidth": 1.7, "linestyle": "--",
                    }
                    if use_step:
                        style["where"] = "post"
                    plot(horizontal, values, label=label.capitalize(), marker="o" if len(cycles) == 1 else None, **style)
                    axis.grid(alpha=0.2)
                    axis.legend(loc="best")
                    plotted.append(name)
                records[label] = {"samples": len(cycles), "signals": plotted}
            axes[-1, 0].set_xlabel(x_axis)
            if x_signal and all(re.fullmatch(r"CMDPOS\d+", name) for name in (x_signal, signal)):
                axes[0, 0].set_aspect("equal", adjustable="datalim")
            shown = " / ".join(label for label, record in records.items() if record["signals"])
            fig.suptitle(f"Task {task_id} · {run} · {shown} log")
            with BytesIO() as stream:
                fig.savefig(stream, format="png", dpi=150)
                png = stream.getvalue()
                publish(self.output / figure_rel, png, replace=True)
        finally:
            plt.close(fig)
        if "candidate" in records and not records["candidate"]["signals"]:
            candidate_issue = "The saved candidate log does not contain the selected signal(s)."
        data = {"kind": "trace", "run": run, "task_id": task_id, "figure": figure_rel,
                "figure_sha256": sha256(png).hexdigest(),
                "series": records, "sources": references, "candidate_note": candidate_issue,
                "x_axis": x_axis}
        return {**self.save_evidence(evidence_id, data), **{key: value for key, value in data.items() if key != "sources"}}

    def plot_comparison(self, metric: str, unit: str = "count") -> dict:
        from . import comparison_chart

        if metric not in METRIC_TITLES or unit not in ("count", "percent"):
            raise ValueError("Select a supported comparison metric and unit")
        evidence_id = f"chart-{metric}-{unit}"
        record_path = self.evidence_path(evidence_id).relative_to(self.output).as_posix()
        saved, info = read_record(self.output, record_path)
        if info is not None:
            return {**self.save_evidence(evidence_id, saved), **saved}

        comparison = self.compare_runs()
        chart_data = {"title": METRIC_TITLES[metric], "unit": unit, "runs": {
            label: {"matched": row["matched"], "counts": row["counts"][metric]}
            for label, row in comparison["runs"].items()
        }}
        relative = f"charts/{evidence_id}"
        script = self.write_workspace_file(f"{relative}/plot.py",
                                           Path(comparison_chart.__file__).read_text(encoding="utf-8"), overwrite=True)
        inputs = self.write_workspace_file(f"{relative}/chart_data.json",
                                           json.dumps(chart_data, ensure_ascii=False, indent=2) + "\n", overwrite=True)
        figure = f"figures/{evidence_id}.png"
        with BytesIO() as stream:
            comparison_chart.render_chart(chart_data, stream)
            png = stream.getvalue()
        publish(self.output / figure, png, replace=True)
        data = {"kind": "chart", "title": chart_data["title"], "metric": metric, "unit": unit,
                "figure": figure, "figure_sha256": sha256(png).hexdigest(),
                "script": script, "input_data": inputs, "comparison_evidence_id": comparison["evidence_id"]}
        return {**self.save_evidence(evidence_id, data), **data}

    def render_report(self, title: str, findings: list[dict], workspace_files: list[str] | None = None,
                      primary_figure_id: str | None = None) -> dict:
        files = list(dict.fromkeys(workspace_files or []))
        if not title.strip() or len(title) > 180 or len(findings) > 12 or len(files) > 12:
            raise ValueError("Provide a title of at most 180 characters, up to 12 findings and up to 12 workspace files")
        if not findings and not files:
            raise ValueError("Provide at least one finding or a workspace file")
        evidence = {}
        lines = [f"# {md_text(title)}"]
        if findings:
            lines.extend(["", "## Findings", ""])
        for finding in findings:
            content = finding["text"].strip()
            ids = list(dict.fromkeys(finding["evidence_ids"]))
            if not content or len(content) > 1200 or not 1 <= len(ids) <= 5:
                raise ValueError("Each finding needs text and 1–5 evidence IDs")
            citations = []
            for evidence_id in ids:
                path = self.evidence_path(evidence_id).relative_to(self.output).as_posix()
                data, info = read_record(self.output, path)
                if info is None:
                    raise ValueError(f"Unknown evidence ID: {evidence_id}")
                evidence[evidence_id] = data
                citations.append(f"[{evidence_id}]({quote(path)})")
            lines.append(f"- {md_text(content)} {' · '.join(citations)}")
        for evidence_id, record in evidence.items():
            lines += ["", f"## {evidence_id}", ""]
            if record["kind"] == "comparison":
                lines += [
                    record["scope"], "",
                    "| Run | Metric | Passed | Failed | Insufficient evidence | Unknown | Matched |",
                    "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
                ]
                for label, row in record["runs"].items():
                    for metric, counts in row["counts"].items():
                        values = [counts[key] for key in ("pass", "fail", "insufficient_evidence", "unknown")]
                        lines.append(f"| {label} | {metric} | {' | '.join(map(str, values))} | {row['matched']} |")
            if record["kind"] == "task":
                lines.append(" · ".join(f"{key}: {value}" for key, value in record["outcomes"].items()))
            if record["kind"] in ("trace", "chart"):
                figure = record["figure"]
                path = source(self.output, figure)
                if sha256(path.read_bytes()).hexdigest() != record["figure_sha256"]:
                    raise ValueError(f"Figure has changed since it was generated: {figure}")
                if record["kind"] == "trace":
                    lines.append(f"![Task {record['task_id']} trace]({quote(figure)})")
                    if record["candidate_note"]:
                        lines.extend(["", md_text(record["candidate_note"])])
                else:
                    lines.append(f"![{md_text(record['title'])}]({quote(figure)})")
                    links = []
                    for label, key in (("Plot script", "script"), ("Chart data", "input_data")):
                        item = record[key]
                        path = source(self.output, item["file"])
                        if sha256(path.read_bytes()).hexdigest() != item["sha256"]:
                            raise ValueError(f"Chart artifact has changed since it was generated: {item['file']}")
                        links.append(f"[{label}]({quote(item['file'])})")
                    lines += ["", " · ".join(links)]
        if files:
            lines.extend(["", "## Workspace files", ""])
            for name in files:
                relative = self.workspace_path(name).relative_to(self.output).as_posix()
                source(self.output, relative)
                lines.append(f"- [{md_text(name)}]({quote(relative)})")
        if primary_figure_id and (evidence.get(primary_figure_id) or {}).get("kind") != "trace":
            raise ValueError("The primary figure must be a trajectory cited in the report")
        result = {"report": "report.md", "evidence_ids": list(evidence), "workspace_files": files}
        if self.selected_task_id is not None and len(self.runs) <= 1:
            from .task_pdf import render_task_pdf

            run = next(iter(self.runs), REFERENCE_RUN)
            handle = self.get_task_evidence(run, self.selected_task_id)
            task, _ = read_record(self.output, handle["file"])
            plots = {
                key: row for key, row in evidence.items()
                if row["kind"] == "trace" and row["task_id"] == self.selected_task_id and row["run"] == run
                and (row["series"].get("candidate") or {}).get("signals")
                and row["sources"]["candidate"] == task["sources"]["execution_report"]
            }
            chosen = plots.get(primary_figure_id) or next(iter(plots.values()), None)
            publish(self.output / "report.pdf", render_task_pdf(self.output, title, task, chosen))
            result["pdf"] = "report.pdf"
        publish(self.output / "report.md", "\n".join(lines) + "\n")
        return result


def main() -> None:
    operations = {
        "compare_runs": ReportTools.compare_runs,
        "get_task_evidence": ReportTools.get_task_evidence,
        "plot_trace": ReportTools.plot_trace,
        "plot_comparison": ReportTools.plot_comparison,
        "write_workspace_file": ReportTools.write_workspace_file,
        "read_workspace_file": ReportTools.read_workspace_file,
        "render_report": ReportTools.render_report,
    }
    request = json.loads(sys.stdin.read())
    try:
        tools = ReportTools(request["config"])
        result = operations[request["operation"]](tools, **request["arguments"])
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
