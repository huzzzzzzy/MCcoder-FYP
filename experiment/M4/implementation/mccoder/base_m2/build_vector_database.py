#!/usr/bin/env python
"""Build the shared WMX3 Markdown and C++ sample Chroma database.

API and guide Markdown stays whole when it fits the configured limit. Longer
files use 7,300-token windows with 300 characters of overlap. The C++
SampleCode corpus uses the structure-aware parser shared with M1. Embeddings
use ``text-embedding-3-large`` through a shared provider selected from
``openai-compatible``.

Use ``--dry-run`` to parse and report the complete corpus without creating an
embedding client or writing a database. A real build writes to a sibling
staging directory, validates the three collections, records a manifest, and
atomically publishes the finished database.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, replace
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time
from typing import Any, Iterable, Mapping, Sequence
import uuid


SCRIPT_DIR = Path(__file__).resolve().parents[1]
WORKSPACE_ROOT = next(
    root for root in Path(__file__).resolve().parents
    if (root / "eval_test.py").is_file() and (root / "experiment/shared").is_dir()
)
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from experiment.shared.userlib.embedding_api import (  # noqa: E402
    DEFAULT_ENV_PATH,
    DEFAULT_REMOTE_MODEL,
    EmbeddingApiError,
    OPENAI_COMPATIBLE_API_KEY_ENV,
    build_embedding_client,
)
from experiment.shared.userlib.wmx3_vector_sources import (  # noqa: E402
    COLLECTION_API_SYMBOLS,
    COLLECTION_GUIDES,
    COLLECTION_KEYS,
    COLLECTION_SAMPLE,
    DEFAULT_VECTOR_DATABASE_PATH,
    MANUAL_VERSION,
    SAMPLE_PARSER_VERSION,
    SemanticChunk,
    TokenCounter,
    VECTOR_COLLECTION_PREFIX,
    VECTOR_DATABASE_ROOT,
    VECTOR_MANIFEST_VERSION,
    VECTOR_MARKDOWN_PARSER_VERSION,
    VECTOR_SOURCE_SCHEMA_VERSION,
    load_sample_chunks,
    sha256_file,
)


DOC_ROOT = WORKSPACE_ROOT / "doc/WMX3_SDK_3.7_M4_Snapshot"
GUIDE_ROOT = DOC_ROOT / "wmx3_kb" / "grep_docs" / "guide"
API_ROOT = DOC_ROOT / "wmx3_kb" / "grep_docs" / "api"
SAMPLE_SOURCE_PATH = (
    DOC_ROOT / "SampleCode" / "WMX3API_MCEval_Samplecodes_cpp.txt"
)
DEFAULT_DATABASE_PATH = DEFAULT_VECTOR_DATABASE_PATH

EMBEDDING_PROVIDER = "openai-compatible"
EMBEDDING_MODEL = DEFAULT_REMOTE_MODEL
MARKDOWN_PARSER_VERSION = VECTOR_MARKDOWN_PARSER_VERSION
SOURCE_SCHEMA_VERSION = VECTOR_SOURCE_SCHEMA_VERSION
MANIFEST_VERSION = VECTOR_MANIFEST_VERSION
MANIFEST_FILE_NAME = "build_manifest.json"
COLLECTION_PREFIX = VECTOR_COLLECTION_PREFIX
DEFAULT_BATCH_SIZE = 32
DEFAULT_MAX_RETRIES = 3
DEFAULT_SAMPLE_TARGET_TOKENS = 1200
DEFAULT_SAMPLE_MAX_TOKENS = 1800
DEFAULT_EXPECTED_SAMPLE_COUNT = 146
MARKDOWN_MAX_TOKENS = 7300
MARKDOWN_OVERLAP_CHARS = 300
UPSERT_BATCH_SIZE = 250
TOKENIZER_MODES = ("auto", "tiktoken", "estimate")

SMOKE_QUERIES = {
    COLLECTION_API_SYMBOLS: (
        "WMX3 C++ Motion API method signature parameters and return value"
    ),
    COLLECTION_GUIDES: (
        "How to configure and use WMX3 motion control from C++"
    ),
    COLLECTION_SAMPLE: (
        "C++ sample code to initialize WMX3 and command axis motion"
    ),
}


@dataclass(frozen=True)
class CorpusBundle:
    """The deterministic vector-ready documents selected for one build."""

    chunks: tuple[SemanticChunk, ...]
    source_records: tuple[dict[str, Any], ...]
    report: dict[str, Any]


def _positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"expected a positive integer, got {value!r}"
        ) from exc
    if parsed < 1:
        raise argparse.ArgumentTypeError(
            f"expected a positive integer, got {parsed}"
        )
    return parsed


def _non_negative_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"expected a non-negative integer, got {value!r}"
        ) from exc
    if parsed < 0:
        raise argparse.ArgumentTypeError(
            f"expected a non-negative integer, got {parsed}"
        )
    return parsed


def _positive_float(value: str) -> float:
    try:
        parsed = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"expected a positive number, got {value!r}"
        ) from exc
    if parsed <= 0:
        raise argparse.ArgumentTypeError(
            f"expected a positive number, got {parsed}"
        )
    return parsed


def _environment_batch_size() -> int:
    value = os.getenv("EMBEDDING_API_BATCH_SIZE", "").strip()
    if not value:
        return DEFAULT_BATCH_SIZE
    try:
        parsed = int(value)
    except ValueError as exc:
        raise ValueError(
            "EMBEDDING_API_BATCH_SIZE must be a positive integer"
        ) from exc
    if parsed < 1:
        raise ValueError(
            "EMBEDDING_API_BATCH_SIZE must be a positive integer"
        )
    return parsed


def _source_label(path: Path) -> str:
    resolved = path.expanduser().resolve()
    try:
        return resolved.relative_to(SCRIPT_DIR).as_posix()
    except ValueError:
        return resolved.as_posix()


def _tree_sha256(root: Path, files: Sequence[Path]) -> str:
    digest = hashlib.sha256()
    for path in files:
        relative = path.relative_to(root).as_posix()
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(sha256_file(path).encode("ascii"))
        digest.update(b"\n")
    return digest.hexdigest()


def stable_chunk_id(chunk: SemanticChunk) -> str:
    """Return an ID derived from the logical source unit and part number."""
    part_index = int(chunk.metadata.get("part_index", 1))
    identity = "\0".join(
        (
            SOURCE_SCHEMA_VERSION,
            chunk.collection_key,
            chunk.logical_id,
            str(part_index),
        )
    ).encode("utf-8")
    digest = hashlib.sha256(identity).hexdigest()
    return f"{chunk.collection_key}-{digest[:48]}"


def _largest_safe_markdown_end(
    text: str,
    *,
    start: int,
    counter: TokenCounter,
    max_tokens: int,
) -> int:
    """Return a safe exclusive character end for one embedding window."""
    low = start + 1
    high = len(text)
    best = start
    while low <= high:
        midpoint = (low + high) // 2
        if counter.count(text[start:midpoint]) <= max_tokens:
            best = midpoint
            low = midpoint + 1
        else:
            high = midpoint - 1
    if best == start:
        raise ValueError(
            "A single Markdown character exceeds the embedding token limit "
            f"at character offset {start}"
        )
    return best


def _markdown_windows(
    text: str,
    *,
    counter: TokenCounter,
    max_tokens: int = MARKDOWN_MAX_TOKENS,
    overlap_chars: int = MARKDOWN_OVERLAP_CHARS,
) -> tuple[tuple[int, int, str], ...]:
    """Split Markdown into token-bounded character windows with overlap."""
    if max_tokens < 1:
        raise ValueError("max_tokens must be positive")
    if overlap_chars < 0:
        raise ValueError("overlap_chars cannot be negative")
    if not text:
        return ()

    windows: list[tuple[int, int, str]] = []
    start = 0
    while start < len(text):
        if counter.count(text[start:]) <= max_tokens:
            end = len(text)
        else:
            end = _largest_safe_markdown_end(
                text,
                start=start,
                counter=counter,
                max_tokens=max_tokens,
            )
        window = text[start:end]
        if counter.count(window) > max_tokens:
            raise ValueError(
                "Markdown window exceeds the embedding token limit: "
                f"characters {start}-{end}"
            )
        windows.append((start, end, window))
        if end == len(text):
            break
        next_start = end - overlap_chars
        if next_start <= start:
            raise ValueError(
                "Markdown overlap prevents forward progress: "
                f"start={start}, end={end}, overlap={overlap_chars}"
            )
        start = next_start
    return tuple(windows)


def _markdown_chunks(
    root: Path,
    *,
    collection_key: str,
    corpus: str,
    knowledge_source: str,
    counter: TokenCounter,
) -> tuple[tuple[SemanticChunk, ...], dict[str, Any], dict[str, Any]]:
    source_root = root.expanduser().resolve()
    if not source_root.is_dir():
        raise FileNotFoundError(f"Markdown source directory not found: {source_root}")
    if source_root.is_symlink():
        raise ValueError(f"Markdown source directory must not be a symlink: {source_root}")

    paths = tuple(sorted(path for path in source_root.rglob("*.md") if path.is_file()))
    if not paths:
        raise ValueError(f"No Markdown files found in: {source_root}")

    chunks: list[SemanticChunk] = []
    split_file_records: list[dict[str, Any]] = []
    file_token_counts: list[int] = []
    chunk_token_counts: list[int] = []
    for path in paths:
        text = path.read_text(encoding="utf-8", errors="strict")
        if not text.strip():
            raise ValueError(f"Markdown source is empty: {path}")
        relative_to_root = path.relative_to(source_root).as_posix()
        source = _source_label(path)
        logical_id = f"{corpus}:{relative_to_root}"
        file_token_count = counter.count(text)
        file_token_counts.append(file_token_count)
        windows = _markdown_windows(text, counter=counter)
        part_count = len(windows)
        if part_count > 1:
            split_file_records.append(
                {
                    "source": source,
                    "file_embedding_tokens": file_token_count,
                    "chunk_count": part_count,
                }
            )
        source_hash = sha256_file(path)
        for part_index, (char_start, char_end, window) in enumerate(
            windows,
            start=1,
        ):
            token_count = counter.count(window)
            chunk_token_counts.append(token_count)
            metadata = {
                "source": source,
                "file_name": path.name,
                "relative_path": relative_to_root,
                "source_sha256": source_hash,
                "language": "markdown",
                "manual_version": MANUAL_VERSION,
                "corpus": corpus,
                "doc_kind": "markdown_file",
                "knowledge_source": knowledge_source,
                "chunking_strategy": MARKDOWN_PARSER_VERSION,
                "parent_id": logical_id,
                "qualified_symbol": relative_to_root,
                "part_index": part_index,
                "part_count": part_count,
                "char_start": char_start,
                "char_end": char_end,
                "overlap_chars": (
                    MARKDOWN_OVERLAP_CHARS if part_index > 1 else 0
                ),
                "embedding_token_count": token_count,
                "tokenizer_backend": counter.backend,
            }
            chunks.append(
                SemanticChunk(
                    collection_key=collection_key,
                    logical_id=logical_id,
                    page_content=window,
                    embedding_text=window,
                    metadata=metadata,
                )
            )

    stats = {
        "parser_version": MARKDOWN_PARSER_VERSION,
        "source_root": _source_label(source_root),
        "file_count": len(paths),
        "chunk_count": len(chunks),
        "tree_sha256": _tree_sha256(source_root, paths),
        "max_tokens_per_chunk": MARKDOWN_MAX_TOKENS,
        "overlap_chars": MARKDOWN_OVERLAP_CHARS,
        "split_file_count": len(split_file_records),
        "split_files": split_file_records,
        "file_embedding_tokens": {
            "min": min(file_token_counts),
            "mean": round(sum(file_token_counts) / len(file_token_counts), 1),
            "max": max(file_token_counts),
        },
        "embedding_tokens": {
            "min": min(chunk_token_counts),
            "mean": round(sum(chunk_token_counts) / len(chunk_token_counts), 1),
            "max": max(chunk_token_counts),
        },
    }
    source_record = {
        "kind": corpus,
        "path": _source_label(source_root),
        "file_count": len(paths),
        "chunk_count": len(chunks),
        "tree_sha256": stats["tree_sha256"],
    }
    return tuple(chunks), stats, source_record


def _sample_chunks(
    source_path: Path,
    *,
    counter: TokenCounter,
    target_tokens: int,
    max_tokens: int,
    expected_sample_count: int | None,
) -> tuple[tuple[SemanticChunk, ...], dict[str, Any], dict[str, Any]]:
    path = source_path.expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Sample source not found: {path}")
    source_hash = sha256_file(path)
    parsed = load_sample_chunks(
        path,
        source_label="doc/SampleCode/" + path.name,
        source_sha256=source_hash,
        counter=counter,
        target_tokens=target_tokens,
        max_tokens=max_tokens,
        expected_sample_count=expected_sample_count,
    )
    stats = {
        "parser_version": SAMPLE_PARSER_VERSION,
        **parsed.stats,
    }
    source_record = {
        "kind": "samples",
        "path": _source_label(path),
        "sha256": source_hash,
        "sample_count": parsed.stats["sample_count"],
    }
    chunks = tuple(chunk for chunk in parsed.chunks
                   if "// SDK 3.7 project revision. This legacy snippet is superseded." not in chunk.page_content)
    if len(chunks) != len(parsed.chunks):
        stats["superseded_chunks_excluded"] = len(parsed.chunks) - len(chunks)
        stats["chunk_count"] = len(chunks)
    return chunks, stats, source_record


def _collection_sort_key(chunk: SemanticChunk) -> tuple[int, str, int]:
    order = {key: index for index, key in enumerate(COLLECTION_KEYS)}
    return (
        order[chunk.collection_key],
        chunk.logical_id,
        int(chunk.metadata.get("part_index", 1)),
    )


def _validate_chunks(chunks: Sequence[SemanticChunk], counter: TokenCounter) -> None:
    expected_collections = set(COLLECTION_KEYS)
    actual_collections = {chunk.collection_key for chunk in chunks}
    if actual_collections != expected_collections:
        raise ValueError(
            "Collection coverage mismatch: "
            f"expected {sorted(expected_collections)}, "
            f"got {sorted(actual_collections)}"
        )

    chunk_ids: list[str] = []
    for chunk in chunks:
        if not chunk.page_content.strip() or not chunk.embedding_text.strip():
            raise ValueError(f"Empty vector document: {chunk.logical_id}")
        invalid_metadata = {
            key: type(value).__name__
            for key, value in chunk.metadata.items()
            if not isinstance(value, (str, int, float, bool))
        }
        if invalid_metadata:
            raise TypeError(
                f"Non-scalar metadata in {chunk.logical_id}: {invalid_metadata}"
            )
        recorded_tokens = int(chunk.metadata["embedding_token_count"])
        actual_tokens = counter.count(chunk.embedding_text)
        if actual_tokens != recorded_tokens:
            raise ValueError(
                f"Token count drift in {chunk.logical_id}: "
                f"metadata={recorded_tokens}, actual={actual_tokens}"
            )
        if (
            chunk.metadata.get("language") == "markdown"
            and actual_tokens > MARKDOWN_MAX_TOKENS
        ):
            raise ValueError(
                "Markdown chunk exceeds the embedding token limit: "
                f"{chunk.logical_id} part "
                f"{chunk.metadata.get('part_index')} ({actual_tokens})"
            )
        chunk_ids.append(stable_chunk_id(chunk))
    duplicates = [
        chunk_id
        for chunk_id, count in Counter(chunk_ids).items()
        if count > 1
    ]
    if duplicates:
        raise ValueError(f"Stable chunk ID collision(s): {duplicates[:8]}")


def load_corpus(
    *,
    guide_root: Path = GUIDE_ROOT,
    api_root: Path = API_ROOT,
    sample_source_path: Path = SAMPLE_SOURCE_PATH,
    counter: TokenCounter | None = None,
    sample_target_tokens: int = DEFAULT_SAMPLE_TARGET_TOKENS,
    sample_max_tokens: int = DEFAULT_SAMPLE_MAX_TOKENS,
    expected_sample_count: int | None = DEFAULT_EXPECTED_SAMPLE_COUNT,
) -> CorpusBundle:
    """Load the three shared sources without creating an embedding client."""
    if sample_target_tokens < 64:
        raise ValueError("sample_target_tokens must be at least 64")
    if sample_max_tokens < 128:
        raise ValueError("sample_max_tokens must be at least 128")
    if sample_target_tokens > sample_max_tokens:
        raise ValueError("sample_target_tokens cannot exceed sample_max_tokens")

    token_counter = counter or TokenCounter(EMBEDDING_MODEL, mode="auto")
    guide_chunks, guide_stats, guide_source = _markdown_chunks(
        guide_root,
        collection_key=COLLECTION_GUIDES,
        corpus="guides",
        knowledge_source="wmx3_markdown_guides",
        counter=token_counter,
    )
    api_chunks, api_stats, api_source = _markdown_chunks(
        api_root,
        collection_key=COLLECTION_API_SYMBOLS,
        corpus="api",
        knowledge_source="wmx3_markdown_api",
        counter=token_counter,
    )
    sample_chunks, sample_stats, sample_source = _sample_chunks(
        sample_source_path,
        counter=token_counter,
        target_tokens=sample_target_tokens,
        max_tokens=sample_max_tokens,
        expected_sample_count=expected_sample_count,
    )
    chunks = tuple(
        sorted(
            (*guide_chunks, *api_chunks, *sample_chunks),
            key=_collection_sort_key,
        )
    )
    _validate_chunks(chunks, token_counter)

    collection_counts = dict(
        sorted(Counter(chunk.collection_key for chunk in chunks).items())
    )
    report = {
        "schema_version": SOURCE_SCHEMA_VERSION,
        "embedding_model": EMBEDDING_MODEL,
        "tokenizer": {
            "mode": token_counter.mode,
            "backend": token_counter.backend,
            "fallback_reason": token_counter.fallback_reason,
        },
        "document_count": len(chunks),
        "collection_counts": collection_counts,
        "parsers": {
            "guides": guide_stats,
            "api": api_stats,
            "samples": sample_stats,
        },
    }
    document_root = api_root.resolve().parents[2]
    corpus_manifest = document_root / "wmx3_kb/grep_docs/_meta/manifest.json"
    if corpus_manifest.is_file():
        if guide_root.resolve().parents[2] != document_root or sample_source_path.resolve().parent.parent != document_root:
            raise ValueError("API, guide and sample sources must belong to the same document edition")
        identity = json.loads(corpus_manifest.read_text(encoding="utf-8"))
        if identity.get("schema") == "wmx3_project_compat_corpus_v1":
            report["documentation"] = {key: identity[key] for key in
                                       ("edition", "corpus_sha256", "base_manual_version", "target_sdk_version")}
            chunks = tuple(replace(chunk, metadata={**chunk.metadata,
                "manual_version": identity["target_sdk_version"],
                "base_manual_version": identity["base_manual_version"],
                "documentation_edition": identity["edition"],
                "documentation_corpus_sha256": identity["corpus_sha256"]}) for chunk in chunks)
    return CorpusBundle(
        chunks=chunks,
        source_records=(guide_source, api_source, sample_source),
        report=report,
    )


def dump_chunks_jsonl(chunks: Sequence[SemanticChunk], destination: Path) -> None:
    """Write the exact documents, embedding inputs, and metadata as JSONL."""
    path = destination.expanduser().resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as stream:
        for chunk in chunks:
            record = {
                "id": stable_chunk_id(chunk),
                "collection_key": chunk.collection_key,
                "logical_id": chunk.logical_id,
                "page_content": chunk.page_content,
                "embedding_text": chunk.embedding_text,
                "metadata": chunk.metadata,
            }
            stream.write(
                json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
            )


def _batched(length: int, batch_size: int) -> Iterable[tuple[int, int]]:
    for start in range(0, length, batch_size):
        yield start, min(start + batch_size, length)


def generate_embeddings(
    texts: Sequence[str],
    embedding_backend: Any,
    *,
    batch_size: int,
    max_retries: int,
) -> Any:
    """Generate finite float32 vectors with bounded batches and retries."""
    import numpy as np

    if not texts:
        raise ValueError("Cannot embed an empty text sequence")
    if batch_size < 1:
        raise ValueError("batch_size must be positive")
    if max_retries < 0:
        raise ValueError("max_retries cannot be negative")

    arrays: list[Any] = []
    expected_dimension: int | None = None
    batches = list(_batched(len(texts), batch_size))
    for batch_index, (start, end) in enumerate(batches, start=1):
        print(
            f"Embedding batch {batch_index}/{len(batches)} "
            f"(records {start + 1}-{end})"
        )
        for attempt in range(max_retries + 1):
            try:
                matrix = np.asarray(
                    embedding_backend.encode(texts[start:end]),
                    dtype=np.float32,
                )
                if (
                    matrix.ndim != 2
                    or matrix.shape[0] != end - start
                    or matrix.shape[1] < 1
                    or not np.isfinite(matrix).all()
                ):
                    raise ValueError(
                        "Embedding backend returned an invalid batch: "
                        f"{matrix.shape}"
                    )
                if expected_dimension is None:
                    expected_dimension = int(matrix.shape[1])
                elif matrix.shape[1] != expected_dimension:
                    raise ValueError(
                        "Embedding dimension changed between batches: "
                        f"{expected_dimension} -> {matrix.shape[1]}"
                    )
                arrays.append(matrix)
                break
            except EmbeddingApiError:
                if attempt >= max_retries:
                    raise
                delay = min(2**attempt, 8)
                print(
                    f"Embedding request failed; retrying in {delay}s "
                    f"({attempt + 1}/{max_retries})"
                )
                time.sleep(delay)
    return np.vstack(arrays)


def _collection_names(prefix: str) -> dict[str, str]:
    normalized = re.sub(r"[^A-Za-z0-9_-]+", "_", prefix).strip("_-")
    if len(normalized) < 3:
        raise ValueError(
            f"Collection prefix is too short after normalization: {normalized!r}"
        )
    return {key: f"{normalized}_{key}" for key in COLLECTION_KEYS}


def _chunk_id_checksum(ids: Sequence[str]) -> str:
    digest = hashlib.sha256()
    for chunk_id in sorted(ids):
        digest.update(chunk_id.encode("utf-8"))
        digest.update(b"\n")
    return digest.hexdigest()


def _embedding_backend_config(embedding_backend: Any) -> dict[str, str]:
    provider = getattr(embedding_backend, "provider", EMBEDDING_PROVIDER)
    if provider != EMBEDDING_PROVIDER:
        raise ValueError("Embedding backend provider is incompatible")
    model = str(getattr(embedding_backend, "model", EMBEDDING_MODEL)).strip()
    if model != EMBEDDING_MODEL:
        raise ValueError("Embedding backend model is incompatible")
    endpoint = str(getattr(embedding_backend, "endpoint", "")).strip()
    if not endpoint:
        raise ValueError("Embedding backend must expose its endpoint")
    expected_key_env = OPENAI_COMPATIBLE_API_KEY_ENV
    api_key_env = str(
        getattr(embedding_backend, "api_key_env", expected_key_env)
    ).strip()
    if api_key_env != expected_key_env:
        raise ValueError("Embedding backend API key configuration is incompatible")
    return {
        "provider": provider,
        "model": model,
        "endpoint": endpoint,
        "api_key_env": api_key_env,
    }


def _write_staged_database(
    bundle: CorpusBundle,
    embedding_backend: Any,
    *,
    staging_path: Path,
    collection_names: Mapping[str, str],
    batch_size: int,
    max_retries: int,
) -> tuple[Any, dict[str, Any], dict[str, dict[str, Any]]]:
    import chromadb
    import numpy as np

    if staging_path.exists():
        raise FileExistsError(f"Staging path already exists: {staging_path}")
    staging_path.mkdir(parents=True, exist_ok=False)
    client = chromadb.PersistentClient(path=str(staging_path))
    collections: dict[str, Any] = {}
    collection_stats: dict[str, dict[str, Any]] = {}
    expected_dimension: int | None = None
    embedding_config = _embedding_backend_config(embedding_backend)
    try:
        for collection_key in COLLECTION_KEYS:
            selected = [
                chunk
                for chunk in bundle.chunks
                if chunk.collection_key == collection_key
            ]
            embeddings = generate_embeddings(
                [chunk.embedding_text for chunk in selected],
                embedding_backend,
                batch_size=batch_size,
                max_retries=max_retries,
            )
            matrix = np.asarray(embeddings, dtype=np.float32)
            dimension = int(matrix.shape[1])
            if expected_dimension is None:
                expected_dimension = dimension
            elif dimension != expected_dimension:
                raise ValueError(
                    "Embedding dimension differs between collections: "
                    f"{expected_dimension} vs {dimension}"
                )

            collection = client.create_collection(
                name=collection_names[collection_key],
                metadata={
                    "hnsw:space": "cosine",
                    "schema_version": SOURCE_SCHEMA_VERSION,
                    "manual_version": bundle.report.get("documentation", {}).get("target_sdk_version", MANUAL_VERSION),
                    "collection_key": collection_key,
                    "embedding_provider": embedding_config["provider"],
                    "embedding_model": embedding_config["model"],
                    "embedding_dimension": dimension,
                },
            )
            ids = [stable_chunk_id(chunk) for chunk in selected]
            documents = [chunk.page_content for chunk in selected]
            metadatas = [
                {
                    **chunk.metadata,
                    "chunk_id": chunk_id,
                    "collection_key": collection_key,
                    "embedding_provider": embedding_config["provider"],
                    "embedding_model": embedding_config["model"],
                    "embedding_dimension": dimension,
                }
                for chunk, chunk_id in zip(selected, ids, strict=True)
            ]
            for start, end in _batched(len(ids), UPSERT_BATCH_SIZE):
                collection.upsert(
                    ids=ids[start:end],
                    embeddings=matrix[start:end].tolist(),
                    documents=documents[start:end],
                    metadatas=metadatas[start:end],
                )
            stored_count = collection.count()
            if stored_count != len(selected):
                raise ValueError(
                    f"Stored record mismatch for {collection_key}: "
                    f"expected {len(selected)}, got {stored_count}"
                )
            collections[collection_key] = collection
            collection_stats[collection_key] = {
                "name": collection.name,
                "record_count": stored_count,
                "embedding_dimension": dimension,
                "chunk_id_sha256": _chunk_id_checksum(ids),
            }
        return client, collections, collection_stats
    except Exception:
        collections.clear()
        _close_chroma_client(client)
        raise


def _validate_staged_database(
    collections: Mapping[str, Any],
    embedding_backend: Any,
    *,
    batch_size: int,
    max_retries: int,
) -> list[dict[str, Any]]:
    collection_keys = tuple(COLLECTION_KEYS)
    query_vectors = generate_embeddings(
        [SMOKE_QUERIES[key] for key in collection_keys],
        embedding_backend,
        batch_size=batch_size,
        max_retries=max_retries,
    )
    results: list[dict[str, Any]] = []
    for index, collection_key in enumerate(collection_keys):
        collection = collections[collection_key]
        response = collection.query(
            query_embeddings=[query_vectors[index].tolist()],
            n_results=min(3, collection.count()),
            include=["documents", "distances", "metadatas"],
        )
        ids = response.get("ids", [[]])[0]
        metadatas = response.get("metadatas", [[]])[0]
        if not ids or not metadatas:
            raise ValueError(
                f"Validation query returned no result: {collection_key}"
            )
        top_metadata = metadatas[0]
        if top_metadata.get("collection_key") != collection_key:
            raise ValueError(
                f"Validation returned wrong metadata for {collection_key}"
            )
        distances = response.get("distances", [[]])[0]
        record = {
            "collection_key": collection_key,
            "query": SMOKE_QUERIES[collection_key],
            "top_id": ids[0],
            "top_distance": float(distances[0]) if distances else None,
            "top_source": str(top_metadata.get("source", "")),
        }
        print(
            f"Validation {collection_key}: {record['top_source']} "
            f"(distance={record['top_distance']})"
        )
        results.append(record)
    return results


def _close_chroma_client(client: Any | None) -> None:
    if client is None:
        return
    close = getattr(client, "close", None)
    if callable(close):
        close()
        return
    system = getattr(client, "_system", None)
    stop = getattr(system, "stop", None)
    if callable(stop):
        stop()


def _safe_remove_tree(path: Path, *, allowed_parent: Path) -> None:
    if not path.exists():
        return
    if path.is_symlink():
        raise ValueError(f"Refusing to remove a symlink: {path}")
    resolved = path.resolve()
    parent = allowed_parent.resolve()
    try:
        resolved.relative_to(parent)
    except ValueError as exc:
        raise ValueError(f"Refusing to remove path outside {parent}") from exc
    if resolved == parent:
        raise ValueError(f"Refusing to remove parent directory: {resolved}")
    shutil.rmtree(resolved)


def _target_is_managed(path: Path) -> bool:
    if not path.exists():
        return True
    if not path.is_dir() or path.is_symlink():
        return False
    entries = list(path.iterdir())
    return (
        not entries
        or (path / MANIFEST_FILE_NAME).is_file()
        or (path / "chroma.sqlite3").is_file()
    )


def _publish_staged_database(
    staging_path: Path,
    target_path: Path,
    *,
    allow_unmanaged_target: bool,
) -> None:
    staging = staging_path.resolve()
    target = target_path.expanduser().resolve()
    if staging.parent != target.parent:
        raise ValueError("Staging and target databases must be siblings")
    if (
        target.exists()
        and not allow_unmanaged_target
        and not _target_is_managed(target)
    ):
        raise ValueError(
            "Refusing to replace a non-empty unmanaged directory: "
            f"{target}. Inspect it before using --allow-unmanaged-target."
        )

    backup = target.parent / f".{target.name}.backup-{uuid.uuid4().hex}"
    moved_existing = False
    try:
        if target.exists():
            os.replace(target, backup)
            moved_existing = True
        os.replace(staging, target)
    except Exception:
        if moved_existing and backup.exists() and not target.exists():
            os.replace(backup, target)
        raise
    if moved_existing:
        try:
            _safe_remove_tree(backup, allowed_parent=target.parent)
        except OSError as exc:
            print(
                f"Warning: database published but backup cleanup failed: "
                f"{backup}: {exc}",
                file=sys.stderr,
            )


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def build_vector_database(
    bundle: CorpusBundle,
    embedding_backend: Any,
    *,
    database_path: Path,
    collection_prefix: str = COLLECTION_PREFIX,
    batch_size: int = DEFAULT_BATCH_SIZE,
    max_retries: int = DEFAULT_MAX_RETRIES,
    skip_validation: bool = False,
    allow_unmanaged_target: bool = False,
    allowed_database_root: Path = VECTOR_DATABASE_ROOT,
) -> dict[str, Any]:
    """Build, validate, manifest, and atomically publish one database."""
    embedding_config = _embedding_backend_config(embedding_backend)
    target = database_path.expanduser().resolve()
    allowed_root = allowed_database_root.expanduser().resolve()
    try:
        target.relative_to(allowed_root)
    except ValueError as exc:
        raise ValueError(
            f"Database path must be inside {allowed_root}: {target}"
        ) from exc
    if target == allowed_root:
        raise ValueError(
            f"Database path must be a child of the database root: {target}"
        )
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.parent / f".{target.name}.staging-{uuid.uuid4().hex}"
    collection_names = _collection_names(collection_prefix)
    client: Any | None = None
    collections: dict[str, Any] = {}
    try:
        client, collections, collection_stats = _write_staged_database(
            bundle,
            embedding_backend,
            staging_path=staging,
            collection_names=collection_names,
            batch_size=batch_size,
            max_retries=max_retries,
        )
        validation = (
            []
            if skip_validation
            else _validate_staged_database(
                collections,
                embedding_backend,
                batch_size=batch_size,
                max_retries=max_retries,
            )
        )
        dimensions = {
            int(value["embedding_dimension"])
            for value in collection_stats.values()
        }
        if len(dimensions) != 1:
            raise ValueError(
                f"Collections have incompatible embedding dimensions: {dimensions}"
            )
        manifest = {
            "manifest_version": MANIFEST_VERSION,
            "built_at_utc": datetime.now(timezone.utc).isoformat(),
            "schema_version": SOURCE_SCHEMA_VERSION,
            "manual_version": bundle.report.get("documentation", {}).get("target_sdk_version", MANUAL_VERSION),
            "sources": list(bundle.source_records),
            "embedding": {
                **embedding_config,
                "dimension": dimensions.pop(),
            },
            "target": {
                "path": target.as_posix(),
                "collection_prefix": collection_prefix,
                "collections": collection_names,
            },
            "collections": collection_stats,
            "validation": validation,
            "corpus_report": bundle.report,
        }
        if "documentation" in bundle.report:
            manifest["documentation"] = bundle.report["documentation"]
        _write_json(staging / MANIFEST_FILE_NAME, manifest)
        collections.clear()
        _close_chroma_client(client)
        client = None
        _publish_staged_database(
            staging,
            target,
            allow_unmanaged_target=allow_unmanaged_target,
        )
        return manifest
    except Exception:
        collections.clear()
        _close_chroma_client(client)
        if staging.exists():
            _safe_remove_tree(staging, allowed_parent=target.parent)
        raise


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--guide-root", type=Path, default=GUIDE_ROOT)
    parser.add_argument("--api-root", type=Path, default=API_ROOT)
    parser.add_argument(
        "--sample-source-path",
        type=Path,
        default=SAMPLE_SOURCE_PATH,
    )
    parser.add_argument(
        "--database-path",
        type=Path,
        default=DEFAULT_DATABASE_PATH,
    )
    parser.add_argument(
        "--collection-prefix",
        default=COLLECTION_PREFIX,
    )
    parser.add_argument("--batch-size", type=_positive_int)
    parser.add_argument(
        "--max-retries",
        type=_non_negative_int,
        default=DEFAULT_MAX_RETRIES,
    )
    parser.add_argument(
        "--timeout",
        type=_positive_float,
        default=60.0,
        help="Timeout in seconds for each embedding request.",
    )
    parser.add_argument(
        "--env-path",
        type=Path,
        default=DEFAULT_ENV_PATH,
        help="Dotenv file containing the embedding endpoint and key.",
    )
    parser.add_argument(
        "--tokenizer",
        choices=TOKENIZER_MODES,
        default="auto",
    )
    parser.add_argument(
        "--sample-target-tokens",
        type=_positive_int,
        default=DEFAULT_SAMPLE_TARGET_TOKENS,
    )
    parser.add_argument(
        "--sample-max-tokens",
        type=_positive_int,
        default=DEFAULT_SAMPLE_MAX_TOKENS,
    )
    parser.add_argument(
        "--expected-sample-count",
        type=_positive_int,
        default=DEFAULT_EXPECTED_SAMPLE_COUNT,
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Parse/report only; do not call the embedding API or write Chroma.",
    )
    parser.add_argument(
        "--dump-chunks-path",
        type=Path,
        help="Write the exact vector-ready documents as JSONL.",
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Skip the three retrieval smoke queries before publication.",
    )
    parser.add_argument(
        "--allow-unmanaged-target",
        action="store_true",
        help="Allow replacement of a non-empty directory not built by this script.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    counter = TokenCounter(EMBEDDING_MODEL, mode=args.tokenizer)
    bundle = load_corpus(
        guide_root=args.guide_root,
        api_root=args.api_root,
        sample_source_path=args.sample_source_path,
        counter=counter,
        sample_target_tokens=args.sample_target_tokens,
        sample_max_tokens=args.sample_max_tokens,
        expected_sample_count=args.expected_sample_count,
    )
    print(json.dumps(bundle.report, ensure_ascii=False, indent=2))
    print(f"Embedding provider: {EMBEDDING_PROVIDER}")
    print(f"Embedding model: {EMBEDDING_MODEL}")
    print(f"Embedding API key environment variable: {OPENAI_COMPATIBLE_API_KEY_ENV}")
    print(f"Target database: {args.database_path.expanduser().resolve()}")
    for key, name in _collection_names(args.collection_prefix).items():
        print(f"Target collection [{key}]: {name}")
    if args.dump_chunks_path is not None:
        dump_chunks_jsonl(bundle.chunks, args.dump_chunks_path)
        print(f"Chunk dump: {args.dump_chunks_path.expanduser().resolve()}")
    if args.dry_run:
        print(
            "Dry run complete: no embedding client was created and no "
            "vector database was written."
        )
        return 0

    embedding_backend = build_embedding_client(
        model=EMBEDDING_MODEL,
        timeout=args.timeout,
        env_path=args.env_path,
    )
    print(f"Embedding endpoint: {embedding_backend.endpoint}")
    manifest = build_vector_database(
        bundle,
        embedding_backend,
        database_path=args.database_path,
        collection_prefix=args.collection_prefix,
        batch_size=args.batch_size or _environment_batch_size(),
        max_retries=args.max_retries,
        skip_validation=args.skip_validation,
        allow_unmanaged_target=args.allow_unmanaged_target,
    )
    target = args.database_path.expanduser().resolve()
    print(f"Published vector database: {target}")
    for key, value in manifest["collections"].items():
        print(
            f"Collection [{key}]: {value['name']} "
            f"({value['record_count']} records)"
        )
    print(f"Manifest: {target / MANIFEST_FILE_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
