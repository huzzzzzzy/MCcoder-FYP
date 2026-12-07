"""Side-effect-free, single-task MCEVAL log comparison.

The batch reporting script under ``src`` and the online M6 pipeline share this
module so that endpoint, schema, and DTW decisions cannot drift.  Functions in
this module do not write reports, plots, or task artifacts and do not retain
module-level evaluation state.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from io import StringIO
import math
from pathlib import Path
import re
from typing import Any, IO, Mapping, Sequence, TypeAlias

import pandas as pd
from tslearn.metrics import dtw



PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CANONICAL_DIR = (
    PROJECT_ROOT / "datasets" / "unified_tasks"
)
DEFAULT_LOG_FILENAME = "wmx3_task_log.txt"
# Native WMX3 3.7 logs add absolute clock metadata beside CYCLE. These
# timestamps identify a recording; they are not trajectory/IO signals.
LOG_TIMING_METADATA_COLUMNS = frozenset({"TIME", "SYSTEM_TIME"})


def placeholder_io_from_program(task_id: int, canonical_source: LogSource) -> tuple[str, ...]:
    """Trust only explicit empty IO declarations in the reference program.

    A 0.0 address or constant-valued trace alone does not identify a placeholder.
    Missing/unknown program metadata conservatively scores every IO signal.
    """
    if not isinstance(canonical_source, Path):
        return ()
    program = canonical_source.parent / f"{task_id}_Program.cpp"
    if not program.is_file():
        return ()
    text = program.read_text(encoding="utf-8-sig")
    return tuple(
        f"{prefix}_0.0" for declaration, prefix in
        (("IOInputs", "in"), ("IOOutputs", "out"))
        if re.search(r"const\s+std::vector<IoBitAddress>\s+" + declaration + r"\s*\{\s*\}\s*;", text)
    )

LogSource: TypeAlias = Path | str | bytes | IO[str] | pd.DataFrame


class ReturnedLogSelectionError(ValueError):
    """A current WMX3 response has no unambiguous metric log payload."""

    def __init__(self, error_kind: str, message: str) -> None:
        super().__init__(message)
        self.error_kind = error_kind


@dataclass(frozen=True)
class MCEvalMetricVerdict:
    """One complete, JSON-serializable MCEVAL comparison verdict."""

    task_id: int | None
    passed: bool
    logs_valid: bool
    schema_ok: bool
    endpoint_ok: bool
    dtw_zero: bool
    dtw_distances: dict[str, float]
    canonical_columns: list[str]
    candidate_columns: list[str]
    endpoint_mismatches: list[dict[str, Any]]
    failure_kind: str | None
    error_kind: str | None
    reason: str | None

    @property
    def ok(self) -> bool:
        """Protocol-v2 alias for the historical ``passed`` field."""
        return self.passed

    @property
    def expected_columns(self) -> list[str]:
        """Protocol-v2 alias for canonical/expected schema columns."""
        return self.canonical_columns

    @property
    def actual_columns(self) -> list[str]:
        """Protocol-v2 alias for candidate/actual schema columns."""
        return self.candidate_columns

    @property
    def failure_reason(self) -> str | None:
        """Protocol-v2 alias for the historical ``reason`` field."""
        return self.reason

    def to_dict(self) -> dict[str, Any]:
        """Return historical and strict-loop protocol field names."""
        payload = asdict(self)
        payload.update(
            {
                "ok": self.ok,
                "expected_columns": list(self.expected_columns),
                "actual_columns": list(self.actual_columns),
                "failure_reason": self.failure_reason,
            }
        )
        return payload


def normalize_columns(log: pd.DataFrame) -> pd.DataFrame:
    """Exclude native clock metadata, then normalize the signal columns."""
    normalized = log.drop(
        columns=[column for column in log.columns if column in LOG_TIMING_METADATA_COLUMNS]
    ).dropna(axis=1, how="all")
    if len(normalized.columns) == 0:
        return normalized
    first_column = normalized.columns[0]
    sorted_columns = sorted(normalized.columns[1:])
    return normalized[[first_column, *sorted_columns]]


def read_normalized_log(source: LogSource) -> pd.DataFrame:
    """Read one tab-separated log and normalize its column order.

    ``str`` and ``bytes`` inputs are interpreted as complete TSV content.
    Filesystem callers should pass a :class:`~pathlib.Path` explicitly.  A
    DataFrame is copied so callers cannot observe mutations.
    """
    if isinstance(source, pd.DataFrame):
        log = source.copy()
    else:
        if isinstance(source, Path):
            text = source.read_text(encoding="utf-8-sig")
        elif isinstance(source, (bytes, str)):
            text = source
        elif hasattr(source, "read"):
            text = source.read()
        else:
            raise TypeError(
                "MCEVAL log source must be a Path, TSV string/bytes, text stream, "
                "or pandas DataFrame."
            )
        if isinstance(text, bytes):
            text = text.decode("utf-8-sig")
        text = text.lstrip("\ufeff")
        lines = text.splitlines()
        first = next((i for i, line in enumerate(lines) if line.strip()), None)
        if first is not None and lines[first].startswith("META "):
            # Current WMX3 logs precede the TSV with measured cycle metadata.
            # Consume this exact preamble only; never discard trajectory rows.
            match = re.fullmatch(r"META CYCLE_TIME_MS (\S+) INTERRUPTS (\d+)", lines[first])
            if match is None:
                raise ValueError("Unsupported WMX3 log metadata preamble")
            cycle_ms = float(match.group(1))
            if not math.isfinite(cycle_ms) or cycle_ms <= 0:
                raise ValueError("WMX3 log cycle time must be positive and finite")
            header = next((i for i in range(first + 1, len(lines)) if lines[i].strip()), None)
            if header is None or not lines[header].startswith("CYCLE\t"):
                raise ValueError("WMX3 log metadata must be followed by the CYCLE TSV header")
            text = "\n".join(lines[header:])
        log = pd.read_csv(StringIO(text), delimiter="\t")
    return normalize_columns(log)


def validate_log_data(log: pd.DataFrame, label: str) -> str | None:
    """Return a reader-facing issue when a log cannot be compared by DTW."""
    if log.empty:
        return f"{label} log has no rows"
    if len(log.index) < 2:
        return f"{label} log has no samples after the initialization row"

    # Validate every signal, including explicitly unscored placeholders.
    evaluated_columns = list(log.columns[1:])
    if not evaluated_columns:
        return f"{label} log has no evaluated data columns"

    for column in evaluated_columns:
        # Endpoint and DTW both consume the complete series.  The historical
        # evaluator only validated rows after the initialization row, which
        # allowed a malformed first value to escape into ``dtw`` and be
        # misclassified as an evaluator implementation failure.  Validate
        # every value that the metric actually consumes while retaining the
        # historical minimum-length rule above.
        values = pd.to_numeric(log[column], errors="coerce")
        if values.empty:
            return f"{label} column {column!r} has zero samples"
        if values.isna().any():
            return f"{label} column {column!r} contains non-numeric or NaN data"
    return None


def _columns(log: pd.DataFrame | None) -> list[str]:
    if log is None:
        return []
    return [str(column) for column in log.columns]


def _json_scalar(value: Any) -> Any:
    """Convert numpy/pandas scalar values to ordinary JSON-compatible values."""
    if hasattr(value, "item"):
        try:
            return value.item()
        except (TypeError, ValueError):
            pass
    return value


def _failure_verdict(
    *,
    task_id: int | None,
    failure_kind: str,
    error_kind: str,
    reason: str,
    canonical_log: pd.DataFrame | None = None,
    candidate_log: pd.DataFrame | None = None,
) -> MCEvalMetricVerdict:
    return MCEvalMetricVerdict(
        task_id=task_id,
        passed=False,
        logs_valid=False,
        schema_ok=False,
        endpoint_ok=False,
        dtw_zero=False,
        dtw_distances={},
        canonical_columns=_columns(canonical_log),
        candidate_columns=_columns(candidate_log),
        endpoint_mismatches=[],
        failure_kind=failure_kind,
        error_kind=error_kind,
        reason=reason,
    )


def evaluate_log_frames(
    canonical_log: pd.DataFrame,
    candidate_log: pd.DataFrame,
    *,
    task_id: int | None = None,
    canonical_label: str = "Canonical",
    candidate_label: str = "Candidate",
    placeholder_io_columns: Sequence[str] = (),
) -> MCEvalMetricVerdict:
    """Compare normalized or raw log frames without reading or writing files.

    Compatibility note: like the historical batch evaluator, endpoint
    comparison and DTW retain the full series.  The first row is now also
    validated because it participates in DTW. Every real IO address, including
    0.0, is scored. Only explicitly declared template placeholders may be
    excluded from scoring; their values are still validated.
    """
    canonical_log = normalize_columns(canonical_log.copy())
    candidate_log = normalize_columns(candidate_log.copy())
    placeholders = frozenset(placeholder_io_columns)
    if not placeholders <= {"in_0.0", "out_0.0"}:
        raise ValueError("Only explicit template IO placeholders may be unscored")

    issue = validate_log_data(canonical_log, canonical_label)
    if issue is not None:
        return _failure_verdict(
            task_id=task_id,
            failure_kind="evaluator_infrastructure_error",
            error_kind="canonical_log_invalid",
            reason=issue,
            canonical_log=canonical_log,
            candidate_log=candidate_log,
        )
    issue = validate_log_data(candidate_log, candidate_label)
    if issue is not None:
        return _failure_verdict(
            task_id=task_id,
            failure_kind="candidate_output_error",
            error_kind="candidate_log_invalid",
            reason=issue,
            canonical_log=canonical_log,
            candidate_log=candidate_log,
        )

    canonical_columns = _columns(canonical_log)
    candidate_columns = _columns(candidate_log)
    if canonical_columns != candidate_columns:
        return MCEvalMetricVerdict(
            task_id=task_id,
            passed=False,
            logs_valid=True,
            schema_ok=False,
            endpoint_ok=False,
            dtw_zero=False,
            dtw_distances={},
            canonical_columns=canonical_columns,
            candidate_columns=candidate_columns,
            endpoint_mismatches=[],
            failure_kind="metric_validation_error",
            error_kind="log_schema_mismatch",
            reason="Column names not same",
        )

    evaluated_columns = [
        column for column in canonical_log.columns[1:]
        if str(column) not in placeholders
    ]
    if not evaluated_columns:
        return _failure_verdict(
            task_id=task_id, failure_kind="evaluator_infrastructure_error",
            error_kind="no_evaluated_signals", reason="No real signals remain after explicit placeholder exclusion",
            canonical_log=canonical_log, candidate_log=candidate_log,
        )
    endpoint_mismatches: list[dict[str, Any]] = []
    for column in evaluated_columns:
        canonical_value = canonical_log[column].iloc[-1]
        candidate_value = candidate_log[column].iloc[-1]
        if canonical_value != candidate_value:
            endpoint_mismatches.append(
                {
                    "column": str(column),
                    "canonical": _json_scalar(canonical_value),
                    "candidate": _json_scalar(candidate_value),
                }
            )

    dtw_distances: dict[str, float] = {}
    try:
        for column in evaluated_columns:
            dtw_distances[str(column)] = float(
                dtw(canonical_log[column], candidate_log[column])
            )
    except Exception as exc:
        return MCEvalMetricVerdict(
            task_id=task_id,
            passed=False,
            logs_valid=False,
            schema_ok=True,
            endpoint_ok=not endpoint_mismatches,
            dtw_zero=False,
            dtw_distances=dtw_distances,
            canonical_columns=canonical_columns,
            candidate_columns=candidate_columns,
            endpoint_mismatches=endpoint_mismatches,
            failure_kind="evaluator_infrastructure_error",
            error_kind="dtw_evaluation_error",
            reason=f"Unable to calculate DTW: {type(exc).__name__}: {exc}",
        )

    endpoint_ok = not endpoint_mismatches
    dtw_zero = all(distance == 0 for distance in dtw_distances.values())
    passed = endpoint_ok and dtw_zero
    if not endpoint_ok:
        error_kind = "endpoint_mismatch"
        reason = "One or more final evaluated values differ"
    elif not dtw_zero:
        error_kind = "dtw_nonzero"
        reason = "One or more evaluated trajectories have non-zero DTW"
    else:
        error_kind = None
        reason = None

    return MCEvalMetricVerdict(
        task_id=task_id,
        passed=passed,
        logs_valid=True,
        schema_ok=True,
        endpoint_ok=endpoint_ok,
        dtw_zero=dtw_zero,
        dtw_distances=dtw_distances,
        canonical_columns=canonical_columns,
        candidate_columns=candidate_columns,
        endpoint_mismatches=endpoint_mismatches,
        failure_kind=None if passed else "metric_validation_error",
        error_kind=error_kind,
        reason=reason,
    )


def canonical_log_path(
    task_id: int,
    *,
    canonical_dir: Path = DEFAULT_CANONICAL_DIR,
) -> Path:
    """Resolve the canonical runtime-log path for one benchmark task."""
    return (
        Path(canonical_dir).expanduser().resolve()
        / f"{int(task_id)}_CanonicalCode_log.txt"
    )


def _load_canonical_log(
    task_id: int,
    canonical_source: LogSource,
) -> tuple[pd.DataFrame | None, MCEvalMetricVerdict | None]:
    """Read and validate canonical input before inspecting candidate output."""
    if isinstance(canonical_source, Path) and not canonical_source.is_file():
        return None, _failure_verdict(
            task_id=int(task_id),
            failure_kind="evaluator_infrastructure_error",
            error_kind="canonical_log_missing",
            reason=f"Canonical runtime log missing: {canonical_source}",
        )
    try:
        canonical_frame = read_normalized_log(canonical_source)
    except Exception as exc:
        return None, _failure_verdict(
            task_id=int(task_id),
            failure_kind="evaluator_infrastructure_error",
            error_kind="canonical_log_unreadable",
            reason=f"Unable to read canonical log: {type(exc).__name__}: {exc}",
        )

    issue = validate_log_data(canonical_frame, "Canonical")
    if issue is not None:
        return None, _failure_verdict(
            task_id=int(task_id),
            failure_kind="evaluator_infrastructure_error",
            error_kind="canonical_log_invalid",
            reason=issue,
            canonical_log=canonical_frame,
        )
    return canonical_frame, None


def _configured_inputs(
    config: Mapping[str, Any] | None,
    *,
    canonical_dir: Path,
    candidate_label: str,
) -> tuple[Path, str]:
    """Resolve supported config fields consistently for both entry points."""
    if config is not None and not isinstance(config, Mapping):
        raise TypeError("MCEVAL metric config must be a mapping or None.")
    if config:
        configured_dir = config.get("canonical_dir")
        if configured_dir is not None:
            canonical_dir = Path(configured_dir)
        configured_label = config.get("candidate_label")
        if configured_label is not None:
            candidate_label = str(configured_label)
    return Path(canonical_dir), candidate_label


def select_returned_log_content(
    wmx3_run: Mapping[str, Any] | None,
    *,
    log_filename: str = DEFAULT_LOG_FILENAME,
) -> str | bytes:
    """Select a log payload produced by the current WMX3 attempt only.

    A returned log whose relative-path basename exactly matches
    ``log_filename`` wins.  Otherwise a single returned log is accepted.  A
    ``local_path`` is deliberately never read because it may name an artifact
    left by an earlier candidate in the same task directory.
    """
    run = wmx3_run if isinstance(wmx3_run, Mapping) else {}
    raw_logs = run.get("logs")
    logs = [entry for entry in raw_logs if isinstance(entry, Mapping)] \
        if isinstance(raw_logs, list) else []
    requested_name = Path(str(log_filename).replace("\\", "/")).name
    exact = [
        entry
        for entry in logs
        if Path(str(entry.get("relative_path") or "").replace("\\", "/")).name
        == requested_name
    ]
    selected = exact if exact else logs
    if not selected:
        raise ReturnedLogSelectionError(
            "candidate_log_missing",
            "Current WMX3 attempt returned no text/CSV/log artifact content.",
        )
    if len(selected) != 1:
        category = (
            f"matching {requested_name!r}" if exact else "available"
        )
        raise ReturnedLogSelectionError(
            "candidate_log_ambiguous",
            f"Current WMX3 attempt returned {len(selected)} {category} logs.",
        )
    content = selected[0].get("content")
    if not isinstance(content, (str, bytes)) or not content:
        raise ReturnedLogSelectionError(
            "candidate_log_missing",
            "Current WMX3 log entry has no in-response content; local_path is "
            "not used because it may be stale.",
        )
    return content


def evaluate_task_log(
    task_id: int,
    candidate_log: LogSource,
    canonical_log: LogSource | None = None,
    config: Mapping[str, Any] | None = None,
    *,
    canonical_dir: Path = DEFAULT_CANONICAL_DIR,
    candidate_label: str = "Candidate",
    placeholder_io_columns: Sequence[str] | None = None,
) -> MCEvalMetricVerdict:
    """Evaluate one candidate log against the canonical log for ``task_id``.

    This is the online pipeline entry point.  It performs no persistence and
    returns failures as structured verdicts rather than raising for ordinary
    missing or malformed evaluation inputs.
    """
    canonical_dir, candidate_label = _configured_inputs(
        config,
        canonical_dir=canonical_dir,
        candidate_label=candidate_label,
    )

    canonical_source: LogSource = (
        canonical_log
        if canonical_log is not None
        else canonical_log_path(task_id, canonical_dir=canonical_dir)
    )
    canonical_frame, canonical_failure = _load_canonical_log(
        task_id,
        canonical_source,
    )
    if canonical_failure is not None:
        return canonical_failure
    assert canonical_frame is not None

    if isinstance(candidate_log, Path) and not candidate_log.is_file():
        return _failure_verdict(
            task_id=int(task_id),
            failure_kind="candidate_output_error",
            error_kind="candidate_log_missing",
            reason=f"Candidate runtime log missing: {candidate_log}",
            canonical_log=canonical_frame,
        )
    try:
        candidate_frame = read_normalized_log(candidate_log)
    except Exception as exc:
        return _failure_verdict(
            task_id=int(task_id),
            failure_kind="candidate_output_error",
            error_kind="candidate_log_unreadable",
            reason=f"Unable to read candidate log: {type(exc).__name__}: {exc}",
            canonical_log=canonical_frame,
        )

    return evaluate_log_frames(
        canonical_frame,
        candidate_frame,
        task_id=int(task_id),
        canonical_label="Canonical",
        candidate_label=candidate_label,
        placeholder_io_columns=(placeholder_io_from_program(task_id, canonical_source)
                                if placeholder_io_columns is None else placeholder_io_columns),
    )


def evaluate_wmx3_run_log(
    task_id: int,
    wmx3_run: Mapping[str, Any] | None,
    canonical_log: LogSource | None = None,
    config: Mapping[str, Any] | None = None,
    *,
    canonical_dir: Path = DEFAULT_CANONICAL_DIR,
    log_filename: str = DEFAULT_LOG_FILENAME,
) -> MCEvalMetricVerdict:
    """Evaluate the runtime log embedded in one current WMX3 attempt result."""
    canonical_dir, candidate_label = _configured_inputs(
        config,
        canonical_dir=canonical_dir,
        candidate_label="Returned WMX3",
    )
    canonical_source: LogSource = (
        canonical_log
        if canonical_log is not None
        else canonical_log_path(task_id, canonical_dir=canonical_dir)
    )
    canonical_frame, canonical_failure = _load_canonical_log(
        task_id,
        canonical_source,
    )
    if canonical_failure is not None:
        return canonical_failure
    assert canonical_frame is not None

    try:
        candidate_log = select_returned_log_content(
            wmx3_run,
            log_filename=log_filename,
        )
    except ReturnedLogSelectionError as exc:
        return _failure_verdict(
            task_id=int(task_id),
            failure_kind="candidate_output_error",
            error_kind=exc.error_kind,
            reason=str(exc),
            canonical_log=canonical_frame,
        )
    return evaluate_task_log(
        task_id,
        candidate_log,
        canonical_frame,
        None,
        canonical_dir=canonical_dir,
        candidate_label=candidate_label,
        placeholder_io_columns=placeholder_io_from_program(task_id, canonical_source),
    )
