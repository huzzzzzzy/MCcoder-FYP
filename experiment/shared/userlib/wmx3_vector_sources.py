"""Structure-aware WMX3 C++ sample and CHM ingestion.

This module deliberately contains no embedding or vector-store code.  It turns
the two authoritative project inputs into deterministic semantic chunks:

* ``WMX3API_MCEval_Samplecodes_cpp.txt`` is split at its exact ``//````
  delimiter, preserving a stable parent sample id before any child chunking.
* An explicitly supplied archived CHM is extracted to a content-addressed cache and its
  Doxygen HTML is parsed by type, member, overload, enum value, and manual
  section.

Generated navigation/member-list pages are discovery aids, not corpus content.
The CHM table of contents and keyword index are retained as metadata and aliases.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import html
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
from typing import Any, Iterable, Mapping, Sequence
import uuid

from bs4 import BeautifulSoup
from bs4.element import Tag


MANUAL_VERSION = "3.7"
SOURCE_SCHEMA_VERSION = "wmx3_cpp_sources_v1"
SAMPLE_PARSER_VERSION = "wmx3_cpp_samples_v1"
API_PARSER_VERSION = "wmx3_chm_doxygen_api_v1"
GUIDE_PARSER_VERSION = "wmx3_chm_guides_v1"

COLLECTION_SAMPLE = "samples"
COLLECTION_API_SYMBOLS = "api_symbols"
COLLECTION_GUIDES = "guides"
COLLECTION_KEYS = (
    COLLECTION_SAMPLE,
    COLLECTION_API_SYMBOLS,
    COLLECTION_GUIDES,
)

# Static indexes live together; M1 and Harness retain their own index formats.
WORKSPACE_ROOT = Path(__file__).resolve().parents[3]
VECTOR_DATABASE_ROOT = WORKSPACE_ROOT / "experiment/shared/vector_database"
DEFAULT_VECTOR_DATABASE_PATH = VECTOR_DATABASE_ROOT / "wmx3_knowledge_sdk37_r2"
VECTOR_MARKDOWN_PARSER_VERSION = "wmx3_markdown_token_window"
VECTOR_SOURCE_SCHEMA_VERSION = "wmx3_vector_sources"
VECTOR_MANIFEST_VERSION = "wmx3_vector_database_manifest"
VECTOR_COLLECTION_PREFIX = "wmx3"

MetadataValue = str | int | float | bool

SAMPLE_DELIMITER_RE = re.compile(r"^\s*//``\s*$")
API_ENTITY_PAGE_RE = re.compile(
    r"^(?:classwmx3_api|structwmx3_api|unionwmx3_api|namespacewmx3_api)"
    r".*\.html$"
)
MANUAL_TOPIC_PREFIXES = ("_w_m_x_d_o_c", "_w_m_x3__p_l_a_t_f_o_r_m")
PARAM_RE = re.compile(
    r"<param\s+name=(?P<q1>[\"'])(?P<name>.*?)(?P=q1)"
    r"\s+value=(?P<q2>[\"'])(?P<value>.*?)(?P=q2)",
    flags=re.IGNORECASE,
)
SITEMAP_OBJECT_RE = re.compile(
    r"<OBJECT\b[^>]*type=[\"']text/sitemap[\"'][^>]*>"
    r"(?P<body>.*?)</OBJECT>",
    flags=re.IGNORECASE | re.DOTALL,
)
ROUGH_TOKEN_RE = re.compile(
    r"[A-Z]+(?=[A-Z][a-z]|\b)|[A-Z]?[a-z]+|[A-Za-z_]\w*|"
    r"\d+(?:\.\d+)?|[\u4e00-\u9fff]|[^\s]",
)


@dataclass(frozen=True)
class SemanticChunk:
    """One independently embedded and stored retrieval unit."""

    collection_key: str
    logical_id: str
    page_content: str
    embedding_text: str
    metadata: dict[str, MetadataValue]


@dataclass(frozen=True)
class SampleParent:
    sample_id: int
    text: str
    start_line: int
    end_line: int
    intent: str
    api_symbols: tuple[str, ...]


@dataclass(frozen=True)
class TocRecord:
    name: str
    local: str
    path: tuple[str, ...]


@dataclass
class ManualIndex:
    toc_records: tuple[TocRecord, ...]
    toc_by_page: dict[str, TocRecord]
    keywords_by_target: dict[str, list[str]]


@dataclass(frozen=True)
class SourceParseResult:
    chunks: tuple[SemanticChunk, ...]
    stats: dict[str, Any]


class TokenCounter:
    """Count model tokens, with a deterministic code-aware offline fallback."""

    def __init__(self, model: str, mode: str = "auto") -> None:
        if mode not in {"auto", "tiktoken", "estimate"}:
            raise ValueError(
                "tokenizer mode must be auto, tiktoken, or estimate"
            )
        self.model = model
        self.mode = mode
        self.backend = "estimate"
        self.fallback_reason = ""
        self._encoding: Any | None = None

        if mode in {"auto", "tiktoken"}:
            try:
                import tiktoken

                try:
                    self._encoding = tiktoken.encoding_for_model(model)
                except KeyError:
                    self._encoding = tiktoken.get_encoding("cl100k_base")
                self.backend = "tiktoken"
            except Exception as exc:
                self.fallback_reason = f"{type(exc).__name__}: {exc}"
                if mode == "tiktoken":
                    raise RuntimeError(
                        "The requested tiktoken tokenizer could not be loaded"
                    ) from exc

    def count(self, text: str) -> int:
        if not text:
            return 0
        if self._encoding is not None:
            return len(self._encoding.encode_ordinary(text))
        # CamelCase components, identifiers, numbers, CJK characters, and
        # punctuation are counted independently.  This intentionally errs on
        # the conservative side for C++ when the exact tokenizer is unavailable.
        return max(1, len(ROUGH_TOKEN_RE.findall(text)))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _single_line(value: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def _truncate(value: str, limit: int) -> str:
    value = value.strip()
    if len(value) <= limit:
        return value
    candidate = value[: limit + 1]
    boundary = max(
        candidate.rfind(mark)
        for mark in ("\n", ". ", "; ", ", ", "。", "；", "，", " ")
    )
    if boundary >= int(limit * 0.6):
        return candidate[:boundary].rstrip() + "…"
    return value[:limit].rstrip() + "…"


def _metadata_text(values: Iterable[str], limit: int = 4000) -> str:
    unique: list[str] = []
    seen: set[str] = set()
    for value in values:
        cleaned = _single_line(value)
        key = cleaned.casefold()
        if cleaned and key not in seen:
            seen.add(key)
            unique.append(cleaned)
    return _truncate(" | ".join(unique), limit)


def _hard_slices(
    text: str,
    *,
    counter: TokenCounter,
    token_limit: int,
) -> list[str]:
    """Last-resort token-bounded slicing with a nearby textual boundary."""
    remaining = text.strip()
    result: list[str] = []
    while remaining:
        if counter.count(remaining) <= token_limit:
            result.append(remaining)
            break

        low = 1
        high = len(remaining)
        best = 1
        while low <= high:
            midpoint = (low + high) // 2
            if counter.count(remaining[:midpoint]) <= token_limit:
                best = midpoint
                low = midpoint + 1
            else:
                high = midpoint - 1

        minimum_boundary = max(1, int(best * 0.65))
        candidate = remaining[:best]
        boundary = max(
            candidate.rfind(mark)
            for mark in ("\n", ";", ",", ". ", " ", "}", ")")
        )
        if boundary >= minimum_boundary:
            best = boundary + 1
        result.append(remaining[:best].strip())
        remaining = remaining[best:].strip()
    return [item for item in result if item]


def _split_oversized_block(
    block: str,
    *,
    counter: TokenCounter,
    token_limit: int,
) -> list[str]:
    block = block.strip()
    if not block:
        return []
    if counter.count(block) <= token_limit:
        return [block]

    fenced = block.startswith("```") and block.rstrip().endswith("```")
    if fenced:
        first_newline = block.find("\n")
        opener = block[:first_newline] if first_newline >= 0 else "```"
        body = block[first_newline + 1 :].rstrip()
        if body.endswith("```"):
            body = body[:-3].rstrip()
        fence_cost = counter.count(opener + "\n\n```") + 8
        pieces = _split_oversized_block(
            body,
            counter=counter,
            token_limit=max(32, token_limit - fence_cost),
        )
        return [f"{opener}\n{piece}\n```" for piece in pieces]

    split_candidates: tuple[tuple[str, bool], ...] = (
        ("\n\n", False),
        ("\n", False),
        ("; ", True),
        (", ", True),
        (". ", True),
        (" ", True),
    )
    for separator, restore_separator in split_candidates:
        raw_parts = block.split(separator)
        if len(raw_parts) <= 1:
            continue
        parts = [
            part + (separator.strip() if restore_separator and index < len(raw_parts) - 1 else "")
            for index, part in enumerate(raw_parts)
            if part.strip()
        ]
        if len(parts) <= 1:
            continue

        result: list[str] = []
        current = ""
        joiner = "\n" if separator == "\n" else "\n\n"
        for part in parts:
            subparts = (
                _split_oversized_block(
                    part,
                    counter=counter,
                    token_limit=token_limit,
                )
                if counter.count(part) > token_limit
                else [part.strip()]
            )
            for subpart in subparts:
                candidate = (
                    subpart if not current else current + joiner + subpart
                )
                if counter.count(candidate) <= token_limit:
                    current = candidate
                else:
                    if current:
                        result.append(current)
                    current = subpart
        if current:
            result.append(current)
        if result:
            return result

    return _hard_slices(
        block,
        counter=counter,
        token_limit=token_limit,
    )


def _pack_blocks(
    display_header: str,
    embedding_header: str,
    blocks: Sequence[str],
    *,
    counter: TokenCounter,
    target_tokens: int,
    max_tokens: int,
) -> list[str]:
    header_tokens = max(
        counter.count(display_header),
        counter.count(embedding_header),
    )
    # Reserve room for "Part n/N" and separators after packing.
    max_body_tokens = max_tokens - header_tokens - 40
    target_body_tokens = min(
        target_tokens - header_tokens - 40,
        max_body_tokens,
    )
    if max_body_tokens < 64:
        raise ValueError("Chunk header leaves insufficient room for content")
    target_body_tokens = max(64, target_body_tokens)

    atomic: list[str] = []
    for block in blocks:
        atomic.extend(
            _split_oversized_block(
                block,
                counter=counter,
                token_limit=max_body_tokens,
            )
        )

    if not atomic:
        return [""]

    bodies: list[str] = []
    current = ""
    for block in atomic:
        candidate = block if not current else current + "\n\n" + block
        if current and counter.count(candidate) > target_body_tokens:
            bodies.append(current)
            current = block
        else:
            current = candidate
    if current:
        bodies.append(current)
    return bodies


def make_semantic_chunks(
    *,
    collection_key: str,
    logical_id: str,
    display_header: str,
    embedding_header: str,
    blocks: Sequence[str],
    base_metadata: Mapping[str, MetadataValue],
    counter: TokenCounter,
    target_tokens: int,
    max_tokens: int,
) -> list[SemanticChunk]:
    if collection_key not in COLLECTION_KEYS:
        raise ValueError(f"Unsupported collection key: {collection_key}")
    bodies = _pack_blocks(
        display_header,
        embedding_header,
        blocks,
        counter=counter,
        target_tokens=target_tokens,
        max_tokens=max_tokens,
    )
    part_count = len(bodies)
    chunks: list[SemanticChunk] = []
    for part_index, body in enumerate(bodies, start=1):
        part_label = (
            f"Part: {part_index}/{part_count}" if part_count > 1 else ""
        )
        display_parts = [display_header]
        embedding_parts = [embedding_header]
        if part_label:
            display_parts.append(part_label)
            embedding_parts.append(part_label)
        if body:
            display_parts.append(body)
            embedding_parts.append(body)
        page_content = "\n\n".join(display_parts).strip()
        embedding_text = "\n\n".join(embedding_parts).strip()
        token_count = counter.count(embedding_text)
        if token_count > max_tokens:
            raise ValueError(
                f"Embedding chunk exceeds {max_tokens} tokens: "
                f"{logical_id} part {part_index} has {token_count}"
            )
        metadata = {
            **dict(base_metadata),
            "part_index": part_index,
            "part_count": part_count,
            "chunk_length": len(page_content),
            "embedding_token_count": token_count,
            "tokenizer_backend": counter.backend,
        }
        chunks.append(
            SemanticChunk(
                collection_key=collection_key,
                logical_id=logical_id,
                page_content=page_content,
                embedding_text=embedding_text,
                metadata=metadata,
            )
        )
    return chunks


def _comment_text(line: str) -> str:
    match = re.match(r"^\s*//\s?(.*)$", line)
    return match.group(1).strip() if match else ""


def _sample_intent(text: str) -> str:
    comments = [
        value
        for line in text.splitlines()
        if (value := _comment_text(line))
        and value != "``"
        and not value.startswith("Source correction:")
    ]
    if not comments:
        return "WMX3 C++ sample"

    explicit = [
        value
        for value in comments
        if re.search(r"\bWrite\s+C\+\+\s+code\b", value, re.IGNORECASE)
    ]
    if explicit:
        return _truncate(" ".join(explicit), 1400)

    examples: list[str] = []
    for index, value in enumerate(comments):
        if "example is as follows" in value.casefold():
            for candidate in comments[index + 1 : index + 4]:
                if candidate and "parameter" not in candidate.casefold():
                    examples.append(candidate)
                    break
        if len(examples) >= 6:
            break
    if examples:
        return _truncate(" ".join(examples), 1400)

    informative = [
        value
        for value in comments
        if not re.match(
            r"^(parameter|description|input type|output type|enumerator)\b",
            value,
            re.IGNORECASE,
        )
    ]
    return _truncate(" ".join((informative or comments)[:8]), 1400)


def _sample_api_symbols(text: str) -> tuple[str, ...]:
    symbols: list[str] = []
    seen: set[str] = set()

    def add(value: str) -> None:
        if value.startswith("std::"):
            return
        key = value.casefold()
        if value and key not in seen:
            seen.add(key)
            symbols.append(value)

    for match in re.finditer(
        r"\b[A-Za-z_]\w*(?:::[A-Za-z_]\w*)+\b",
        text,
    ):
        add(match.group(0))
    for match in re.finditer(
        r"(?:->|\.|::)([A-Za-z_]\w*)\s*\(",
        text,
    ):
        add(match.group(1))
    return tuple(symbols[:120])


def parse_sample_parents(
    source_path: Path,
    *,
    expected_sample_count: int | None = 145,
) -> tuple[SampleParent, ...]:
    if not source_path.is_file():
        raise FileNotFoundError(f"Sample source not found: {source_path}")
    lines = source_path.read_text(
        encoding="utf-8-sig",
        errors="strict",
    ).splitlines()
    parents: list[SampleParent] = []
    block_start = 0
    delimiter_count = 0

    def append_parent(block_end: int) -> None:
        nonlocal block_start
        start = block_start
        end = block_end
        while start < end and not lines[start].strip():
            start += 1
        while end > start and not lines[end - 1].strip():
            end -= 1
        if start >= end:
            return
        sample_text = "\n".join(lines[start:end]).strip()
        parents.append(
            SampleParent(
                sample_id=len(parents) + 1,
                text=sample_text,
                start_line=start + 1,
                end_line=end,
                intent=_sample_intent(sample_text),
                api_symbols=_sample_api_symbols(sample_text),
            )
        )

    for line_index, line in enumerate(lines):
        if SAMPLE_DELIMITER_RE.fullmatch(line):
            delimiter_count += 1
            append_parent(line_index)
            block_start = line_index + 1
    append_parent(len(lines))

    if delimiter_count == 0:
        raise ValueError(f"No //`` sample delimiters found in: {source_path}")
    if expected_sample_count is not None:
        if delimiter_count != expected_sample_count:
            raise ValueError(
                f"Expected {expected_sample_count} sample delimiters, "
                f"found {delimiter_count}"
            )
        if len(parents) != expected_sample_count:
            raise ValueError(
                f"Expected {expected_sample_count} non-empty samples, "
                f"found {len(parents)}"
            )
    return tuple(parents)


def _cpp_line_depths(lines: Sequence[str]) -> tuple[list[int], list[int]]:
    before: list[int] = []
    after: list[int] = []
    depth = 0
    in_block_comment = False
    for line in lines:
        before.append(depth)
        index = 0
        quote: str | None = None
        while index < len(line):
            char = line[index]
            next_char = line[index + 1] if index + 1 < len(line) else ""
            if in_block_comment:
                if char == "*" and next_char == "/":
                    in_block_comment = False
                    index += 2
                else:
                    index += 1
                continue
            if quote is not None:
                if char == "\\":
                    index += 2
                    continue
                if char == quote:
                    quote = None
                index += 1
                continue
            if char == "/" and next_char == "/":
                break
            if char == "/" and next_char == "*":
                in_block_comment = True
                index += 2
                continue
            if char in {'"', "'"}:
                quote = char
                index += 1
                continue
            if char == "{":
                depth += 1
            elif char == "}":
                depth = max(0, depth - 1)
            index += 1
        after.append(depth)
    return before, after


def _sample_structural_blocks(text: str) -> list[str]:
    lines = text.splitlines()
    before, after = _cpp_line_depths(lines)
    blocks: list[str] = []
    current: list[str] = []
    heading_re = re.compile(
        r"^\s*//\s*(?:"
        r"Input type|Output type|Enumerator|Write C\+\+ code|"
        r"Step\s+\d+|Sample\s+\d+|The example is as follows"
        r")\b",
        re.IGNORECASE,
    )

    def flush() -> None:
        if not current:
            return
        value = "\n".join(current).strip()
        current.clear()
        if value:
            blocks.append(f"```cpp\n{value}\n```")

    for index, line in enumerate(lines):
        if current and heading_re.match(line) and before[index] <= 1:
            flush()
        current.append(line)
        if not line.strip() and after[index] <= 1:
            flush()
    flush()
    return blocks


def load_sample_chunks(
    source_path: Path,
    *,
    source_label: str,
    source_sha256: str,
    counter: TokenCounter,
    target_tokens: int,
    max_tokens: int,
    expected_sample_count: int | None = 145,
) -> SourceParseResult:
    parents = parse_sample_parents(
        source_path,
        expected_sample_count=expected_sample_count,
    )
    chunks: list[SemanticChunk] = []
    for parent in parents:
        parent_id = f"sample:{parent.sample_id:04d}"
        api_symbols = _metadata_text(parent.api_symbols)
        display_header = "\n".join(
            (
                f"WMX3 {MANUAL_VERSION} C++ sample",
                f"Sample ID: {parent.sample_id}",
                f"Intent: {parent.intent}",
                f"APIs and types: {api_symbols or 'not statically identified'}",
                f"Source: {source_label}:{parent.start_line}",
            )
        )
        embedding_header = "\n".join(
            (
                f"WMX3 {MANUAL_VERSION} C++ sample {parent.sample_id}",
                f"Task: {parent.intent}",
                f"C++ API symbols: {api_symbols}",
            )
        )
        base_metadata: dict[str, MetadataValue] = {
            "source": source_label,
            "file_name": source_path.name,
            "source_sha256": source_sha256,
            "language": "cpp",
            "manual_version": MANUAL_VERSION,
            "corpus": "sample",
            "doc_kind": "sample",
            "knowledge_source": "wmx3_cpp_samples",
            "chunking_strategy": SAMPLE_PARSER_VERSION,
            "sample_id": parent.sample_id,
            "parent_id": parent_id,
            "start_line": parent.start_line,
            "end_line": parent.end_line,
            "intent": _truncate(parent.intent, 1000),
            "api_symbols": api_symbols,
            "qualified_symbol": parent_id,
            "symbol": f"sample_{parent.sample_id:04d}",
        }
        chunks.extend(
            make_semantic_chunks(
                collection_key=COLLECTION_SAMPLE,
                logical_id=parent_id,
                display_header=display_header,
                embedding_header=embedding_header,
                blocks=_sample_structural_blocks(parent.text),
                base_metadata=base_metadata,
                counter=counter,
                target_tokens=target_tokens,
                max_tokens=max_tokens,
            )
        )

    return SourceParseResult(
        chunks=tuple(chunks),
        stats={
            "source": source_label,
            "source_sha256": source_sha256,
            "sample_count": len(parents),
            "chunk_count": len(chunks),
            "multi_part_samples": sum(
                1
                for count in Counter(
                    int(chunk.metadata["sample_id"]) for chunk in chunks
                ).values()
                if count > 1
            ),
            "max_embedding_tokens": max(
                int(chunk.metadata["embedding_token_count"])
                for chunk in chunks
            ),
        },
    )


def _safe_rmtree(path: Path, *, allowed_parent: Path) -> None:
    resolved = path.resolve()
    parent = allowed_parent.resolve()
    try:
        resolved.relative_to(parent)
    except ValueError as exc:
        raise ValueError(
            f"Refusing to remove path outside cache root: {resolved}"
        ) from exc
    if resolved == parent:
        raise ValueError(f"Refusing to remove cache root itself: {resolved}")
    if resolved.exists():
        shutil.rmtree(resolved)


def _valid_extraction(path: Path, source_sha256: str) -> bool:
    manifest_path = path / "_codex_chm_extraction.json"
    if not manifest_path.is_file():
        return False
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError, json.JSONDecodeError):
        return False
    return (
        manifest.get("source_sha256") == source_sha256
        and (path / "index.hhc").is_file()
        and (path / "index.hhk").is_file()
        and len(list(path.glob("*.html"))) >= 100
    )


def _extractor_command(chm_path: Path, output_directory: Path) -> list[str]:
    extract_chm = shutil.which("extract_chmLib")
    if extract_chm:
        return [extract_chm, str(chm_path), str(output_directory)]
    seven_zip = shutil.which("7zz") or shutil.which("7z")
    if seven_zip:
        return [
            seven_zip,
            "x",
            "-y",
            f"-o{output_directory}",
            str(chm_path),
        ]
    if os.name == "nt":
        html_help = shutil.which("hh.exe")
        if html_help:
            return [
                html_help,
                "-decompile",
                str(output_directory),
                str(chm_path),
            ]
    raise FileNotFoundError(
        "No CHM extractor found. Install extract_chmLib/7-Zip, or pass "
        "--api-html-directory with an extraction of the same CHM."
    )


def extract_chm_cached(
    chm_path: Path,
    *,
    source_sha256: str,
    cache_root: Path,
    force: bool = False,
) -> Path:
    if not chm_path.is_file():
        raise FileNotFoundError(f"CHM source not found: {chm_path}")
    cache_root.mkdir(parents=True, exist_ok=True)
    target = cache_root / source_sha256[:20]
    if not force and _valid_extraction(target, source_sha256):
        return target

    staging = cache_root / (
        f".{source_sha256[:20]}.staging-{uuid.uuid4().hex}"
    )
    staging.mkdir(parents=True, exist_ok=False)
    try:
        command = _extractor_command(chm_path, staging)
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
        if completed.returncode != 0:
            detail = (completed.stderr or completed.stdout).strip()[-2000:]
            raise RuntimeError(
                f"CHM extraction failed with code {completed.returncode}: "
                f"{detail}"
            )
        html_count = len(list(staging.glob("*.html")))
        if not (staging / "index.hhc").is_file():
            raise ValueError("Extracted CHM is missing index.hhc")
        if not (staging / "index.hhk").is_file():
            raise ValueError("Extracted CHM is missing index.hhk")
        if html_count < 100:
            raise ValueError(
                f"Extracted CHM contains too few HTML pages: {html_count}"
            )
        (staging / "_codex_chm_extraction.json").write_text(
            json.dumps(
                {
                    "source": str(chm_path.resolve()),
                    "source_sha256": source_sha256,
                    "html_count": html_count,
                    "extractor": command[0],
                    "schema_version": SOURCE_SCHEMA_VERSION,
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        if target.exists():
            _safe_rmtree(target, allowed_parent=cache_root)
        os.replace(staging, target)
    except Exception:
        _safe_rmtree(staging, allowed_parent=cache_root)
        raise
    return target


def _normalise_local(value: str) -> str:
    value = html.unescape(value).strip().replace("\\", "/").lstrip("/")
    if not value:
        return ""
    page, separator, anchor = value.partition("#")
    page_path = Path(page)
    if page_path.is_absolute() or ".." in page_path.parts:
        return ""
    return page + (separator + anchor if separator else "")


def _object_params(object_body: str) -> dict[str, str]:
    params: dict[str, str] = {}
    for match in PARAM_RE.finditer(object_body):
        params[match.group("name").casefold()] = html.unescape(
            match.group("value")
        )
    return params


def load_manual_index(html_root: Path) -> ManualIndex:
    toc_path = html_root / "index.hhc"
    keyword_path = html_root / "index.hhk"
    if not toc_path.is_file() or not keyword_path.is_file():
        raise FileNotFoundError(
            f"CHM extraction is missing index.hhc/index.hhk: {html_root}"
        )

    toc_records: list[TocRecord] = []
    stack: list[str] = []
    for line in toc_path.read_text(
        encoding="latin-1",
        errors="replace",
    ).splitlines():
        object_match = SITEMAP_OBJECT_RE.search(line)
        if not object_match:
            continue
        params = _object_params(object_match.group("body"))
        name = _single_line(params.get("name", ""))
        local = _normalise_local(params.get("local", ""))
        if not name or not local:
            continue
        indentation = len(line) - len(line.lstrip(" "))
        depth = indentation // 2
        stack = stack[:depth]
        stack.append(name)
        toc_records.append(
            TocRecord(name=name, local=local, path=tuple(stack))
        )

    keyword_text = keyword_path.read_text(
        encoding="latin-1",
        errors="replace",
    )
    keywords: dict[str, list[str]] = defaultdict(list)
    for object_match in SITEMAP_OBJECT_RE.finditer(keyword_text):
        params = _object_params(object_match.group("body"))
        name = _single_line(params.get("name", ""))
        local = _normalise_local(params.get("local", ""))
        if name and local and name not in keywords[local]:
            keywords[local].append(name)

    toc_by_page: dict[str, TocRecord] = {}
    for record in toc_records:
        page = record.local.split("#", 1)[0]
        toc_by_page.setdefault(page, record)
    return ManualIndex(
        toc_records=tuple(toc_records),
        toc_by_page=toc_by_page,
        keywords_by_target=dict(keywords),
    )


def _toc_scope(record: TocRecord) -> str:
    path = set(record.path)
    root = record.path[0] if record.path else ""
    if "C++ and Python Library Differences" in path:
        return "alias_only"
    if (
        "Tutorial 2: Creating a C# Project" in path
        or "Tutorial 5: Creating a Python Script File" in path
    ):
        return "other_language"
    if root in {
        "General Programming Guideline",
        "Motion Programming Guideline",
        "EtherCAT Platform",
        "Simulator Platform",
    }:
        return "programming"
    if root in {"Setup Guide", "Support Specifications"}:
        return "auxiliary"
    if root == "Release Notes":
        return "release_notes"
    if root == "API Reference":
        return "api_reference"
    return "other"


def _aliases_for(
    index: ManualIndex,
    page: str,
    anchor: str = "",
) -> list[str]:
    values: list[str] = []
    if anchor:
        values.extend(index.keywords_by_target.get(f"{page}#{anchor}", ()))
    values.extend(index.keywords_by_target.get(page, ()))
    return values


def add_correspondence_aliases(
    html_root: Path,
    index: ManualIndex,
) -> int:
    """Use C++/Python correspondence tables as aliases, never as documents."""
    added = 0
    for record in index.toc_records:
        if _toc_scope(record) != "alias_only":
            continue
        page = record.local.split("#", 1)[0]
        page_path = html_root / page
        if not page_path.is_file():
            continue
        soup = BeautifulSoup(
            page_path.read_text(encoding="utf-8", errors="replace"),
            "lxml",
        )
        for row in soup.select("table.doxtable tr"):
            row_texts = [
                _single_line(cell.get_text(" ", strip=True))
                for cell in row.find_all(("th", "td"), recursive=False)
            ]
            aliases = [
                value
                for value in row_texts
                if value
                and value.casefold()
                not in {
                    "c++",
                    "python",
                    "function",
                    "returns",
                    "type",
                    "value",
                    "remarks",
                }
                and len(value) <= 500
            ]
            for link in row.find_all("a", href=True):
                target = _normalise_local(link["href"])
                if not target or not target.endswith(".html") and "#" not in target:
                    continue
                bucket = index.keywords_by_target.setdefault(target, [])
                for alias in aliases:
                    if alias not in bucket:
                        bucket.append(alias)
                        added += 1
    return added


def detect_manual_version(html_root: Path) -> str:
    for page in (
        html_root / "index.html",
        html_root / "classwmx3_api_1_1_motion.html",
    ):
        if not page.is_file():
            continue
        soup = BeautifulSoup(
            page.read_text(encoding="utf-8", errors="replace"),
            "lxml",
        )
        version_node = soup.select_one("#projectnumber")
        if version_node:
            return _single_line(version_node.get_text(" ", strip=True))
    return ""


def _render_table(table: Tag) -> str:
    rows: list[str] = []
    for row in table.find_all("tr"):
        cells = [
            _single_line(cell.get_text(" ", strip=True))
            for cell in row.find_all(("th", "td"), recursive=False)
        ]
        cells = [cell for cell in cells if cell]
        if cells:
            rows.append(" | ".join(cells))
    return "\n".join(rows)


def _render_node(node: Tag) -> str:
    if node.name in {"script", "style", "hr"}:
        return ""
    if node.name == "pre":
        code = node.get_text("\n", strip=False).strip()
        return f"```cpp\n{code}\n```" if code else ""
    if node.name == "table":
        return _render_table(node)
    if node.name == "img":
        return _single_line(node.get("alt", ""))
    if node.find("pre") is not None:
        rendered: list[str] = []
        for child in node.children:
            if isinstance(child, Tag):
                value = _render_node(child)
            else:
                value = _single_line(str(child))
            if value:
                rendered.append(value)
        return "\n\n".join(rendered)
    return _single_line(node.get_text(" ", strip=True))


def _qualified_type(soup: BeautifulSoup, page: str) -> str:
    names = [
        _single_line(item.get_text(" ", strip=True))
        for item in soup.select("#nav-path li.navelem")
    ]
    names = [name for name in names if name]
    if names:
        return "::".join(names)
    title_node = soup.select_one("div.headertitle div.title")
    title = (
        _single_line(title_node.get_text(" ", strip=True))
        if title_node
        else Path(page).stem
    )
    return re.sub(
        r"\s+(?:Class|Struct|Union)\s+Reference$",
        "",
        title,
    )


def _member_anchor(heading: Tag | None) -> str:
    if heading is None:
        return ""
    permalink = heading.select_one("span.permalink a[href^='#']")
    if permalink is not None:
        return str(permalink.get("href", "")).lstrip("#")
    previous = heading.find_previous("a", id=True)
    return str(previous.get("id", "")) if previous is not None else ""


def _member_name(title: str, signature: str) -> str:
    title = re.sub(r"\[\d+/\d+\]", "", title)
    matches = re.findall(
        r"((?:operator\s+)?[~A-Za-z_]\w*)\s*\(",
        title,
    )
    if matches:
        return matches[-1]
    matches = re.findall(
        r"((?:operator\s+)?[~A-Za-z_]\w*)\s*\(",
        signature,
    )
    if matches:
        return matches[-1]
    cleaned = re.sub(r"[^A-Za-z0-9_~ ]+", " ", title)
    tokens = cleaned.split()
    return tokens[-1] if tokens else "member"


def _member_description(memdoc: Tag | None) -> list[str]:
    if memdoc is None:
        return []
    blocks: list[str] = []
    for child in memdoc.children:
        if not isinstance(child, Tag):
            continue
        rendered = _render_node(child)
        if rendered:
            blocks.append(rendered)
    return blocks


def _page_kind(page: str) -> str:
    if page.startswith("namespace"):
        return "namespace"
    if page.startswith("struct"):
        return "struct"
    if page.startswith("union"):
        return "union"
    return "class"


def _base_manual_metadata(
    *,
    source_label: str,
    source_file_name: str,
    source_sha256: str,
    page: str,
) -> dict[str, MetadataValue]:
    return {
        "source": source_label,
        "file_name": source_file_name,
        "source_sha256": source_sha256,
        "language": "cpp",
        "manual_version": MANUAL_VERSION,
        "page": page,
    }


def parse_api_chunks(
    html_root: Path,
    *,
    index: ManualIndex,
    source_label: str,
    source_file_name: str,
    source_sha256: str,
    counter: TokenCounter,
    target_tokens: int,
    max_tokens: int,
) -> SourceParseResult:
    chunks: list[SemanticChunk] = []
    pages = sorted(
        path
        for path in html_root.glob("*.html")
        if API_ENTITY_PAGE_RE.match(path.name)
        and not path.name.endswith("-members.html")
    )
    detailed_count = 0
    enum_value_count = 0
    summary_member_count = 0

    for page_path in pages:
        page = page_path.name
        soup = BeautifulSoup(
            page_path.read_text(encoding="utf-8", errors="replace"),
            "lxml",
        )
        contents = soup.select_one("div.contents")
        if contents is None:
            continue
        qualified_type = _qualified_type(soup, page)
        short_type = qualified_type.split("::")[-1]
        type_kind = _page_kind(page)
        common = _base_manual_metadata(
            source_label=source_label,
            source_file_name=source_file_name,
            source_sha256=source_sha256,
            page=page,
        )

        overview_blocks: list[str] = []
        for child in contents.children:
            if not isinstance(child, Tag):
                continue
            if child.name in {"table", "h2"}:
                break
            value = _render_node(child)
            if value:
                overview_blocks.append(value)
        nested_types: list[str] = []
        for table in contents.select("table.memberdecls"):
            heading = table.select_one("h2.groupheader")
            if heading and "class" in heading.get_text(" ", strip=True).casefold():
                nested_types.extend(
                    _single_line(cell.get_text(" ", strip=True))
                    for cell in table.select("td.memItemRight")
                )
        if nested_types:
            overview_blocks.append(
                "Nested types:\n"
                + "\n".join(f"- {value}" for value in nested_types[:80])
            )

        type_aliases = _aliases_for(index, page)
        type_header = "\n".join(
            (
                f"WMX3 {MANUAL_VERSION} C++ API",
                f"{type_kind.title()}: {qualified_type}",
                f"Source page: {page}",
            )
        )
        chunks.extend(
            make_semantic_chunks(
                collection_key=COLLECTION_API_SYMBOLS,
                logical_id=f"api:{page}#type",
                display_header=type_header,
                embedding_header="\n".join(
                    (
                        f"WMX3 {MANUAL_VERSION} C++ API {type_kind}",
                        f"Qualified type: {qualified_type}",
                        f"Aliases: {_metadata_text(type_aliases)}",
                    )
                ),
                blocks=overview_blocks or ["Type reference."],
                base_metadata={
                    **common,
                    "corpus": "api_symbol",
                    "doc_kind": "type",
                    "knowledge_source": "wmx3_cpp_api_symbols",
                    "chunking_strategy": API_PARSER_VERSION,
                    "parent_id": f"api:{page}",
                    "anchor": "",
                    "symbol": short_type,
                    "qualified_symbol": qualified_type,
                    "symbol_kind": type_kind,
                    "keywords": _metadata_text(type_aliases),
                },
                counter=counter,
                target_tokens=target_tokens,
                max_tokens=max_tokens,
            )
        )

        detailed_anchors: set[str] = set()
        families: dict[str, list[tuple[str, str]]] = defaultdict(list)
        enum_records: list[str] = []
        enum_aliases: list[str] = []

        for memitem in contents.select("div.memitem"):
            heading = memitem.find_previous("h2", class_="memtitle")
            title = (
                _single_line(heading.get_text(" ", strip=True))
                if heading is not None
                else "Member"
            )
            anchor = _member_anchor(heading)
            if anchor:
                detailed_anchors.add(anchor)
            signature_node = memitem.select_one("div.memproto")
            signature = (
                _single_line(signature_node.get_text(" ", strip=True))
                if signature_node
                else title
            )
            member_name = _member_name(title, signature)
            aliases = _aliases_for(index, page, anchor)
            field_rows = memitem.select("table.fieldtable tr")
            if field_rows:
                for row in field_rows:
                    name_cell = row.select_one("td.fieldname")
                    if name_cell is None:
                        continue
                    value_name = _single_line(
                        name_cell.get_text(" ", strip=True)
                    )
                    value_anchor_node = name_cell.find("a", id=True)
                    value_anchor = (
                        str(value_anchor_node.get("id", ""))
                        if value_anchor_node
                        else anchor
                    )
                    description_cell = row.select_one("td.fielddoc")
                    description = (
                        _single_line(
                            description_cell.get_text(" ", strip=True)
                        )
                        if description_cell
                        else ""
                    )
                    enum_records.append(
                        f"Enumerator: {qualified_type}::{value_name}\n"
                        f"Description: {description}"
                    )
                    enum_aliases.extend(
                        _aliases_for(index, page, value_anchor)
                    )
                    enum_value_count += 1
                continue

            detailed_count += 1
            memdoc = memitem.select_one("div.memdoc")
            description_blocks = _member_description(memdoc)
            qualified_symbol = f"{qualified_type}::{member_name}"
            member_kind = (
                "constructor" if member_name == short_type else "method"
            )
            member_header = "\n".join(
                (
                    f"WMX3 {MANUAL_VERSION} C++ API",
                    f"Type: {qualified_type}",
                    f"Member: {member_name}",
                    f"Signature: {signature}",
                    f"Source page: {page}#{anchor}",
                )
            )
            chunks.extend(
                make_semantic_chunks(
                    collection_key=COLLECTION_API_SYMBOLS,
                    logical_id=f"api:{page}#{anchor or member_name}",
                    display_header=member_header,
                    embedding_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ API",
                            f"Qualified symbol: {qualified_symbol}",
                            f"Signature: {signature}",
                            f"Aliases: {_metadata_text(aliases)}",
                        )
                    ),
                    blocks=description_blocks or ["No detailed description."],
                    base_metadata={
                        **common,
                        "corpus": "api_symbol",
                        "doc_kind": "member",
                        "knowledge_source": "wmx3_cpp_api_symbols",
                        "chunking_strategy": API_PARSER_VERSION,
                        "parent_id": f"api:{page}",
                        "anchor": anchor,
                        "symbol": member_name,
                        "qualified_symbol": qualified_symbol,
                        "symbol_kind": member_kind,
                        "signature": _truncate(signature, 3000),
                        "keywords": _metadata_text(aliases),
                    },
                    counter=counter,
                    target_tokens=target_tokens,
                    max_tokens=max_tokens,
                )
            )
            families[member_name].append((signature, anchor))

        if enum_records:
            chunks.extend(
                make_semantic_chunks(
                    collection_key=COLLECTION_API_SYMBOLS,
                    logical_id=f"api:{page}#enum-values",
                    display_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ API enum",
                            f"Type: {qualified_type}",
                            f"Source page: {page}",
                        )
                    ),
                    embedding_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ enum values",
                            f"Qualified type: {qualified_type}",
                            f"Aliases: {_metadata_text(enum_aliases)}",
                        )
                    ),
                    blocks=enum_records,
                    base_metadata={
                        **common,
                        "corpus": "api_symbol",
                        "doc_kind": "enum_values",
                        "knowledge_source": "wmx3_cpp_api_symbols",
                        "chunking_strategy": API_PARSER_VERSION,
                        "parent_id": f"api:{page}",
                        "anchor": "",
                        "symbol": short_type,
                        "qualified_symbol": qualified_type,
                        "symbol_kind": "enum_values",
                        "keywords": _metadata_text(enum_aliases),
                    },
                    counter=counter,
                    target_tokens=target_tokens,
                    max_tokens=max_tokens,
                )
            )

        data_records: list[str] = []
        data_aliases: list[str] = []
        for row in contents.find_all("tr"):
            class_names = row.get("class", [])
            item_class = next(
                (
                    value
                    for value in class_names
                    if value.startswith("memitem:")
                ),
                "",
            )
            if not item_class:
                continue
            anchor = item_class.split(":", 1)[1]
            if anchor in detailed_anchors:
                continue
            right = row.select_one("td.memItemRight")
            left = row.select_one("td.memItemLeft")
            if right is None:
                continue
            signature = _single_line(
                " ".join(
                    value
                    for value in (
                        left.get_text(" ", strip=True) if left else "",
                        right.get_text(" ", strip=True),
                    )
                    if value
                )
            )
            if not signature:
                continue
            description_row = contents.find(
                "tr",
                class_=f"memdesc:{anchor}",
            )
            description = (
                _single_line(description_row.get_text(" ", strip=True))
                if description_row
                else ""
            )
            symbol_link = right.find(
                "a",
                href=lambda value: isinstance(value, str)
                and value.endswith(f"#{anchor}"),
            )
            symbol = (
                _single_line(symbol_link.get_text(" ", strip=True))
                if symbol_link
                else _member_name(signature, signature)
            )
            aliases = _aliases_for(index, page, anchor)
            summary_member_count += 1
            if "(" in signature:
                qualified_symbol = f"{qualified_type}::{symbol}"
                chunks.extend(
                    make_semantic_chunks(
                        collection_key=COLLECTION_API_SYMBOLS,
                        logical_id=f"api:{page}#{anchor}",
                        display_header="\n".join(
                            (
                                f"WMX3 {MANUAL_VERSION} C++ API",
                                f"Type: {qualified_type}",
                                f"Member: {symbol}",
                                f"Signature: {signature}",
                                f"Source page: {page}#{anchor}",
                            )
                        ),
                        embedding_header="\n".join(
                            (
                                f"WMX3 {MANUAL_VERSION} C++ API",
                                f"Qualified symbol: {qualified_symbol}",
                                f"Signature: {signature}",
                                f"Aliases: {_metadata_text(aliases)}",
                            )
                        ),
                        blocks=[description or "Member declaration."],
                        base_metadata={
                            **common,
                            "corpus": "api_symbol",
                            "doc_kind": "member_declaration",
                            "knowledge_source": "wmx3_cpp_api_symbols",
                            "chunking_strategy": API_PARSER_VERSION,
                            "parent_id": f"api:{page}",
                            "anchor": anchor,
                            "symbol": symbol,
                            "qualified_symbol": qualified_symbol,
                            "symbol_kind": "method",
                            "signature": _truncate(signature, 3000),
                            "keywords": _metadata_text(aliases),
                        },
                        counter=counter,
                        target_tokens=target_tokens,
                        max_tokens=max_tokens,
                    )
                )
                families[symbol].append((signature, anchor))
            else:
                record = f"Data member: {signature}"
                if description:
                    record += f"\nDescription: {description}"
                data_records.append(record)
                data_aliases.extend(aliases)

        if data_records:
            chunks.extend(
                make_semantic_chunks(
                    collection_key=COLLECTION_API_SYMBOLS,
                    logical_id=f"api:{page}#data-members",
                    display_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ API data members",
                            f"Type: {qualified_type}",
                            f"Source page: {page}",
                        )
                    ),
                    embedding_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ fields and properties",
                            f"Qualified type: {qualified_type}",
                            f"Aliases: {_metadata_text(data_aliases)}",
                        )
                    ),
                    blocks=data_records,
                    base_metadata={
                        **common,
                        "corpus": "api_symbol",
                        "doc_kind": "data_members",
                        "knowledge_source": "wmx3_cpp_api_symbols",
                        "chunking_strategy": API_PARSER_VERSION,
                        "parent_id": f"api:{page}",
                        "anchor": "",
                        "symbol": short_type,
                        "qualified_symbol": qualified_type,
                        "symbol_kind": "data_members",
                        "keywords": _metadata_text(data_aliases),
                    },
                    counter=counter,
                    target_tokens=target_tokens,
                    max_tokens=max_tokens,
                )
            )

        for member_name, signatures in sorted(families.items()):
            unique_signatures = list(dict.fromkeys(item[0] for item in signatures))
            if len(unique_signatures) <= 1:
                continue
            family_aliases: list[str] = []
            for _, anchor in signatures:
                family_aliases.extend(_aliases_for(index, page, anchor))
            qualified_symbol = f"{qualified_type}::{member_name}"
            chunks.extend(
                make_semantic_chunks(
                    collection_key=COLLECTION_API_SYMBOLS,
                    logical_id=f"api:{page}#family:{member_name}",
                    display_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ API overload family",
                            f"Type: {qualified_type}",
                            f"Member: {member_name}",
                            f"Overloads: {len(unique_signatures)}",
                            f"Source page: {page}",
                        )
                    ),
                    embedding_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ overloads",
                            f"Qualified symbol: {qualified_symbol}",
                            f"Aliases: {_metadata_text(family_aliases)}",
                        )
                    ),
                    blocks=[
                        "Signatures:\n"
                        + "\n".join(
                            f"- {signature}"
                            for signature in unique_signatures
                        )
                    ],
                    base_metadata={
                        **common,
                        "corpus": "api_symbol",
                        "doc_kind": "overload_family",
                        "knowledge_source": "wmx3_cpp_api_symbols",
                        "chunking_strategy": API_PARSER_VERSION,
                        "parent_id": f"api:{page}",
                        "anchor": "",
                        "symbol": member_name,
                        "qualified_symbol": qualified_symbol,
                        "symbol_kind": "overload_family",
                        "overload_count": len(unique_signatures),
                        "keywords": _metadata_text(family_aliases),
                    },
                    counter=counter,
                    target_tokens=target_tokens,
                    max_tokens=max_tokens,
                )
            )

    return SourceParseResult(
        chunks=tuple(chunks),
        stats={
            "entity_pages": len(pages),
            "chunk_count": len(chunks),
            "detailed_members": detailed_count,
            "summary_only_members": summary_member_count,
            "enum_values": enum_value_count,
            "max_embedding_tokens": max(
                (
                    int(chunk.metadata["embedding_token_count"])
                    for chunk in chunks
                ),
                default=0,
            ),
        },
    )


def _guide_sections(
    contents: Tag,
    *,
    page_title: str,
) -> list[tuple[str, str, list[str]]]:
    root = contents.select_one("div.textblock") or contents
    sections: list[tuple[str, str, list[str]]] = []
    heading_stack: list[str] = []
    current_title = page_title
    current_anchor = ""
    current_blocks: list[str] = []

    def flush() -> None:
        nonlocal current_blocks
        if current_blocks:
            sections.append(
                (
                    current_title,
                    current_anchor,
                    current_blocks,
                )
            )
            current_blocks = []

    for child in root.children:
        if not isinstance(child, Tag):
            continue
        if child.name in {"h1", "h2", "h3", "h4"}:
            flush()
            level = int(child.name[1])
            heading = _single_line(child.get_text(" ", strip=True))
            heading_stack = heading_stack[: max(0, level - 1)]
            heading_stack.append(heading)
            current_title = " > ".join(heading_stack)
            anchor_node = child.find("a", attrs={"name": True})
            if anchor_node is None:
                anchor_node = child.find_previous("a", id=True)
            current_anchor = (
                str(
                    anchor_node.get("name")
                    or anchor_node.get("id")
                    or ""
                )
                if anchor_node
                else ""
            )
            continue
        rendered = _render_node(child)
        if rendered:
            current_blocks.append(rendered)
    flush()
    return sections


def parse_guide_chunks(
    html_root: Path,
    *,
    index: ManualIndex,
    source_label: str,
    source_file_name: str,
    source_sha256: str,
    counter: TokenCounter,
    target_tokens: int,
    max_tokens: int,
    include_auxiliary: bool = False,
    include_release_notes: bool = False,
) -> SourceParseResult:
    chunks: list[SemanticChunk] = []
    scope_counts: Counter[str] = Counter()
    included_pages = 0
    code_blocks = 0
    seen_pages: set[str] = set()

    for record in index.toc_records:
        page = record.local.split("#", 1)[0]
        if page in seen_pages:
            continue
        seen_pages.add(page)
        if not page.startswith(MANUAL_TOPIC_PREFIXES):
            continue
        scope = _toc_scope(record)
        scope_counts[scope] += 1
        include = scope == "programming"
        include = include or (scope == "auxiliary" and include_auxiliary)
        include = include or (
            scope == "release_notes" and include_release_notes
        )
        if not include:
            continue

        page_path = html_root / page
        if not page_path.is_file():
            raise FileNotFoundError(
                f"TOC page is missing from CHM extraction: {page}"
            )
        soup = BeautifulSoup(
            page_path.read_text(encoding="utf-8", errors="replace"),
            "lxml",
        )
        contents = soup.select_one("div.contents")
        if contents is None:
            continue
        included_pages += 1
        code_blocks += len(contents.select("pre.fragment"))
        title_node = soup.select_one("div.headertitle div.title")
        page_title = (
            _single_line(title_node.get_text(" ", strip=True))
            if title_node
            else record.name
        )
        toc_path = " > ".join(record.path)
        common = _base_manual_metadata(
            source_label=source_label,
            source_file_name=source_file_name,
            source_sha256=source_sha256,
            page=page,
        )
        for section_index, (
            section_title,
            anchor,
            blocks,
        ) in enumerate(
            _guide_sections(contents, page_title=page_title),
            start=1,
        ):
            aliases = _aliases_for(index, page, anchor)
            parent_id = f"guide:{page}"
            logical_id = f"{parent_id}#section:{section_index:04d}"
            chunks.extend(
                make_semantic_chunks(
                    collection_key=COLLECTION_GUIDES,
                    logical_id=logical_id,
                    display_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ programming guide",
                            f"Topic: {page_title}",
                            f"Section: {section_title}",
                            f"TOC: {toc_path}",
                            f"Source page: {page}"
                            + (f"#{anchor}" if anchor else ""),
                        )
                    ),
                    embedding_header="\n".join(
                        (
                            f"WMX3 {MANUAL_VERSION} C++ guide",
                            f"Topic path: {toc_path}",
                            f"Section: {section_title}",
                            f"Aliases: {_metadata_text(aliases)}",
                        )
                    ),
                    blocks=blocks,
                    base_metadata={
                        **common,
                        "corpus": "guide",
                        "doc_kind": "manual_section",
                        "knowledge_source": "wmx3_cpp_guides",
                        "chunking_strategy": GUIDE_PARSER_VERSION,
                        "guide_scope": scope,
                        "parent_id": parent_id,
                        "section_index": section_index,
                        "anchor": anchor,
                        "toc_path": _truncate(toc_path, 3000),
                        "title": _truncate(page_title, 1000),
                        "section_title": _truncate(section_title, 1000),
                        "symbol": section_title,
                        "qualified_symbol": toc_path,
                        "symbol_kind": "manual_section",
                        "keywords": _metadata_text(aliases),
                    },
                    counter=counter,
                    target_tokens=target_tokens,
                    max_tokens=max_tokens,
                )
            )

    return SourceParseResult(
        chunks=tuple(chunks),
        stats={
            "toc_records": len(index.toc_records),
            "toc_scope_counts": dict(sorted(scope_counts.items())),
            "included_pages": included_pages,
            "code_blocks": code_blocks,
            "chunk_count": len(chunks),
            "max_embedding_tokens": max(
                (
                    int(chunk.metadata["embedding_token_count"])
                    for chunk in chunks
                ),
                default=0,
            ),
        },
    )


def generated_page_inventory(html_root: Path) -> dict[str, int]:
    categories: Counter[str] = Counter()
    for path in html_root.glob("*.html"):
        name = path.name
        if name.endswith("-members.html"):
            categories["generated_member_list"] += 1
        elif API_ENTITY_PAGE_RE.match(name):
            categories["api_entity"] += 1
        elif name.startswith(MANUAL_TOPIC_PREFIXES):
            categories["manual_topic"] += 1
        elif name.startswith(
            (
                "annotated",
                "classes",
                "files",
                "functions",
                "globals",
                "hierarchy",
                "inherits",
                "modules",
                "namespaces",
                "pages",
            )
        ):
            categories["generated_index"] += 1
        elif re.match(r"^_.*_8h(?:_source)?\.html$", name):
            categories["header_reference"] += 1
        elif name.startswith("namespace"):
            categories["namespace"] += 1
        else:
            categories["other"] += 1
    return dict(sorted(categories.items()))


__all__ = [
    "API_PARSER_VERSION",
    "COLLECTION_API_SYMBOLS",
    "COLLECTION_GUIDES",
    "COLLECTION_KEYS",
    "COLLECTION_SAMPLE",
    "DEFAULT_VECTOR_DATABASE_PATH",
    "GUIDE_PARSER_VERSION",
    "MANUAL_VERSION",
    "ManualIndex",
    "SAMPLE_PARSER_VERSION",
    "SOURCE_SCHEMA_VERSION",
    "SemanticChunk",
    "SourceParseResult",
    "TokenCounter",
    "VECTOR_COLLECTION_PREFIX",
    "VECTOR_DATABASE_ROOT",
    "VECTOR_MANIFEST_VERSION",
    "VECTOR_MARKDOWN_PARSER_VERSION",
    "VECTOR_SOURCE_SCHEMA_VERSION",
    "WORKSPACE_ROOT",
    "add_correspondence_aliases",
    "detect_manual_version",
    "extract_chm_cached",
    "generated_page_inventory",
    "load_manual_index",
    "load_sample_chunks",
    "make_semantic_chunks",
    "parse_api_chunks",
    "parse_guide_chunks",
    "parse_sample_parents",
    "sha256_file",
]
