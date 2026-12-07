"""Extract the four task-owned code sections from a completed M4 program."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re
from typing import Any


SECTION_NAMES = (
    "TASK_INCLUDES",
    "TASK_METADATA",
    "TASK_MEMBERS",
    "TASK_BODY",
)
MAX_IMPLEMENTATION_UTF8_BYTES = 24_000
_SHA256 = re.compile(r"^[0-9a-f]{64}$")


def _sha256(raw: bytes) -> str:
    return sha256(raw).hexdigest()


def extract_task_sections(program: str) -> dict[str, str]:
    """Return exact code between each task marker, rejecting ambiguous input."""
    sections: dict[str, str] = {}
    previous_end = -1
    for name in SECTION_NAMES:
        pattern = re.compile(
            rf"^[ \t]*// <{name}>[ \t]*\r?\n"
            rf"(?P<body>.*?)"
            rf"^[ \t]*// </{name}>[ \t]*(?:\r?\n|\Z)",
            re.MULTILINE | re.DOTALL,
        )
        matches = list(pattern.finditer(program))
        if len(matches) != 1:
            raise ValueError(f"Program.cpp must contain exactly one {name} section")
        match = matches[0]
        if match.start() < previous_end:
            raise ValueError("Program.cpp task sections are out of order")
        previous_end = match.end()
        sections[name] = match.group("body")
    return sections


def extract_training_sections(program: str) -> tuple[dict[str, str], str]:
    """Recover only a missing MEMBERS end marker at an unambiguous RunTask.

    Some real successful training submissions omitted this comment. The source
    bytes and their hash stay unchanged; every extracted section remains an
    exact substring of the submitted code. Other missing/duplicate markers and
    ambiguous function boundaries remain errors.
    """
    try:
        return extract_task_sections(program), 'explicit_task_markers'
    except ValueError:
        openings = list(re.finditer(r'^[ \t]*// <TASK_MEMBERS>[ \t]*\r?\n', program, re.MULTILINE))
        endings = list(re.finditer(r'^[ \t]*// </TASK_MEMBERS>[ \t]*$', program, re.MULTILINE))
        functions = list(re.finditer(r'^void RunTask\(\)\s*\{[ \t]*\r?\n(?=\s*// <TASK_BODY>)',
                                     program, re.MULTILINE))
        if len(openings) != 1 or endings or len(functions) != 1 or functions[0].start() <= openings[0].end():
            raise ValueError('Training task section boundary is missing or ambiguous')
        boundary = functions[0].start()
        sections = extract_task_sections(program[:boundary] + '// </TASK_MEMBERS>\n' + program[boundary:])
        if sections['TASK_MEMBERS'] != program[openings[0].end():boundary]:
            raise ValueError('Training MEMBERS extraction differs from submitted source')
        return sections, 'members_end_at_RunTask_definition'


def normalize_implementation(value: Any) -> dict[str, Any]:
    """Validate the JSON representation used by SQLite and Chroma documents."""
    if not isinstance(value, dict) or set(value) != {
        "program_sha256",
        "template_sha256",
        "sections",
    }:
        raise ValueError("implementation must contain hashes and sections")
    program_hash = value.get("program_sha256")
    template_hash = value.get("template_sha256")
    if not isinstance(program_hash, str) or not _SHA256.fullmatch(program_hash):
        raise ValueError("invalid implementation program_sha256")
    if template_hash is not None and (
        not isinstance(template_hash, str) or not _SHA256.fullmatch(template_hash)
    ):
        raise ValueError("invalid implementation template_sha256")
    sections = value.get("sections")
    if not isinstance(sections, dict) or set(sections) != set(SECTION_NAMES):
        raise ValueError("implementation must contain the four ordered task sections")
    if any(not isinstance(sections[name], str) for name in SECTION_NAMES):
        raise ValueError("implementation section code must be text")
    normalized = {
        "program_sha256": program_hash,
        "template_sha256": template_hash,
        "sections": {name: sections[name] for name in SECTION_NAMES},
    }
    size = len(
        json.dumps(
            normalized,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
    )
    if size > MAX_IMPLEMENTATION_UTF8_BYTES:
        raise ValueError(
            f"implementation exceeds {MAX_IMPLEMENTATION_UTF8_BYTES} UTF-8 bytes"
        )
    return normalized


def implementation_from_program(
    program_path: Path,
    template_path: Path | None = None,
) -> dict[str, Any]:
    """Read exact source bytes and build a validated implementation record."""
    program_path = Path(program_path)
    if program_path.is_symlink() or not program_path.is_file():
        raise ValueError(f"unsafe or missing Program.cpp: {program_path}")
    raw = program_path.read_bytes()
    try:
        program = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("Program.cpp is not valid UTF-8") from exc
    template_hash = None
    if template_path is not None:
        template_path = Path(template_path)
        if template_path.is_symlink() or not template_path.is_file():
            raise ValueError(f"unsafe or missing ProgramTemplate.cpp: {template_path}")
        template_hash = _sha256(template_path.read_bytes())
    return normalize_implementation(
        {
            "program_sha256": _sha256(raw),
            "template_sha256": template_hash,
            "sections": extract_task_sections(program),
        }
    )


def successful_task_implementation(session_path: Path) -> dict[str, Any] | None:
    """Find standard task artifacts above a Session and extract successful code."""
    session_path = Path(session_path).expanduser().absolute()
    for directory in session_path.parents:
        success = directory / "result_final_success.txt"
        program = directory / "Program.cpp"
        if success.is_file() and program.is_file():
            template = directory / "ProgramTemplate.cpp"
            return implementation_from_program(
                program,
                template if template.is_file() else None,
            )
    return None
