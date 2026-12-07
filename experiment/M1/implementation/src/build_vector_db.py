#!/usr/bin/env python
"""Build the WMX3 SDK 3.7 C++ retrieval database.

Authoritative inputs:

* ``doc/SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt`` for C++ samples;
* ``doc/wmx3_kb/m1/chunks.jsonl`` for API symbols and programming guides.

The independent source databases use the purpose-specific Chroma collections
``samples``, ``api_symbols``, and ``guides``.  The combined database stores all
records in one ``documents`` collection while preserving the original
collection key in item metadata.  Documents retain readable source text while
a separate, retrieval-oriented ``embedding_text`` is sent to the embedding
service.

The ``api`` and ``sample`` modes embed their selected corpus into independent
databases.  The ``both`` mode copies the already stored vectors from those two
databases into one combined database, so combining them makes no embedding API
calls.

Every database is written to a fresh sibling staging directory.  It is
validated, given a manifest, and only then published over the target directory.
Use ``--dry-run`` to validate inputs and report the planned build without
creating an embedding client or writing the target Chroma database.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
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


PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = next(
    root for root in Path(__file__).resolve().parents
    if (root / "eval_test.py").is_file() and (root / "experiment/shared").is_dir()
)
for import_root in (WORKSPACE_ROOT, PROJECT_ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))

from experiment.shared.userlib.embedding_api import (
    DEFAULT_ENV_PATH,
    DEFAULT_REMOTE_MODEL,
    OPENAI_COMPATIBLE_API_KEY_ENV,
    EmbeddingApiError,
    build_embedding_client,
)
from experiment.shared.userlib.wmx3_vector_sources import (
    COLLECTION_API_SYMBOLS,
    COLLECTION_GUIDES,
    COLLECTION_KEYS,
    COLLECTION_SAMPLE,
    MANUAL_VERSION,
    SAMPLE_PARSER_VERSION,
    SOURCE_SCHEMA_VERSION,
    VECTOR_DATABASE_ROOT,
    SemanticChunk,
    TokenCounter,
    load_sample_chunks as parse_sample_chunks,
    sha256_file,
)


DOC_ROOT = WORKSPACE_ROOT / "docs/m1_knowledge"
API_CHUNK_DUMP_PATH = DOC_ROOT / "wmx3_kb" / "m1" / "chunks.jsonl"
SAMPLE_SOURCE_PATH = (
    DOC_ROOT
    / "SampleCode"
    / "WMX3API_MCEval_Samplecodes_cpp.txt"
)

SOURCE_MODES = ("api", "sample", "both")
EMBEDDING_PROVIDER = "openai-compatible"
TOKENIZER_MODES = ("auto", "tiktoken", "estimate")
SOURCE_COLLECTIONS: dict[str, tuple[str, ...]] = {
    "api": (COLLECTION_API_SYMBOLS, COLLECTION_GUIDES),
    "sample": (COLLECTION_SAMPLE,),
    "both": COLLECTION_KEYS,
}
COLLECTION_DOCUMENTS = "documents"
TARGET_COLLECTIONS: dict[str, tuple[str, ...]] = {
    "api": SOURCE_COLLECTIONS["api"],
    "sample": SOURCE_COLLECTIONS["sample"],
    "both": (COLLECTION_DOCUMENTS,),
}

KNOWLEDGE_SOURCE_SAMPLE = "wmx3_cpp_samples"
KNOWLEDGE_SOURCE_API = "wmx3_cpp_api_symbols"
KNOWLEDGE_SOURCE_GUIDES = "wmx3_cpp_guides"

DEFAULT_TARGET_TOKENS = 1200
DEFAULT_MAX_TOKENS = 1800
DEFAULT_EXPECTED_SAMPLE_COUNT = 145
DEFAULT_REMOTE_BATCH_SIZE = 32
DEFAULT_MAX_RETRIES = 3
UPSERT_BATCH_SIZE = 250
MANIFEST_FILE_NAME = "build_manifest.json"
MANIFEST_VERSION = "wmx3_cpp_vector_database_manifest_v1"
CHUNK_DUMP_SCHEMA = "wmx3_cpp_chunk_dump_v1"
MERGE_BUILD_STRATEGY = "merge_existing_vectors_v1"

SMOKE_QUERIES: dict[str, str] = {
    COLLECTION_SAMPLE: (
        "C++ sample code to initialize WMX3 and command an axis motion"
    ),
    COLLECTION_API_SYMBOLS: (
        "WMX3 C++ Motion API method signature, parameters, and return value"
    ),
    COLLECTION_GUIDES: (
        "How to initialize and use WMX3 from a C++ motion-control program"
    ),
}


@dataclass(frozen=True)
class CorpusBundle:
    """All deterministic chunks and provenance selected for one build."""

    source_mode: str
    source_files: tuple[Path, ...]
    source_hashes: dict[str, str]
    chunks: tuple[SemanticChunk, ...]
    stats: dict[str, Any]


@dataclass(frozen=True)
class VectorDatabaseTarget:
    """A Chroma directory and its logical-to-physical collection mapping."""

    path: Path
    collection_prefix: str
    collection_names: dict[str, str]


@dataclass(frozen=True)
class ExistingVectorDatabase:
    """A validated API or sample database used by ``both`` mode."""

    source_mode: str
    path: Path
    manifest: dict[str, Any]
    manifest_sha256: str
    collection_names: dict[str, str]
    collection_counts: dict[str, int]
    embedding_provider: str
    embedding_model: str
    embedding_dimension: int


def collection_keys_for_source_mode(source_mode: str) -> tuple[str, ...]:
    try:
        return SOURCE_COLLECTIONS[source_mode]
    except KeyError as exc:
        raise ValueError(
            f"source_mode must be one of {SOURCE_MODES}, got {source_mode!r}"
        ) from exc


def target_collection_keys_for_source_mode(
    source_mode: str,
) -> tuple[str, ...]:
    collection_keys_for_source_mode(source_mode)
    return TARGET_COLLECTIONS[source_mode]


def _source_label(path: Path) -> str:
    resolved = path.expanduser().resolve()
    try:
        return resolved.relative_to(PROJECT_ROOT.resolve()).as_posix()
    except ValueError:
        return resolved.as_posix()


def _positive_int_argument(value: str) -> int:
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


def _non_negative_int_argument(value: str) -> int:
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


def _positive_float_argument(value: str) -> float:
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


def _environment_positive_int(name: str, default: int) -> int:
    raw_value = os.getenv(name)
    if raw_value is None or not raw_value.strip():
        return default
    try:
        parsed = int(raw_value)
    except ValueError as exc:
        raise ValueError(
            f"{name} must be a positive integer, got {raw_value!r}"
        ) from exc
    if parsed < 1:
        raise ValueError(f"{name} must be a positive integer, got {parsed}")
    return parsed


def _validate_token_limits(target_tokens: int, max_tokens: int) -> None:
    if target_tokens < 64:
        raise ValueError("target_tokens must be at least 64")
    if max_tokens < 128:
        raise ValueError("max_tokens must be at least 128")
    if target_tokens > max_tokens:
        raise ValueError(
            "target_tokens cannot be greater than max_tokens: "
            f"{target_tokens} > {max_tokens}"
        )


def stable_chunk_id(chunk: SemanticChunk) -> str:
    """Return a deterministic ID tied to logical identity, not vector bytes."""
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


def _chunk_sort_key(chunk: SemanticChunk) -> tuple[int, str, int]:
    collection_order = {
        key: index for index, key in enumerate(COLLECTION_KEYS)
    }
    return (
        collection_order[chunk.collection_key],
        chunk.logical_id,
        int(chunk.metadata.get("part_index", 1)),
    )


def validate_chunks(
    chunks: Sequence[SemanticChunk],
    *,
    source_mode: str,
    counter: TokenCounter,
    max_tokens: int,
) -> None:
    if not chunks:
        raise ValueError(f"No chunks produced for source mode: {source_mode}")

    expected_collections = set(collection_keys_for_source_mode(source_mode))
    actual_collections = {chunk.collection_key for chunk in chunks}
    if actual_collections != expected_collections:
        raise ValueError(
            "Collection coverage mismatch: "
            f"expected {sorted(expected_collections)}, "
            f"got {sorted(actual_collections)}"
        )

    required_metadata = {
        "source",
        "source_sha256",
        "language",
        "knowledge_source",
        "chunking_strategy",
        "parent_id",
        "qualified_symbol",
        "part_index",
        "part_count",
        "embedding_token_count",
    }
    ids: list[str] = []
    logical_parts: set[tuple[str, str, int]] = set()
    for chunk in chunks:
        if not chunk.page_content.strip():
            raise ValueError(f"Empty page_content: {chunk.logical_id}")
        if not chunk.embedding_text.strip():
            raise ValueError(f"Empty embedding_text: {chunk.logical_id}")

        missing = required_metadata.difference(chunk.metadata)
        if missing:
            raise ValueError(
                f"Chunk {chunk.logical_id} is missing metadata: "
                f"{sorted(missing)}"
            )
        invalid_metadata = {
            key: type(value).__name__
            for key, value in chunk.metadata.items()
            if not isinstance(value, (str, int, float, bool))
        }
        if invalid_metadata:
            raise TypeError(
                f"Chunk {chunk.logical_id} has non-scalar metadata: "
                f"{invalid_metadata}"
            )

        part_index = int(chunk.metadata["part_index"])
        part_count = int(chunk.metadata["part_count"])
        if part_index < 1 or part_count < part_index:
            raise ValueError(
                f"Invalid part numbering for {chunk.logical_id}: "
                f"{part_index}/{part_count}"
            )
        logical_part = (
            chunk.collection_key,
            chunk.logical_id,
            part_index,
        )
        if logical_part in logical_parts:
            raise ValueError(f"Duplicate logical chunk part: {logical_part}")
        logical_parts.add(logical_part)

        actual_tokens = counter.count(chunk.embedding_text)
        recorded_tokens = int(chunk.metadata["embedding_token_count"])
        if actual_tokens != recorded_tokens:
            raise ValueError(
                f"Token count drift for {chunk.logical_id}: "
                f"metadata={recorded_tokens}, actual={actual_tokens}"
            )
        if actual_tokens > max_tokens:
            raise ValueError(
                f"Chunk exceeds {max_tokens} embedding tokens: "
                f"{chunk.logical_id} ({actual_tokens})"
            )
        ids.append(stable_chunk_id(chunk))

    if len(ids) != len(set(ids)):
        collisions = [
            chunk_id
            for chunk_id, count in Counter(ids).items()
            if count > 1
        ]
        raise ValueError(f"Stable chunk ID collision(s): {collisions[:8]}")


def load_api_chunk_dump(
    source_path: Path,
    *,
    counter: TokenCounter,
) -> tuple[tuple[SemanticChunk, ...], dict[str, Any]]:
    """Load the validated API/guide corpus without reparsing source docs."""
    path = source_path.expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"API chunk dump not found: {path}")

    required_fields = {
        "schema",
        "id",
        "collection_key",
        "logical_id",
        "page_content",
        "embedding_text",
        "metadata",
    }
    expected_collections = {
        COLLECTION_API_SYMBOLS,
        COLLECTION_GUIDES,
    }
    chunks: list[SemanticChunk] = []
    with path.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON in API chunk dump line {line_number}: "
                    f"{path}"
                ) from exc
            if not isinstance(record, dict):
                raise TypeError(
                    "API chunk dump records must be JSON objects: "
                    f"{path}:{line_number}"
                )
            missing = required_fields.difference(record)
            if missing:
                raise ValueError(
                    f"API chunk dump line {line_number} is missing fields: "
                    f"{sorted(missing)}"
                )
            if record["schema"] != CHUNK_DUMP_SCHEMA:
                raise ValueError(
                    f"Unsupported API chunk schema at line {line_number}: "
                    f"{record['schema']!r}"
                )

            collection_key = str(record["collection_key"])
            if collection_key not in expected_collections:
                raise ValueError(
                    "API chunk dump contains an unexpected collection at "
                    f"line {line_number}: {collection_key!r}"
                )
            metadata_value = record["metadata"]
            if not isinstance(metadata_value, dict):
                raise TypeError(
                    f"API chunk metadata must be an object: "
                    f"{path}:{line_number}"
                )
            page_content = str(record["page_content"])
            embedding_text = str(record["embedding_text"])
            metadata = dict(metadata_value)
            metadata["embedding_token_count"] = counter.count(
                embedding_text
            )
            metadata["tokenizer_backend"] = counter.backend
            chunk = SemanticChunk(
                collection_key=collection_key,
                logical_id=str(record["logical_id"]),
                page_content=page_content,
                embedding_text=embedding_text,
                metadata=metadata,
            )
            expected_id = stable_chunk_id(chunk)
            if str(record["id"]) != expected_id:
                raise ValueError(
                    f"API chunk ID mismatch at line {line_number}: "
                    f"expected {expected_id}, got {record['id']!r}"
                )
            chunks.append(chunk)

    actual_collections = {chunk.collection_key for chunk in chunks}
    if actual_collections != expected_collections:
        raise ValueError(
            "API chunk dump collection coverage mismatch: "
            f"expected {sorted(expected_collections)}, "
            f"got {sorted(actual_collections)}"
        )
    collection_counts = dict(sorted(Counter(
        chunk.collection_key for chunk in chunks
    ).items()))
    return tuple(chunks), {
        "schema": CHUNK_DUMP_SCHEMA,
        "source": _source_label(path),
        "source_sha256": sha256_file(path),
        "chunk_count": len(chunks),
        "collection_chunk_counts": collection_counts,
    }


def load_selected_chunks(
    source_mode: str,
    *,
    api_chunk_dump_path: Path = API_CHUNK_DUMP_PATH,
    sample_source_path: Path = SAMPLE_SOURCE_PATH,
    counter: TokenCounter | None = None,
    target_tokens: int = DEFAULT_TARGET_TOKENS,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    expected_sample_count: int | None = DEFAULT_EXPECTED_SAMPLE_COUNT,
) -> CorpusBundle:
    """Load the selected vector-ready API corpus and/or sample source."""
    collection_keys_for_source_mode(source_mode)
    _validate_token_limits(target_tokens, max_tokens)

    token_counter = counter or TokenCounter(
        DEFAULT_REMOTE_MODEL,
        mode="auto",
    )
    chunks: list[SemanticChunk] = []
    source_files: list[Path] = []
    source_hashes: dict[str, str] = {}
    stats: dict[str, Any] = {
        "source_mode": source_mode,
        "schema_version": SOURCE_SCHEMA_VERSION,
        "manual_version": MANUAL_VERSION,
        "tokenizer": {
            "model": token_counter.model,
            "mode": token_counter.mode,
            "backend": token_counter.backend,
            "fallback_reason": token_counter.fallback_reason,
        },
        "target_tokens": target_tokens,
        "max_tokens": max_tokens,
        "parsers": {},
    }

    if source_mode in {"sample", "both"}:
        sample_path = sample_source_path.expanduser().resolve()
        if not sample_path.is_file():
            raise FileNotFoundError(f"Sample source not found: {sample_path}")
        sample_hash = sha256_file(sample_path)
        sample_label = _source_label(sample_path)
        sample_result = parse_sample_chunks(
            sample_path,
            source_label=sample_label,
            source_sha256=sample_hash,
            counter=token_counter,
            target_tokens=target_tokens,
            max_tokens=max_tokens,
            expected_sample_count=expected_sample_count,
        )
        chunks.extend(sample_result.chunks)
        source_files.append(sample_path)
        source_hashes["sample"] = sample_hash
        stats["parsers"]["sample"] = {
            "parser_version": SAMPLE_PARSER_VERSION,
            **sample_result.stats,
        }

    if source_mode in {"api", "both"}:
        api_path = api_chunk_dump_path.expanduser().resolve()
        api_chunks, api_stats = load_api_chunk_dump(
            api_path,
            counter=token_counter,
        )
        chunks.extend(api_chunks)
        source_files.append(api_path)
        source_hashes["api_chunk_dump"] = str(
            api_stats["source_sha256"]
        )
        stats["parsers"]["api_corpus"] = api_stats

    ordered_chunks = tuple(sorted(chunks, key=_chunk_sort_key))
    validate_chunks(
        ordered_chunks,
        source_mode=source_mode,
        counter=token_counter,
        max_tokens=max_tokens,
    )
    stats["collection_chunk_counts"] = dict(
        sorted(Counter(
            chunk.collection_key for chunk in ordered_chunks
        ).items())
    )
    stats["chunk_count"] = len(ordered_chunks)
    return CorpusBundle(
        source_mode=source_mode,
        source_files=tuple(source_files),
        source_hashes=source_hashes,
        chunks=ordered_chunks,
        stats=stats,
    )


def _percentile(sorted_values: Sequence[int], fraction: float) -> int:
    if not sorted_values:
        return 0
    index = min(
        len(sorted_values) - 1,
        int((len(sorted_values) - 1) * fraction),
    )
    return int(sorted_values[index])


def build_corpus_report(bundle: CorpusBundle) -> dict[str, Any]:
    collections: dict[str, Any] = {}
    for collection_key in collection_keys_for_source_mode(
        bundle.source_mode
    ):
        selected = [
            chunk
            for chunk in bundle.chunks
            if chunk.collection_key == collection_key
        ]
        lengths = sorted(len(chunk.page_content) for chunk in selected)
        tokens = sorted(
            int(chunk.metadata["embedding_token_count"])
            for chunk in selected
        )
        collections[collection_key] = {
            "chunk_count": len(selected),
            "logical_unit_count": len(
                {chunk.logical_id for chunk in selected}
            ),
            "parent_count": len(
                {
                    str(chunk.metadata["parent_id"])
                    for chunk in selected
                }
            ),
            "page_content_chars": {
                "min": lengths[0] if lengths else 0,
                "mean": (
                    round(sum(lengths) / len(lengths), 1)
                    if lengths
                    else 0
                ),
                "p95": _percentile(lengths, 0.95),
                "max": lengths[-1] if lengths else 0,
            },
            "embedding_tokens": {
                "min": tokens[0] if tokens else 0,
                "mean": (
                    round(sum(tokens) / len(tokens), 1)
                    if tokens
                    else 0
                ),
                "p95": _percentile(tokens, 0.95),
                "max": tokens[-1] if tokens else 0,
            },
            "document_kinds": dict(sorted(Counter(
                str(chunk.metadata.get("doc_kind", ""))
                for chunk in selected
            ).items())),
        }
    return {
        "schema_version": SOURCE_SCHEMA_VERSION,
        "source_mode": bundle.source_mode,
        "source_files": [
            _source_label(path) for path in bundle.source_files
        ],
        "source_hashes": bundle.source_hashes,
        "chunk_count": len(bundle.chunks),
        "collections": collections,
        "parser_stats": bundle.stats,
    }


def print_chunk_report(bundle: CorpusBundle) -> None:
    report = build_corpus_report(bundle)
    print(json.dumps(report, ensure_ascii=False, indent=2))


def print_matching_chunks(
    chunks: Sequence[SemanticChunk],
    query_text: str,
    limit: int,
) -> None:
    if not query_text or limit <= 0:
        return
    query = query_text.casefold()
    matches = [
        chunk
        for chunk in chunks
        if query in chunk.page_content.casefold()
        or query in chunk.embedding_text.casefold()
        or query
        in str(chunk.metadata.get("qualified_symbol", "")).casefold()
    ][:limit]
    print(
        f"Inspection query: {query_text!r}; "
        f"matches shown: {len(matches)}"
    )
    for index, chunk in enumerate(matches, start=1):
        print(
            f"\n--- Chunk {index}: {chunk.collection_key} / "
            f"{chunk.logical_id} / {stable_chunk_id(chunk)} ---\n"
            f"{chunk.page_content}"
        )


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    destination = path.expanduser().resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def dump_chunks_jsonl(
    chunks: Sequence[SemanticChunk],
    destination: Path,
) -> None:
    path = destination.expanduser().resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as stream:
        for chunk in chunks:
            record = {
                "schema": CHUNK_DUMP_SCHEMA,
                "id": stable_chunk_id(chunk),
                "collection_key": chunk.collection_key,
                "logical_id": chunk.logical_id,
                "page_content": chunk.page_content,
                "embedding_text": chunk.embedding_text,
                "metadata": chunk.metadata,
            }
            stream.write(
                json.dumps(record, ensure_ascii=False, sort_keys=True)
                + "\n"
            )


def _batched(
    values: Sequence[Any],
    batch_size: int,
) -> Iterable[tuple[int, int]]:
    for start in range(0, len(values), batch_size):
        yield start, min(start + batch_size, len(values))


def create_embedding_backend(
    *,
    timeout: float,
    env_path: Path,
) -> Any:
    return build_embedding_client(
        model=DEFAULT_REMOTE_MODEL,
        timeout=timeout,
        env_path=env_path,
    )


def _embedding_backend_config(embedding_backend: Any) -> dict[str, str]:
    provider = getattr(embedding_backend, "provider", EMBEDDING_PROVIDER)
    if provider != EMBEDDING_PROVIDER:
        raise ValueError("Embedding backend provider is incompatible")
    model = str(
        getattr(embedding_backend, "model", DEFAULT_REMOTE_MODEL)
    ).strip()
    if model != DEFAULT_REMOTE_MODEL:
        raise ValueError("Embedding backend model is incompatible")
    return {"provider": provider, "model": model}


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
    batches = list(_batched(texts, batch_size))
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
                        "Embedding backend returned an invalid batch shape: "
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
                delay_seconds = min(2**attempt, 8)
                print(
                    "Embedding request failed; retrying in "
                    f"{delay_seconds}s "
                    f"({attempt + 1}/{max_retries})"
                )
                time.sleep(delay_seconds)

    embeddings = np.vstack(arrays)
    if embeddings.shape[0] != len(texts):
        raise ValueError(
            "Embedding row mismatch: "
            f"expected {len(texts)}, got {embeddings.shape[0]}"
        )
    return embeddings


def default_database_target(
    source_mode: str,
    *,
    collection_prefix: str | None = None,
) -> VectorDatabaseTarget:
    collection_keys = target_collection_keys_for_source_mode(source_mode)
    default_prefix = f"mccoder_wmx3_cpp_{source_mode}"
    prefix = collection_prefix or default_prefix
    prefix = re.sub(r"[^A-Za-z0-9_-]+", "_", prefix).strip("_-")
    if len(prefix) < 3:
        raise ValueError(
            f"Collection prefix is too short after normalization: {prefix!r}"
        )
    names = {
        key: f"{prefix}_{key}"
        for key in collection_keys
    }
    return VectorDatabaseTarget(
        path=VECTOR_DATABASE_ROOT / f"wmx3_cpp_{source_mode}",
        collection_prefix=prefix,
        collection_names=names,
    )


def _collection_chunks(
    chunks: Sequence[SemanticChunk],
    collection_key: str,
) -> list[SemanticChunk]:
    return [
        chunk
        for chunk in chunks
        if chunk.collection_key == collection_key
    ]


def _chunk_id_checksum(chunk_ids: Iterable[str]) -> str:
    digest = hashlib.sha256()
    for chunk_id in sorted(str(value) for value in chunk_ids):
        digest.update(chunk_id.encode("utf-8"))
        digest.update(b"\n")
    return digest.hexdigest()


def _collection_id_checksum(chunks: Sequence[SemanticChunk]) -> str:
    return _chunk_id_checksum(stable_chunk_id(chunk) for chunk in chunks)


def _load_manifest_object(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid vector database manifest: {path}") from exc
    if not isinstance(value, dict):
        raise TypeError(
            f"Vector database manifest must be a JSON object: {path}"
        )
    return value


def _require_mapping(
    value: Any,
    *,
    label: str,
) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise TypeError(f"{label} must be a JSON object")
    return value


def _validate_existing_database_storage(
    source: ExistingVectorDatabase,
) -> None:
    """Check collection existence, counts, and stored vector dimensions."""
    import chromadb

    client: Any | None = None
    try:
        client = chromadb.PersistentClient(path=str(source.path))
        for collection_key, collection_name in (
            source.collection_names.items()
        ):
            try:
                collection = client.get_collection(name=collection_name)
            except Exception as exc:
                raise ValueError(
                    f"Collection {collection_name!r} is missing from "
                    f"{source.path}"
                ) from exc

            expected_count = source.collection_counts[collection_key]
            actual_count = collection.count()
            if actual_count != expected_count:
                raise ValueError(
                    f"Record count mismatch in {source.path} / "
                    f"{collection_key}: manifest={expected_count}, "
                    f"stored={actual_count}"
                )
            if actual_count < 1:
                raise ValueError(
                    f"Cannot merge an empty collection: {collection_name}"
                )

            collection_metadata = collection.metadata or {}
            expected_metadata = {
                "schema_version": SOURCE_SCHEMA_VERSION,
                "manual_version": MANUAL_VERSION,
                "collection_key": collection_key,
                "embedding_provider": source.embedding_provider,
                "embedding_model": source.embedding_model,
                "embedding_dimension": source.embedding_dimension,
                "source_mode": source.source_mode,
            }
            for key, expected_value in expected_metadata.items():
                if collection_metadata.get(key) != expected_value:
                    raise ValueError(
                        f"Collection metadata mismatch for {key} in "
                        f"{collection_name}: expected {expected_value!r}, "
                        f"got {collection_metadata.get(key)!r}"
                    )

            sample = collection.get(
                limit=1,
                include=["embeddings"],
            )
            embeddings = sample.get("embeddings")
            if embeddings is None or len(embeddings) != 1:
                raise ValueError(
                    f"Could not read a stored vector from {collection_name}"
                )
            actual_dimension = len(embeddings[0])
            if actual_dimension != source.embedding_dimension:
                raise ValueError(
                    f"Embedding dimension mismatch in {collection_name}: "
                    f"manifest={source.embedding_dimension}, "
                    f"stored={actual_dimension}"
                )
    finally:
        _close_chroma_client(client)


def load_existing_vector_database(
    database_path: Path,
    *,
    expected_source_mode: str,
) -> ExistingVectorDatabase:
    """Load and validate one independently built source database."""
    if expected_source_mode not in {"api", "sample"}:
        raise ValueError(
            "An existing merge source must be 'api' or 'sample', got "
            f"{expected_source_mode!r}"
        )

    path = database_path.expanduser().resolve()
    manifest_path = path / MANIFEST_FILE_NAME
    if not path.is_dir() or not manifest_path.is_file():
        raise FileNotFoundError(
            f"Required {expected_source_mode} vector database not found: "
            f"{path}\nBuild it first with:\n"
            f"  python src/build_vector_db.py --source "
            f"{expected_source_mode}"
        )
    if not (path / "chroma.sqlite3").is_file():
        raise FileNotFoundError(
            f"Chroma storage is missing from {expected_source_mode} "
            f"database: {path}"
        )

    manifest = _load_manifest_object(manifest_path)
    if manifest.get("manifest_version") != MANIFEST_VERSION:
        raise ValueError(
            f"Unsupported manifest version in {manifest_path}: "
            f"{manifest.get('manifest_version')!r}"
        )
    if manifest.get("source_mode") != expected_source_mode:
        raise ValueError(
            f"Expected a {expected_source_mode!r} database at {path}, "
            f"but its manifest says {manifest.get('source_mode')!r}"
        )
    if manifest.get("schema_version") != SOURCE_SCHEMA_VERSION:
        raise ValueError(
            f"Schema version mismatch in {manifest_path}: "
            f"expected {SOURCE_SCHEMA_VERSION!r}, "
            f"got {manifest.get('schema_version')!r}"
        )
    if manifest.get("manual_version") != MANUAL_VERSION:
        raise ValueError(
            f"Manual version mismatch in {manifest_path}: "
            f"expected {MANUAL_VERSION!r}, "
            f"got {manifest.get('manual_version')!r}"
        )

    embedding = _require_mapping(
        manifest.get("embedding"),
        label=f"{manifest_path}: embedding",
    )
    provider = str(embedding.get("provider", ""))
    model = str(embedding.get("model", ""))
    if not provider or not model:
        raise ValueError(
            f"Embedding provider/model is missing from {manifest_path}"
        )
    if (
        provider != EMBEDDING_PROVIDER
        or model != DEFAULT_REMOTE_MODEL
    ):
        raise ValueError(
            f"Cannot merge incompatible embeddings in {manifest_path}: "
            "expected a supported provider with "
            f"{DEFAULT_REMOTE_MODEL}, "
            f"got {provider}/{model}"
        )

    expected_keys = set(
        collection_keys_for_source_mode(expected_source_mode)
    )
    target_manifest = _require_mapping(
        manifest.get("target"),
        label=f"{manifest_path}: target",
    )
    raw_collection_names = _require_mapping(
        target_manifest.get("collections"),
        label=f"{manifest_path}: target.collections",
    )
    collection_manifest = _require_mapping(
        manifest.get("collections"),
        label=f"{manifest_path}: collections",
    )
    if set(raw_collection_names) != expected_keys:
        raise ValueError(
            f"Collection mapping mismatch in {manifest_path}: "
            f"expected {sorted(expected_keys)}, "
            f"got {sorted(raw_collection_names)}"
        )
    if set(collection_manifest) != expected_keys:
        raise ValueError(
            f"Collection stats mismatch in {manifest_path}: "
            f"expected {sorted(expected_keys)}, "
            f"got {sorted(collection_manifest)}"
        )

    collection_names: dict[str, str] = {}
    collection_counts: dict[str, int] = {}
    dimensions: set[int] = set()
    for collection_key in sorted(expected_keys):
        collection_name = str(raw_collection_names[collection_key])
        if not collection_name:
            raise ValueError(
                f"Empty collection name for {collection_key} in "
                f"{manifest_path}"
            )
        stats = _require_mapping(
            collection_manifest[collection_key],
            label=(
                f"{manifest_path}: collections.{collection_key}"
            ),
        )
        if str(stats.get("name", "")) != collection_name:
            raise ValueError(
                f"Collection name drift for {collection_key} in "
                f"{manifest_path}"
            )
        try:
            record_count = int(stats["record_count"])
            dimension = int(stats["embedding_dimension"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(
                f"Invalid collection stats for {collection_key} in "
                f"{manifest_path}"
            ) from exc
        if record_count < 1 or dimension < 1:
            raise ValueError(
                f"Non-positive collection count/dimension for "
                f"{collection_key} in {manifest_path}"
            )
        collection_names[collection_key] = collection_name
        collection_counts[collection_key] = record_count
        dimensions.add(dimension)

    if len(dimensions) != 1:
        raise ValueError(
            f"Collections use different embedding dimensions in "
            f"{manifest_path}: {sorted(dimensions)}"
        )
    source = ExistingVectorDatabase(
        source_mode=expected_source_mode,
        path=path,
        manifest=manifest,
        manifest_sha256=sha256_file(manifest_path),
        collection_names=collection_names,
        collection_counts=collection_counts,
        embedding_provider=provider,
        embedding_model=model,
        embedding_dimension=next(iter(dimensions)),
    )
    _validate_existing_database_storage(source)
    return source


def prepare_existing_database_merge(
    *,
    api_database_path: Path,
    sample_database_path: Path,
    target_path: Path | None = None,
) -> tuple[ExistingVectorDatabase, ExistingVectorDatabase]:
    """Validate the two source databases and their vector compatibility."""
    api_source = load_existing_vector_database(
        api_database_path,
        expected_source_mode="api",
    )
    sample_source = load_existing_vector_database(
        sample_database_path,
        expected_source_mode="sample",
    )
    sources = (api_source, sample_source)
    if api_source.path == sample_source.path:
        raise ValueError("API and sample database paths must be different")
    if target_path is not None:
        resolved_target = target_path.expanduser().resolve()
        for source in sources:
            if resolved_target == source.path:
                raise ValueError(
                    "The combined target cannot overwrite a source "
                    f"database: {resolved_target}"
                )

    compatibility = {
        (
            source.embedding_provider,
            source.embedding_model,
            source.embedding_dimension,
        )
        for source in sources
    }
    if len(compatibility) != 1:
        details = ", ".join(
            (
                f"{source.source_mode}="
                f"{source.embedding_provider}/"
                f"{source.embedding_model}/"
                f"{source.embedding_dimension}"
            )
            for source in sources
        )
        raise ValueError(
            "Cannot merge databases with incompatible embeddings: "
            f"{details}"
        )
    return sources


def write_staged_database(
    bundle: CorpusBundle,
    embedding_backend: Any,
    *,
    staging_path: Path,
    target: VectorDatabaseTarget,
    batch_size: int,
    max_retries: int,
) -> tuple[Any, dict[str, Any], dict[str, dict[str, Any]]]:
    """Embed each logical collection and write it to a fresh Chroma path."""
    import chromadb
    import numpy as np

    if bundle.source_mode == "both":
        raise ValueError(
            "both mode must merge the existing API and sample databases; "
            "it cannot embed a combined raw corpus"
        )
    if staging_path.exists():
        raise FileExistsError(f"Staging path already exists: {staging_path}")
    staging_path.mkdir(parents=True, exist_ok=False)
    client = chromadb.PersistentClient(path=str(staging_path))
    collections: dict[str, Any] = {}
    collection_stats: dict[str, dict[str, Any]] = {}
    expected_dimension: int | None = None
    embedding_config = _embedding_backend_config(embedding_backend)

    for collection_key in collection_keys_for_source_mode(
        bundle.source_mode
    ):
        selected = _collection_chunks(bundle.chunks, collection_key)
        if not selected:
            raise ValueError(
                f"No chunks available for collection: {collection_key}"
            )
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

        collection_name = target.collection_names[collection_key]
        collection = client.get_or_create_collection(
            name=collection_name,
            metadata={
                "hnsw:space": "cosine",
                "schema_version": SOURCE_SCHEMA_VERSION,
                "manual_version": MANUAL_VERSION,
                "collection_key": collection_key,
                "embedding_provider": embedding_config["provider"],
                "embedding_model": embedding_config["model"],
                "embedding_dimension": dimension,
                "source_mode": bundle.source_mode,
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
        for start, end in _batched(ids, UPSERT_BATCH_SIZE):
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
            "name": collection_name,
            "record_count": stored_count,
            "embedding_dimension": dimension,
            "chunk_id_sha256": _collection_id_checksum(selected),
        }
    return client, collections, collection_stats


def validate_staged_database(
    collections: Mapping[str, Any],
    embedding_backend: Any,
    *,
    batch_size: int,
    max_retries: int,
) -> list[dict[str, Any]]:
    """Run one non-brittle C++ retrieval smoke query per collection."""
    collection_keys = tuple(collections)
    query_vectors = generate_embeddings(
        [SMOKE_QUERIES[key] for key in collection_keys],
        embedding_backend,
        batch_size=batch_size,
        max_retries=max_retries,
    )
    results: list[dict[str, Any]] = []
    for index, collection_key in enumerate(collection_keys):
        collection = collections[collection_key]
        query = SMOKE_QUERIES[collection_key]
        response = collection.query(
            query_embeddings=[query_vectors[index].tolist()],
            n_results=min(3, collection.count()),
            include=["documents", "distances", "metadatas"],
        )
        returned_ids = response.get("ids", [[]])[0]
        returned_metadatas = response.get("metadatas", [[]])[0]
        if not returned_ids or not returned_metadatas:
            raise ValueError(
                f"Validation query returned no result: {collection_key}"
            )
        top_metadata = returned_metadatas[0]
        if top_metadata.get("collection_key") != collection_key:
            raise ValueError(
                f"Validation returned the wrong collection metadata: "
                f"expected {collection_key}, "
                f"got {top_metadata.get('collection_key')}"
            )
        distances = response.get("distances", [[]])[0]
        record = {
            "collection_key": collection_key,
            "query": query,
            "top_id": returned_ids[0],
            "top_distance": (
                float(distances[0]) if distances else None
            ),
            "top_qualified_symbol": str(
                top_metadata.get("qualified_symbol", "")
            ),
            "top_source": str(top_metadata.get("source", "")),
        }
        results.append(record)
        print(
            f"Validation {collection_key}: "
            f"{record['top_qualified_symbol']} "
            f"(distance={record['top_distance']})"
        )
    return results


def _copy_existing_collection(
    source_collection: Any,
    target_collection: Any,
    *,
    source: ExistingVectorDatabase,
    collection_key: str,
) -> list[str]:
    """Copy stored vectors and payloads without calling an embedder."""
    import numpy as np

    expected_count = source.collection_counts[collection_key]
    copied_ids: list[str] = []
    for start, end in _batched(
        range(expected_count),
        UPSERT_BATCH_SIZE,
    ):
        response = source_collection.get(
            limit=end - start,
            offset=start,
            include=["embeddings", "documents", "metadatas"],
        )
        raw_ids = response.get("ids")
        raw_embeddings = response.get("embeddings")
        raw_documents = response.get("documents")
        raw_metadatas = response.get("metadatas")
        batch_count = end - start
        if (
            raw_ids is None
            or raw_embeddings is None
            or raw_documents is None
            or raw_metadatas is None
            or len(raw_ids) != batch_count
            or len(raw_embeddings) != batch_count
            or len(raw_documents) != batch_count
            or len(raw_metadatas) != batch_count
        ):
            raise ValueError(
                f"Incomplete Chroma batch while copying "
                f"{source.source_mode}/{collection_key} at offset {start}"
            )

        ids = [str(value) for value in raw_ids]
        matrix = np.asarray(raw_embeddings, dtype=np.float32)
        if (
            matrix.shape
            != (batch_count, source.embedding_dimension)
            or not np.isfinite(matrix).all()
        ):
            raise ValueError(
                f"Invalid stored embeddings while copying "
                f"{source.source_mode}/{collection_key}: {matrix.shape}"
            )
        if any(not isinstance(value, str) for value in raw_documents):
            raise TypeError(
                f"Documents must be strings in "
                f"{source.source_mode}/{collection_key}"
            )
        if any(not isinstance(value, Mapping) for value in raw_metadatas):
            raise TypeError(
                f"Metadata must be present in "
                f"{source.source_mode}/{collection_key}"
            )

        target_collection.upsert(
            ids=ids,
            embeddings=matrix.tolist(),
            documents=list(raw_documents),
            metadatas=[dict(value) for value in raw_metadatas],
        )
        copied_ids.extend(ids)

    if len(copied_ids) != len(set(copied_ids)):
        raise ValueError(
            f"Duplicate IDs found in {source.source_mode}/{collection_key}"
        )

    checksum = _chunk_id_checksum(copied_ids)
    source_stats = _require_mapping(
        source.manifest["collections"][collection_key],
        label=(
            f"{source.path / MANIFEST_FILE_NAME}: "
            f"collections.{collection_key}"
        ),
    )
    expected_checksum = source_stats.get("chunk_id_sha256")
    if expected_checksum is not None and str(expected_checksum) != checksum:
        raise ValueError(
            f"Chunk ID checksum mismatch while copying "
            f"{source.source_mode}/{collection_key}"
        )
    return copied_ids


def write_staged_merged_database(
    sources: Sequence[ExistingVectorDatabase],
    *,
    staging_path: Path,
    target: VectorDatabaseTarget,
) -> tuple[Any, dict[str, Any], dict[str, dict[str, Any]]]:
    """Copy all source collections into a fresh combined Chroma path."""
    import chromadb

    if staging_path.exists():
        raise FileExistsError(f"Staging path already exists: {staging_path}")
    staging_path.mkdir(parents=True, exist_ok=False)
    target_client: Any | None = None
    source_clients: list[Any] = []
    try:
        target_client = chromadb.PersistentClient(path=str(staging_path))
        if set(target.collection_names) != {COLLECTION_DOCUMENTS}:
            raise ValueError(
                "The combined database must have exactly one logical "
                f"collection: {COLLECTION_DOCUMENTS}"
            )
        first_source = sources[0]
        target_name = target.collection_names[COLLECTION_DOCUMENTS]
        target_collection = target_client.create_collection(
            name=target_name,
            metadata={
                "hnsw:space": "cosine",
                "schema_version": SOURCE_SCHEMA_VERSION,
                "manual_version": MANUAL_VERSION,
                "collection_key": COLLECTION_DOCUMENTS,
                "embedding_provider": first_source.embedding_provider,
                "embedding_model": first_source.embedding_model,
                "embedding_dimension": first_source.embedding_dimension,
                "source_mode": "both",
                "build_strategy": MERGE_BUILD_STRATEGY,
            },
        )
        copied_ids: list[str] = []
        copied_id_set: set[str] = set()
        source_collection_counts: dict[str, int] = {}
        for source in sources:
            source_client = chromadb.PersistentClient(
                path=str(source.path)
            )
            source_clients.append(source_client)
            for collection_key in collection_keys_for_source_mode(
                source.source_mode
            ):
                source_collection = source_client.get_collection(
                    name=source.collection_names[collection_key]
                )
                source_ids = _copy_existing_collection(
                    source_collection,
                    target_collection,
                    source=source,
                    collection_key=collection_key,
                )
                duplicates = copied_id_set.intersection(source_ids)
                if duplicates:
                    raise ValueError(
                        "Duplicate IDs across source collections: "
                        f"{sorted(duplicates)[:8]}"
                    )
                copied_ids.extend(source_ids)
                copied_id_set.update(source_ids)
                source_collection_counts[collection_key] = len(source_ids)

        expected_count = sum(
            sum(source.collection_counts.values())
            for source in sources
        )
        stored_count = target_collection.count()
        if stored_count != expected_count:
            raise ValueError(
                "Combined record count mismatch: "
                f"expected {expected_count}, got {stored_count}"
            )
        collections = {COLLECTION_DOCUMENTS: target_collection}
        collection_stats = {
            COLLECTION_DOCUMENTS: {
                "name": target_name,
                "record_count": stored_count,
                "embedding_dimension": first_source.embedding_dimension,
                "chunk_id_sha256": _chunk_id_checksum(copied_ids),
                "source_collection_counts": source_collection_counts,
            }
        }
        return target_client, collections, collection_stats
    except Exception:
        _close_chroma_client(target_client)
        raise
    finally:
        for source_client in source_clients:
            _close_chroma_client(source_client)


def validate_merged_database_without_api(
    collections: Mapping[str, Any],
) -> list[dict[str, Any]]:
    """Smoke-query each collection with one vector already stored in it."""
    import numpy as np

    results: list[dict[str, Any]] = []
    for collection_key, collection in collections.items():
        sample = collection.get(
            limit=1,
            include=["embeddings"],
        )
        sample_ids = sample.get("ids")
        sample_embeddings = sample.get("embeddings")
        if (
            sample_ids is None
            or sample_embeddings is None
            or len(sample_ids) != 1
            or len(sample_embeddings) != 1
        ):
            raise ValueError(
                f"Could not read a validation vector: {collection_key}"
            )
        query_vector = np.asarray(
            sample_embeddings[0],
            dtype=np.float32,
        )
        response = collection.query(
            query_embeddings=[query_vector.tolist()],
            n_results=min(3, collection.count()),
            include=["documents", "distances", "metadatas"],
        )
        returned_ids = response.get("ids", [[]])[0]
        returned_metadatas = response.get("metadatas", [[]])[0]
        if not returned_ids or not returned_metadatas:
            raise ValueError(
                f"Validation query returned no result: {collection_key}"
            )
        top_metadata = returned_metadatas[0]
        expected_metadata_keys = (
            set(COLLECTION_KEYS)
            if collection_key == COLLECTION_DOCUMENTS
            else {collection_key}
        )
        if (
            not isinstance(top_metadata, Mapping)
            or top_metadata.get("collection_key")
            not in expected_metadata_keys
        ):
            raise ValueError(
                f"Validation returned wrong collection metadata for "
                f"{collection_key}"
            )
        distances = response.get("distances", [[]])[0]
        record = {
            "collection_key": collection_key,
            "query": f"stored_vector:{sample_ids[0]}",
            "top_id": returned_ids[0],
            "top_distance": (
                float(distances[0]) if distances else None
            ),
            "top_qualified_symbol": str(
                top_metadata.get("qualified_symbol", "")
            ),
            "top_source": str(top_metadata.get("source", "")),
            "top_source_collection_key": str(
                top_metadata.get("collection_key", "")
            ),
        }
        results.append(record)
        print(
            f"Validation {collection_key}: reused stored vector "
            f"{sample_ids[0]} (distance={record['top_distance']})"
        )
    return results


def build_existing_database_merge_report(
    sources: Sequence[ExistingVectorDatabase],
    *,
    target: VectorDatabaseTarget,
) -> dict[str, Any]:
    first_source = sources[0]
    return {
        "build_strategy": MERGE_BUILD_STRATEGY,
        "embedding_api_calls": 0,
        "embedding": {
            "provider": first_source.embedding_provider,
            "model": first_source.embedding_model,
            "dimension": first_source.embedding_dimension,
        },
        "sources": [
            {
                "source_mode": source.source_mode,
                "path": source.path.as_posix(),
                "manifest_sha256": source.manifest_sha256,
                "collections": {
                    key: {
                        "name": source.collection_names[key],
                        "record_count": source.collection_counts[key],
                    }
                    for key in collection_keys_for_source_mode(
                        source.source_mode
                    )
                },
            }
            for source in sources
        ],
        "target": {
            "path": target.path.expanduser().resolve().as_posix(),
            "collections": dict(target.collection_names),
        },
        "record_count": sum(
            sum(source.collection_counts.values())
            for source in sources
        ),
    }


def create_merged_build_manifest(
    sources: Sequence[ExistingVectorDatabase],
    *,
    target: VectorDatabaseTarget,
    collection_stats: Mapping[str, Mapping[str, Any]],
    validation_results: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Create a traceable manifest for a zero-API vector merge."""
    first_source = sources[0]
    corpus_collections: dict[str, Any] = {}
    for source in sources:
        source_report = source.manifest.get("corpus_report")
        report_collections = (
            source_report.get("collections", {})
            if isinstance(source_report, Mapping)
            else {}
        )
        for collection_key in collection_keys_for_source_mode(
            source.source_mode
        ):
            inherited = report_collections.get(collection_key)
            corpus_collections[collection_key] = (
                dict(inherited)
                if isinstance(inherited, Mapping)
                else {
                    "chunk_count": source.collection_counts[
                        collection_key
                    ]
                }
            )

    source_records = [
        {
            "kind": f"{source.source_mode}_vector_database",
            "path": source.path.as_posix(),
            "manifest_path": (
                source.path / MANIFEST_FILE_NAME
            ).as_posix(),
            "manifest_sha256": source.manifest_sha256,
        }
        for source in sources
    ]
    return {
        "manifest_version": MANIFEST_VERSION,
        "built_at_utc": datetime.now(timezone.utc).isoformat(),
        "schema_version": SOURCE_SCHEMA_VERSION,
        "manual_version": MANUAL_VERSION,
        "source_mode": "both",
        "build_strategy": MERGE_BUILD_STRATEGY,
        "embedding_api_calls": 0,
        "sources": source_records,
        "parser_versions": {
            "sample": SAMPLE_PARSER_VERSION,
            "api_corpus": CHUNK_DUMP_SCHEMA,
        },
        "embedding": {
            "provider": first_source.embedding_provider,
            "model": first_source.embedding_model,
            "dimension": first_source.embedding_dimension,
            "api_calls": 0,
            "vectors_reused": True,
        },
        "target": {
            "path": target.path.as_posix(),
            "collection_prefix": target.collection_prefix,
            "collections": dict(target.collection_names),
        },
        "collections": {
            key: dict(value)
            for key, value in collection_stats.items()
        },
        "validation": [dict(item) for item in validation_results],
        "corpus_report": {
            "schema_version": SOURCE_SCHEMA_VERSION,
            "source_mode": "both",
            "source_databases": [
                source.path.as_posix() for source in sources
            ],
            "source_manifest_hashes": {
                source.source_mode: source.manifest_sha256
                for source in sources
            },
            "chunk_count": sum(
                int(stats["record_count"])
                for stats in collection_stats.values()
            ),
            "collections": corpus_collections,
        },
    }


def create_build_manifest(
    bundle: CorpusBundle,
    *,
    embedding_config: Mapping[str, str],
    target: VectorDatabaseTarget,
    collection_stats: Mapping[str, Mapping[str, Any]],
    validation_results: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    source_records: list[dict[str, str]] = []
    if "sample" in bundle.source_hashes:
        source_records.append(
            {
                "kind": "sample",
                "path": str(
                    bundle.stats["parsers"]["sample"]["source"]
                ),
                "sha256": bundle.source_hashes["sample"],
            }
        )
    if "api_chunk_dump" in bundle.source_hashes:
        source_records.append(
            {
                "kind": "api_chunk_dump",
                "path": str(
                    bundle.stats["parsers"]["api_corpus"]["source"]
                ),
                "sha256": bundle.source_hashes["api_chunk_dump"],
            }
        )
    return {
        "manifest_version": MANIFEST_VERSION,
        "built_at_utc": datetime.now(timezone.utc).isoformat(),
        "schema_version": SOURCE_SCHEMA_VERSION,
        "manual_version": MANUAL_VERSION,
        "source_mode": bundle.source_mode,
        "sources": source_records,
        "parser_versions": {
            "sample": SAMPLE_PARSER_VERSION,
            "api_corpus": CHUNK_DUMP_SCHEMA,
        },
        "embedding": {
            "provider": embedding_config["provider"],
            "model": embedding_config["model"],
        },
        "target": {
            "path": target.path.as_posix(),
            "collection_prefix": target.collection_prefix,
            "collections": dict(target.collection_names),
        },
        "collections": {
            key: dict(value)
            for key, value in collection_stats.items()
        },
        "validation": [dict(item) for item in validation_results],
        "corpus_report": build_corpus_report(bundle),
    }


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
        raise ValueError(
            f"Refusing to remove path outside {parent}: {resolved}"
        ) from exc
    if resolved == parent:
        raise ValueError(f"Refusing to remove parent directory: {resolved}")
    shutil.rmtree(resolved)


def _target_is_managed_database(path: Path) -> bool:
    if not path.exists():
        return True
    if not path.is_dir() or path.is_symlink():
        return False
    entries = list(path.iterdir())
    if not entries:
        return True
    return (
        (path / MANIFEST_FILE_NAME).is_file()
        or (path / "chroma.sqlite3").is_file()
    )


def publish_staged_database(
    staging_path: Path,
    target_path: Path,
    *,
    allow_unmanaged_target: bool = False,
) -> None:
    """Publish a staged directory with rollback if the final rename fails."""
    staging = staging_path.resolve()
    target = target_path.expanduser().resolve()
    if not staging.is_dir():
        raise FileNotFoundError(f"Staging database not found: {staging}")
    if staging.parent != target.parent:
        raise ValueError(
            "Staging and target must be siblings for atomic publication"
        )
    if target == target.parent:
        raise ValueError(f"Unsafe database target: {target}")
    if (
        target.exists()
        and not allow_unmanaged_target
        and not _target_is_managed_database(target)
    ):
        raise ValueError(
            "Refusing to replace a non-empty directory that does not look "
            f"like a managed Chroma database: {target}. "
            "Use --allow-unmanaged-target only after checking the path."
        )

    backup = target.parent / (
        f".{target.name}.backup-{uuid.uuid4().hex}"
    )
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

    if moved_existing and backup.exists():
        try:
            _safe_remove_tree(backup, allowed_parent=target.parent)
        except OSError as exc:
            print(
                f"Warning: published database, but could not remove "
                f"backup {backup}: {exc}",
                file=sys.stderr,
            )


def build_vector_database(
    bundle: CorpusBundle,
    embedding_backend: Any,
    *,
    target: VectorDatabaseTarget,
    batch_size: int,
    max_retries: int,
    skip_validation: bool = False,
    allow_unmanaged_target: bool = False,
) -> dict[str, Any]:
    """Build, validate, manifest, and publish a complete database."""
    embedding_config = _embedding_backend_config(embedding_backend)
    target_path = target.path.expanduser().resolve()
    target_path.parent.mkdir(parents=True, exist_ok=True)
    staging_path = target_path.parent / (
        f".{target_path.name}.staging-{uuid.uuid4().hex}"
    )
    client: Any | None = None
    collections: dict[str, Any] = {}
    try:
        client, collections, collection_stats = write_staged_database(
            bundle,
            embedding_backend,
            staging_path=staging_path,
            target=target,
            batch_size=batch_size,
            max_retries=max_retries,
        )
        validation_results = (
            []
            if skip_validation
            else validate_staged_database(
                collections,
                embedding_backend,
                batch_size=batch_size,
                max_retries=max_retries,
            )
        )
        manifest = create_build_manifest(
            bundle,
            embedding_config=embedding_config,
            target=target,
            collection_stats=collection_stats,
            validation_results=validation_results,
        )
        _write_json(staging_path / MANIFEST_FILE_NAME, manifest)
        collections.clear()
        _close_chroma_client(client)
        client = None
        publish_staged_database(
            staging_path,
            target_path,
            allow_unmanaged_target=allow_unmanaged_target,
        )
        return manifest
    except Exception:
        collections.clear()
        _close_chroma_client(client)
        if staging_path.exists():
            _safe_remove_tree(
                staging_path,
                allowed_parent=target_path.parent,
            )
        raise


def merge_existing_vector_databases(
    sources: Sequence[ExistingVectorDatabase],
    *,
    target: VectorDatabaseTarget,
    skip_validation: bool = False,
    allow_unmanaged_target: bool = False,
) -> dict[str, Any]:
    """Merge existing API and sample vectors and publish atomically."""
    if tuple(source.source_mode for source in sources) != (
        "api",
        "sample",
    ):
        raise ValueError(
            "Merge sources must be ordered as one API database followed "
            "by one sample database"
        )
    target_path = target.path.expanduser().resolve()
    for source in sources:
        if target_path == source.path:
            raise ValueError(
                "The combined target cannot overwrite a source database: "
                f"{target_path}"
            )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    staging_path = target_path.parent / (
        f".{target_path.name}.staging-{uuid.uuid4().hex}"
    )
    client: Any | None = None
    collections: dict[str, Any] = {}
    try:
        client, collections, collection_stats = (
            write_staged_merged_database(
                sources,
                staging_path=staging_path,
                target=target,
            )
        )
        validation_results = (
            []
            if skip_validation
            else validate_merged_database_without_api(collections)
        )
        manifest = create_merged_build_manifest(
            sources,
            target=target,
            collection_stats=collection_stats,
            validation_results=validation_results,
        )
        _write_json(staging_path / MANIFEST_FILE_NAME, manifest)
        collections.clear()
        _close_chroma_client(client)
        client = None
        publish_staged_database(
            staging_path,
            target_path,
            allow_unmanaged_target=allow_unmanaged_target,
        )
        return manifest
    except Exception:
        collections.clear()
        _close_chroma_client(client)
        if staging_path.exists():
            _safe_remove_tree(
                staging_path,
                allowed_parent=target_path.parent,
            )
        raise


def parse_args(
    argv: Sequence[str] | None = None,
) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--source",
        choices=SOURCE_MODES,
        default="both",
        help=(
            "api builds api_symbols+guides; sample builds samples; "
            "both merges those two existing databases without embedding."
        ),
    )
    parser.add_argument(
        "--batch-size",
        type=_positive_int_argument,
        help="Texts sent in one embedding request.",
    )
    parser.add_argument(
        "--max-retries",
        type=_non_negative_int_argument,
        default=DEFAULT_MAX_RETRIES,
        help="Retries for each failed embedding request.",
    )
    parser.add_argument(
        "--timeout",
        type=_positive_float_argument,
        default=60.0,
        help="Embedding request timeout in seconds.",
    )
    parser.add_argument(
        "--env-path",
        type=Path,
        default=DEFAULT_ENV_PATH,
        help="Environment file containing the embedding endpoint and key.",
    )
    parser.add_argument(
        "--tokenizer",
        choices=TOKENIZER_MODES,
        default="auto",
        help="Token-counting backend; auto falls back to an offline estimate.",
    )
    parser.add_argument(
        "--target-tokens",
        type=_positive_int_argument,
        default=DEFAULT_TARGET_TOKENS,
        help="Preferred embedding chunk size.",
    )
    parser.add_argument(
        "--max-tokens",
        type=_positive_int_argument,
        default=DEFAULT_MAX_TOKENS,
        help="Hard upper bound for each embedding_text.",
    )
    parser.add_argument(
        "--api-chunks-path",
        type=Path,
        default=API_CHUNK_DUMP_PATH,
        help="Validated WMX3 API/guide semantic chunk dump.",
    )
    parser.add_argument(
        "--sample-source-path",
        type=Path,
        default=SAMPLE_SOURCE_PATH,
        help="Authoritative WMX3 C++ sample corpus.",
    )
    parser.add_argument(
        "--expected-sample-count",
        type=_positive_int_argument,
        default=DEFAULT_EXPECTED_SAMPLE_COUNT,
        help="Fail if the delimiter-defined parent sample count changes.",
    )
    parser.add_argument(
        "--database-path",
        type=Path,
        help="Override the source/model-derived Chroma directory.",
    )
    parser.add_argument(
        "--api-database-path",
        type=Path,
        default=default_database_target("api").path,
        help="Existing API database copied by --source both.",
    )
    parser.add_argument(
        "--sample-database-path",
        type=Path,
        default=default_database_target("sample").path,
        help="Existing sample database copied by --source both.",
    )
    parser.add_argument(
        "--collection-prefix",
        help="Override the common prefix of physical collection names.",
    )
    parser.add_argument(
        "--allow-unmanaged-target",
        action="store_true",
        help=(
            "Allow replacement of a non-empty target without a Chroma or "
            "builder manifest marker."
        ),
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help=(
            "Load/report only; do not create an embedding client or "
            "write Chroma."
        ),
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Skip C++ retrieval smoke queries before publication.",
    )
    parser.add_argument(
        "--report-path",
        type=Path,
        help="Write the parsing/chunking report as JSON.",
    )
    parser.add_argument(
        "--dump-chunks-path",
        type=Path,
        help="Write page_content, embedding_text, and metadata as JSONL.",
    )
    parser.add_argument(
        "--inspect",
        default="",
        help="Print chunks containing this symbol or text.",
    )
    parser.add_argument(
        "--show-samples",
        type=_non_negative_int_argument,
        default=3,
        help="Maximum chunks printed for --inspect.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    default_target = default_database_target(
        args.source,
        collection_prefix=args.collection_prefix,
    )
    target = VectorDatabaseTarget(
        path=(
            args.database_path.expanduser().resolve()
            if args.database_path is not None
            else default_target.path
        ),
        collection_prefix=default_target.collection_prefix,
        collection_names=default_target.collection_names,
    )
    print(f"Target database: {target.path}")
    for key, name in target.collection_names.items():
        print(f"Target collection [{key}]: {name}")

    if args.source == "both":
        if args.inspect:
            raise ValueError(
                "--inspect reads source chunks and is only available with "
                "--source api or --source sample"
            )
        if args.dump_chunks_path is not None:
            raise ValueError(
                "--dump-chunks-path cannot reconstruct embedding_text from "
                "Chroma; use --source api or --source sample"
            )
        sources = prepare_existing_database_merge(
            api_database_path=args.api_database_path,
            sample_database_path=args.sample_database_path,
            target_path=target.path,
        )
        report = build_existing_database_merge_report(
            sources,
            target=target,
        )
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if args.report_path is not None:
            _write_json(args.report_path, report)
            print(
                "Merge report: "
                f"{args.report_path.expanduser().resolve()}"
            )
        print(
            "Embedding reuse: "
            f"{sources[0].embedding_provider}/"
            f"{sources[0].embedding_model}/"
            f"{sources[0].embedding_dimension}"
        )
        print("Embedding API calls for this merge: 0")
        if args.dry_run:
            print(
                "Dry run complete: both source databases are compatible; "
                "no embedding client was created and no target database "
                "was written."
            )
            return 0

        manifest = merge_existing_vector_databases(
            sources,
            target=target,
            skip_validation=args.skip_validation,
            allow_unmanaged_target=args.allow_unmanaged_target,
        )
        print(f"Published combined vector database: {target.path}")
        for key, value in manifest["collections"].items():
            print(
                f"Collection [{key}]: {value['name']} "
                f"({value['record_count']} records)"
            )
        print("Embedding API calls: 0")
        print(f"Manifest: {target.path / MANIFEST_FILE_NAME}")
        return 0

    _validate_token_limits(args.target_tokens, args.max_tokens)
    counter = TokenCounter(DEFAULT_REMOTE_MODEL, mode=args.tokenizer)
    bundle = load_selected_chunks(
        args.source,
        api_chunk_dump_path=args.api_chunks_path,
        sample_source_path=args.sample_source_path,
        counter=counter,
        target_tokens=args.target_tokens,
        max_tokens=args.max_tokens,
        expected_sample_count=args.expected_sample_count,
    )
    print_chunk_report(bundle)
    print_matching_chunks(
        bundle.chunks,
        args.inspect,
        args.show_samples,
    )
    report = build_corpus_report(bundle)
    if args.report_path is not None:
        _write_json(args.report_path, report)
        print(f"Chunk report: {args.report_path.expanduser().resolve()}")
    if args.dump_chunks_path is not None:
        dump_chunks_jsonl(bundle.chunks, args.dump_chunks_path)
        print(
            "Chunk dump: "
            f"{args.dump_chunks_path.expanduser().resolve()}"
        )
    print(f"Embedding provider: {EMBEDDING_PROVIDER}")
    print(f"Embedding model: {DEFAULT_REMOTE_MODEL}")
    print(
        "Embedding API key environment variable: "
        f"{OPENAI_COMPATIBLE_API_KEY_ENV}"
    )
    print(f"Tokenizer backend: {counter.backend}")
    if args.dry_run:
        print(
            "Dry run complete: no embedding client was created and no "
            "vector database was written."
        )
        return 0

    batch_size = args.batch_size
    if batch_size is None:
        batch_size = _environment_positive_int(
            "EMBEDDING_API_BATCH_SIZE",
            DEFAULT_REMOTE_BATCH_SIZE,
        )
    embedding_backend = create_embedding_backend(
        timeout=args.timeout,
        env_path=args.env_path,
    )
    manifest = build_vector_database(
        bundle,
        embedding_backend,
        target=target,
        batch_size=batch_size,
        max_retries=args.max_retries,
        skip_validation=args.skip_validation,
        allow_unmanaged_target=args.allow_unmanaged_target,
    )
    print(f"Published vector database: {target.path}")
    for key, value in manifest["collections"].items():
        print(
            f"Collection [{key}]: {value['name']} "
            f"({value['record_count']} records)"
        )
    print(f"Manifest: {target.path / MANIFEST_FILE_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
