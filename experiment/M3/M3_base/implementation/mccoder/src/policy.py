"""Read the exact Program.cpp bytes submitted to WMX3."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
from pathlib import Path


DOC_PATHS = (
    "wmx3_kb/grep_docs/api",
    "wmx3_kb/grep_docs/guide",
    "SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt",
)


class ProgramReadError(RuntimeError):
    """Program.cpp cannot be read as a regular UTF-8 source file."""


@dataclass(frozen=True, slots=True)
class ProgramSubmission:
    code: str
    sha256: str
    bytes_count: int


def read_submission(program_path: Path) -> ProgramSubmission:
    """Return the exact regular UTF-8 file that will be sent to WMX3."""
    path = Path(program_path)
    if path.is_symlink():
        raise ProgramReadError("Program.cpp must not be a symbolic link.")
    if not path.is_file():
        raise ProgramReadError("Program.cpp does not exist as a regular file.")
    raw = path.read_bytes()
    try:
        code = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ProgramReadError("Program.cpp is not valid UTF-8.") from exc
    return ProgramSubmission(
        code=code,
        sha256=hashlib.sha256(raw).hexdigest(),
        bytes_count=len(raw),
    )


__all__ = [
    "DOC_PATHS",
    "ProgramReadError",
    "ProgramSubmission",
    "read_submission",
]
