"""Build and query M4's host-side Chroma retrieval-history index.

The checked-in SQLite history remains the auditable source for offline import
and inspection. Fresh tasks query this persisted vector index exactly once
before the first coding-model request. No retrieval-history tool is exposed to
the Agent.
"""

from __future__ import annotations

import argparse
from contextlib import suppress
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
from time import perf_counter
from typing import Any, Callable
import uuid

import numpy as np

from experiment.shared.userlib.embedding_api import (
    DEFAULT_REMOTE_MODEL,
    build_embedding_client,
    OPENAI_COMPATIBLE_API_KEY_ENV,
    OpenAICompatibleEmbeddingClient,
)

from .retrieval_history import (
    MAX_PROMPT_HISTORY_BYTES,
    MAX_PROMPT_HISTORY_HIT_BYTES,
    HistoryError,
    _bounded_hit,
    database_path as source_database_path,
    load_history_paths,
)


SCHEMA_VERSION = 1
COLLECTION_NAME = "m4_retrieval_history"
MANIFEST_NAME = "build_manifest.json"
DEFAULT_VECTOR_DATABASE_PATH = Path(__file__).resolve().parents[3] / "memory/initial_experience/vector_database"
MAX_QUERY_UTF8_BYTES = 20_000
EMPTY_COLLECTION_INDEX = "sequential_source_collection_empty_v1"


class HistoryVectorError(RuntimeError):
    """A vector-index failure distinct from an ordinary retrieval miss."""


def vector_database_path() -> Path:
    return Path(
        os.environ.get(
            "M4_HISTORY_VECTOR_DB",
            str(DEFAULT_VECTOR_DATABASE_PATH),
        )
    ).expanduser().absolute()


def _json(value: Any) -> str:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    )


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _read_json(path: Path, label: str) -> dict[str, Any]:
    if path.is_symlink() or not path.is_file():
        raise HistoryVectorError(f"{label}_missing_or_unsafe")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise HistoryVectorError(f"invalid_{label}: {type(exc).__name__}") from exc
    if not isinstance(value, dict):
        raise HistoryVectorError(f"invalid_{label}: expected object")
    return value


def _tree_manifest(root: Path) -> list[dict[str, Any]]:
    records = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise HistoryVectorError("unsafe_vector_database_symlink")
        if not path.is_file() or path.name == MANIFEST_NAME:
            continue
        records.append(
            {
                "path": path.relative_to(root).as_posix(),
                "bytes": path.stat().st_size,
                "sha256": _sha256_file(path),
            }
        )
    return records


def embedding_text(record: dict[str, Any]) -> str:
    """Embed the fields that describe when one retrieval route is relevant."""
    apis = record.get("apis")
    question = record.get("question")
    summary = record.get("summary")
    if (
        not isinstance(apis, list)
        or not apis
        or any(not isinstance(item, str) or not item.strip() for item in apis)
        or not isinstance(question, str)
        or not question.strip()
        or not isinstance(summary, str)
        or not summary.strip()
    ):
        raise HistoryVectorError("invalid_history_embedding_fields")
    return (
        "WMX3 APIs: " + ", ".join(apis)
        + "\nRetrieval question: " + question.strip()
        + "\nRoute summary: " + summary.strip()
    )


def _vectors(value: Any, count: int) -> np.ndarray:
    matrix = np.asarray(value, dtype=np.float32)
    if (
        matrix.ndim != 2
        or matrix.shape[0] != count
        or matrix.shape[1] < 1
        or not np.isfinite(matrix).all()
        or any(not np.any(row) for row in matrix)
    ):
        raise HistoryVectorError(f"invalid_embedding_matrix: {matrix.shape}")
    return matrix


def _embedding_config(client: Any) -> dict[str, Any]:
    provider = getattr(client, "provider", OpenAICompatibleEmbeddingClient.provider)
    if provider != OpenAICompatibleEmbeddingClient.provider:
        raise HistoryVectorError("incompatible_embedding_client")
    model = str(getattr(client, "model", "")).strip()
    endpoint = str(getattr(client, "endpoint", "")).strip()
    if model != DEFAULT_REMOTE_MODEL or not endpoint:
        raise HistoryVectorError("incompatible_embedding_client")
    return {
        "provider": provider,
        "model": model,
        "endpoint": endpoint,
        "api_key_env": OPENAI_COMPATIBLE_API_KEY_ENV,
    }


def build_empty_collection_index(source: Path, target: Path) -> dict[str, Any]:
    """Publish an explicitly empty cold-start index, without an embedding call."""
    source, target = Path(source).absolute(), Path(target).absolute()
    if source.is_symlink() or target.is_symlink() or load_history_paths(source):
        raise HistoryVectorError("cold_start_requires_empty_history")
    config = {"schema_version": SCHEMA_VERSION, "collection": COLLECTION_NAME,
              "index_state": EMPTY_COLLECTION_INDEX, "embedding": None, "dimension": 0,
              "source_database_sha256": _sha256_file(source), "record_count": 0,
              "records_sha256": _sha256_bytes(_json([]).encode())}
    manifest = {**config, "source_database": str(source), "records": [], "build_files": [],
                "database_content_sha256": _sha256_bytes(_json(config).encode()),
                "embedding_usage": {"total_tokens": 0}, "embedding_new_record_count": 0,
                "embedding_reused_record_count": 0}
    target.mkdir(parents=True, exist_ok=False)
    (target / MANIFEST_NAME).write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def build_history_vector_database(
    source: Path,
    target: Path,
    *,
    embedding_backend: Any,
    replace: bool = False,
    reuse_from: Path | None = None,
) -> dict[str, Any]:
    """Build a complete Chroma index in a sibling directory and publish it."""
    source = Path(source).absolute()
    target = Path(target).absolute()
    if target.is_symlink() or source.is_symlink():
        raise HistoryVectorError("unsafe_database_symlink")
    records = load_history_paths(source)
    if not records:
        raise HistoryVectorError("source_database_empty")
    source_sha256 = _sha256_file(source)
    texts = [embedding_text(record) for record in records]
    started = perf_counter()
    embedding = _embedding_config(embedding_backend)
    reused = {}
    if reuse_from is not None:
        previous, metadata = _validate_manifest(Path(reuse_from))
        if previous["record_count"] and previous["embedding"] != embedding:
            raise HistoryVectorError("reuse_embedding_configuration_mismatch")
        reader = ChromaHistoryReader(Path(reuse_from), metadata) if previous["record_count"] else None
        try:
            stored = (reader.collection.get(include=["embeddings", "documents"]) if reader else
                      {"ids": [], "embeddings": [], "documents": []})
            expected = {r["path_id"]: r for r in previous["records"]}
            for identity, vector, document in zip(stored["ids"], stored["embeddings"], stored["documents"], strict=True):
                if identity not in expected or _sha256_bytes(document.encode()) != expected[identity]["document_sha256"]:
                    raise HistoryVectorError("reuse_document_provenance_mismatch")
                reused[identity] = (expected[identity], vector)
            if len(reused) != previous["record_count"]:
                raise HistoryVectorError("reuse_vector_count_mismatch")
        finally:
            if reader is not None:
                reader.close()
    missing = [i for i, (record, text) in enumerate(zip(records, texts, strict=True))
               if record["path_id"] not in reused
               or reused[record["path_id"]][0]["document_sha256"] != _sha256_bytes(_json(record).encode())
               or reused[record["path_id"]][0]["embedding_text_sha256"] != _sha256_bytes(text.encode())]
    encoded = embedding_backend.encode_with_usage([texts[i] for i in missing]) if missing else None
    fresh = dict(zip(missing, _vectors(encoded.vectors, len(missing)), strict=True)) if missing else {}
    matrix = _vectors([fresh[i] if i in fresh else reused[record["path_id"]][1]
                       for i, record in enumerate(records)], len(records))
    dimension = int(matrix.shape[1])
    record_manifest = [
        {
            "path_id": record["path_id"],
            "embedding_text_sha256": _sha256_bytes(text.encode("utf-8")),
            "document_sha256": _sha256_bytes(_json(record).encode("utf-8")),
        }
        for record, text in zip(records, texts, strict=True)
    ]
    config = {
        "schema_version": SCHEMA_VERSION,
        "collection": COLLECTION_NAME,
        "embedding": embedding,
        "dimension": dimension,
        "source_database_sha256": source_sha256,
        "record_count": len(records),
        "records_sha256": _sha256_bytes(_json(record_manifest).encode("utf-8")),
    }
    logical_database_sha256 = _sha256_bytes(_json(config).encode("utf-8"))
    collection_metadata = {
        "hnsw:space": "cosine",
        "schema_version": SCHEMA_VERSION,
        "config_sha256": _sha256_bytes(_json(config).encode("utf-8")),
        "embedding_dimension": dimension,
        "source_database_sha256": source_sha256,
        "record_count": len(records),
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_name(f".{target.name}.staging-{uuid.uuid4().hex}")
    backup = target.with_name(f".{target.name}.backup-{uuid.uuid4().hex}")
    client = None
    try:
        staging.mkdir(mode=0o700)
        import chromadb
        from chromadb.config import Settings

        client = chromadb.PersistentClient(
            path=str(staging),
            settings=Settings(anonymized_telemetry=False),
        )
        collection = client.create_collection(
            name=COLLECTION_NAME,
            metadata=collection_metadata,
            embedding_function=None,
        )
        collection.add(
            ids=[record["path_id"] for record in records],
            embeddings=matrix.tolist(),
            documents=[_json(record) for record in records],
            metadatas=[
                {
                    **item,
                    "position": index,
                }
                for index, item in enumerate(record_manifest)
            ],
        )
        if collection.count() != len(records):
            raise HistoryVectorError("vector_database_count_mismatch")
        client.close()
        client = None
        files = _tree_manifest(staging)
        manifest = {
            **config,
            "built_at": datetime.now(timezone.utc).isoformat(),
            "source_database": str(source),
            "records": record_manifest,
            "build_files": files,
            "database_content_sha256": logical_database_sha256,
            "embedding_usage": encoded.usage if encoded else {"total_tokens": 0},
            "embedding_response_model": encoded.response_model if encoded else embedding["model"],
            "embedding_new_record_count": len(missing),
            "embedding_reused_record_count": len(records) - len(missing),
            "build_elapsed_seconds": perf_counter() - started,
        }
        (staging / MANIFEST_NAME).write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        if target.exists():
            if not replace:
                raise FileExistsError(f"Vector database already exists: {target}")
            target.rename(backup)
        staging.rename(target)
        if backup.exists():
            shutil.rmtree(backup)
        return manifest
    except Exception:
        if backup.exists() and not target.exists():
            backup.rename(target)
        raise
    finally:
        if client is not None:
            with suppress(Exception):
                client.close()
        if staging.exists():
            shutil.rmtree(staging)


class ChromaHistoryReader:
    def __init__(self, root: Path, metadata: dict[str, Any]) -> None:
        import chromadb
        from chromadb.config import Settings

        self.client = chromadb.PersistentClient(
            path=str(root),
            settings=Settings(anonymized_telemetry=False),
        )
        try:
            self.collection = self.client.get_collection(
                COLLECTION_NAME,
                embedding_function=None,
            )
            if self.collection.metadata != metadata:
                raise HistoryVectorError("collection_metadata_mismatch")
            configuration = self.collection.configuration
            index = configuration.get("hnsw") or configuration.get("spann") or {}
            if index.get("space") != "cosine":
                raise HistoryVectorError("collection_distance_is_not_cosine")
        except Exception:
            self.close()
            raise

    def query(self, vector: list[float], count: int) -> dict[str, Any]:
        return self.collection.query(
            query_embeddings=[vector],
            n_results=count,
            include=["distances", "documents", "metadatas"],
        )

    def close(self) -> None:
        self.client.close()


def _validate_manifest(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    manifest = _read_json(root / MANIFEST_NAME, "vector_manifest")
    if manifest.get("index_state") == EMPTY_COLLECTION_INDEX:
        expected = {"schema_version": SCHEMA_VERSION, "collection": COLLECTION_NAME,
                    "index_state": EMPTY_COLLECTION_INDEX, "embedding": None, "dimension": 0,
                    "source_database_sha256": manifest.get("source_database_sha256"),
                    "record_count": 0, "records_sha256": _sha256_bytes(_json([]).encode())}
        if (any(type(manifest.get(k)) is not type(v) or manifest.get(k) != v for k, v in expected.items())
                or not isinstance(expected["source_database_sha256"], str)
                or len(expected["source_database_sha256"]) != 64
                or manifest.get("records") != [] or manifest.get("build_files") != []
                or manifest.get("database_content_sha256") != _sha256_bytes(_json(expected).encode())
                or set(p.name for p in root.iterdir()) != {MANIFEST_NAME}):
            raise HistoryVectorError("invalid_empty_collection_index")
        return manifest, {}
    embedding = manifest.get("embedding")
    if (
        manifest.get("schema_version") != SCHEMA_VERSION
        or manifest.get("collection") != COLLECTION_NAME
        or not isinstance(embedding, dict)
        or embedding.get("model") != DEFAULT_REMOTE_MODEL
        or not isinstance(embedding.get("endpoint"), str)
        or not embedding["endpoint"].strip()
        or type(manifest.get("dimension")) is not int
        or manifest["dimension"] < 1
        or type(manifest.get("record_count")) is not int
        or manifest["record_count"] < 1
        or not isinstance(manifest.get("records"), list)
        or len(manifest["records"]) != manifest["record_count"]
    ):
        raise HistoryVectorError("incompatible_vector_manifest")
    if embedding.get("provider") != OpenAICompatibleEmbeddingClient.provider:
        raise HistoryVectorError("incompatible_vector_manifest_provider")
    if embedding.get("api_key_env") != OPENAI_COMPATIBLE_API_KEY_ENV:
        raise HistoryVectorError("incompatible_vector_manifest_api_key")
    config = {
        key: manifest[key]
        for key in (
            "schema_version",
            "collection",
            "embedding",
            "dimension",
            "source_database_sha256",
            "record_count",
            "records_sha256",
        )
    }
    if (
        manifest.get("records_sha256")
        != _sha256_bytes(_json(manifest["records"]).encode("utf-8"))
        or manifest.get("database_content_sha256")
        != _sha256_bytes(_json(config).encode("utf-8"))
    ):
        raise HistoryVectorError("vector_database_content_mismatch")
    metadata = {
        "hnsw:space": "cosine",
        "schema_version": SCHEMA_VERSION,
        "config_sha256": _sha256_bytes(_json(config).encode("utf-8")),
        "embedding_dimension": manifest["dimension"],
        "source_database_sha256": manifest["source_database_sha256"],
        "record_count": manifest["record_count"],
    }
    return manifest, metadata


def query_prompt_history(
    root: Path,
    instruction: str,
    *,
    top_k: int = 2,
    embedding_factory: Callable[..., Any] = build_embedding_client,
    reader_factory: Callable[..., Any] = ChromaHistoryReader,
    include_ranked_candidates: bool = False,
) -> dict[str, Any]:
    """Perform one query embedding and one Chroma query for a fresh task."""
    query = str(instruction).strip()
    if not query or len(query.encode("utf-8")) > MAX_QUERY_UTF8_BYTES:
        raise ValueError("instruction must be non-empty and at most 20000 UTF-8 bytes")
    if type(top_k) is not int or not 1 <= top_k <= 5:
        raise ValueError("top_k must be an integer in 1..5")
    root = Path(root).absolute()
    started = perf_counter()
    result = {
        "schema_version": SCHEMA_VERSION,
        "status": "missing",
        "top_k": top_k,
        "candidate_count": 0,
        "matched_count": 0,
        "hit_count": 0,
        "hits": [],
        "truncated": False,
        "embedding_api_calls": 0,
        "vector_query_count": 0,
        "embedding_elapsed_ms": 0.0,
        "usage": None,
        "usage_status": "not_called",
    }
    client = reader = None
    try:
        if root.is_symlink():
            raise HistoryVectorError("unsafe_vector_database_symlink")
        if not root.exists():
            return result
        if not root.is_dir():
            raise HistoryVectorError("vector_database_not_directory")
        if not any(root.iterdir()):
            result["status"] = "empty"
            return result
        manifest, metadata = _validate_manifest(root)
        result.update(
            status="no_match",
            candidate_count=manifest["record_count"],
            database_content_sha256=manifest["database_content_sha256"],
            manifest_sha256=_sha256_file(root / MANIFEST_NAME),
            source_database_sha256=manifest["source_database_sha256"],
            embedding=manifest["embedding"],
            dimension=manifest["dimension"],
        )
        if manifest["record_count"] == 0:
            result["status"] = "empty"
            return result
        client = embedding_factory()
        actual_config = _embedding_config(client)
        if actual_config != manifest["embedding"]:
            raise HistoryVectorError("query_embedding_configuration_mismatch")
        result.update(embedding_api_calls=1, usage_status="unavailable")
        embedding_started = perf_counter()
        try:
            encoded = client.encode_with_usage(query)
        finally:
            result["embedding_elapsed_ms"] = round(
                (perf_counter() - embedding_started) * 1000,
                3,
            )
        vector = _vectors(encoded.vectors, 1)[0].tolist()
        if len(vector) != manifest["dimension"]:
            raise HistoryVectorError("query_embedding_dimension_mismatch")
        result.update(
            usage=encoded.usage,
            usage_status="reported" if encoded.usage is not None else "unavailable",
            response_model=encoded.response_model,
            query_vector_sha256=_sha256_bytes(_json(vector).encode("utf-8")),
        )
        reader = reader_factory(root, metadata)
        result["vector_query_count"] = 1
        response = reader.query(vector, manifest["record_count"])
        rows = list(
            zip(
                response["ids"][0],
                response["distances"][0],
                response["documents"][0],
                response["metadatas"][0],
                strict=True,
            )
        )
        if len(rows) != manifest["record_count"]:
            raise HistoryVectorError("incomplete_vector_query_result")
        expected = {item["path_id"]: item for item in manifest["records"]}
        candidates = []
        for path_id, distance, document, item_metadata in rows:
            if (
                path_id not in expected
                or not isinstance(distance, (int, float))
                or not math.isfinite(float(distance))
                or not isinstance(document, str)
                or not isinstance(item_metadata, dict)
            ):
                raise HistoryVectorError("malformed_vector_query_result")
            record = json.loads(document)
            reference = expected[path_id]
            if (
                record.get("path_id") != path_id
                or item_metadata.get("path_id") != path_id
                or _sha256_bytes(document.encode("utf-8"))
                != reference["document_sha256"]
                or item_metadata.get("document_sha256")
                != reference["document_sha256"]
            ):
                raise HistoryVectorError("vector_query_provenance_mismatch")
            candidates.append((float(distance), path_id, record))
        candidates.sort(key=lambda item: (item[0], item[1]))
        result["matched_count"] = len(candidates)
        for distance, path_id, record in candidates[:top_k]:
            hit = _bounded_hit(path_id, record, score=1.0 - distance)
            hit["distance"] = round(distance, 6)
            if len(_json(hit).encode("utf-8")) > MAX_PROMPT_HISTORY_HIT_BYTES:
                result["truncated"] = True
                continue
            result["hits"].append(hit)
            result["truncated"] |= bool(hit["truncated"])
        while (
            len(_json(result).encode("utf-8")) > MAX_PROMPT_HISTORY_BYTES
            and result["hits"]
        ):
            result["hits"].pop()
            result["truncated"] = True
        result["hit_count"] = len(result["hits"])
        if result["hits"]:
            result["status"] = "ok"
        if include_ranked_candidates:
            # Host-only graph reranking can reuse this same embedding and query.
            # Append AFTER the ordinary prompt budget check; M4's default return
            # shape and Top-K selection remain unchanged.
            result["ranked_candidates"] = [
                {"distance": distance, "path_id": path_id, "record": record}
                for distance, path_id, record in candidates
            ]
        return result
    except HistoryVectorError:
        raise
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        raise HistoryVectorError(f"invalid_vector_database: {type(exc).__name__}") from exc
    finally:
        for resource in (reader, client):
            if resource is not None:
                with suppress(Exception):
                    resource.close()
        result["elapsed_ms"] = round((perf_counter() - started) * 1000, 3)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build M4 retrieval-history Chroma from its SQLite source."
    )
    parser.add_argument("--source", type=Path, default=source_database_path())
    parser.add_argument("--output", type=Path, default=vector_database_path())
    parser.add_argument("--replace", action="store_true")
    args = parser.parse_args()
    client = build_embedding_client()
    try:
        manifest = build_history_vector_database(
            args.source,
            args.output,
            embedding_backend=client,
            replace=args.replace,
        )
    finally:
        client.close()
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
