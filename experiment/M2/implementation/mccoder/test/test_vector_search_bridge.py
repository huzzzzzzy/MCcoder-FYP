from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import chromadb
import pytest

from experiment.M2.implementation.mccoder.src import build_vector_database as builder
from experiment.shared.userlib.vector_search_bridge import (
    VectorDatabaseSearcher,
    VectorSearchBridge,
)
from experiment.shared.userlib.wmx3_vector_sources import (
    COLLECTION_API_SYMBOLS,
    COLLECTION_GUIDES,
    COLLECTION_KEYS,
    COLLECTION_SAMPLE,
)


class _FakeEmbeddingBackend:
    endpoint = "https://aigc-api.example/v1/embeddings"

    def embed_query(self, _query: str) -> list[float]:
        return [1.0, 0.0]


class _FakeOpenAICompatibleEmbeddingBackend(_FakeEmbeddingBackend):
    provider = "openai-compatible"
    model = "text-embedding-3-large"
    endpoint = "https://compatible.example/v1/embeddings"
    api_key_env = "COMPAT_API_KEY"


class _FakeSearcher:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str, int]] = []
        self.closed = False

    def search(
        self,
        query: str,
        *,
        collection: str,
        top_k: int,
    ) -> dict[str, Any]:
        self.calls.append((query, collection, top_k))
        return {
            "schema_version": 1,
            "query": query,
            "collection": collection,
            "top_k": top_k,
            "searched_collections": [COLLECTION_API_SYMBOLS],
            "hits": [],
        }

    def close(self) -> None:
        self.closed = True


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_test_database(
    tmp_path: Path,
    *,
    embedding_provider: str = builder.EMBEDDING_PROVIDER,
    embedding_endpoint: str = _FakeEmbeddingBackend.endpoint,
    embedding_api_key_env: str = builder.OPENAI_COMPATIBLE_API_KEY_ENV,
) -> tuple[Path, Path]:
    doc_root = tmp_path / "doc"
    api_path = doc_root / "wmx3_kb" / "grep_docs" / "api" / "Api.md"
    guide_path = doc_root / "wmx3_kb" / "grep_docs" / "guide" / "Guide.md"
    sample_path = doc_root / "SampleCode" / "WMX3API_MCEval_Samplecodes_cpp.txt"
    api_path.parent.mkdir(parents=True)
    guide_path.parent.mkdir(parents=True)
    sample_path.parent.mkdir(parents=True)
    api_path.write_text("alpha\nStartPos API\nomega\n", encoding="utf-8")
    guide_path.write_text("guide motion configuration\n", encoding="utf-8")
    sample_path.write_text("line one\nStartPos sample\nline three\n", encoding="utf-8")

    database_path = tmp_path / "vector_database"
    client = chromadb.PersistentClient(path=str(database_path))
    names = builder._collection_names(builder.COLLECTION_PREFIX)
    records = {
        COLLECTION_SAMPLE: {
            "id": "sample-1",
            "embedding": [1.0, 0.0],
            "document": "StartPos sample",
            "metadata": {
                "collection_key": COLLECTION_SAMPLE,
                "source": "doc/SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt",
                "source_sha256": _sha256(sample_path),
                "start_line": 2,
                "end_line": 2,
            },
        },
        COLLECTION_API_SYMBOLS: {
            "id": "api-1",
            "embedding": [0.9, 0.1],
            "document": api_path.read_text(encoding="utf-8"),
            "metadata": {
                "collection_key": COLLECTION_API_SYMBOLS,
                "relative_path": "Api.md",
                "source_sha256": _sha256(api_path),
                "char_start": 0,
                "char_end": len(api_path.read_text(encoding="utf-8")),
            },
        },
        COLLECTION_GUIDES: {
            "id": "guide-1",
            "embedding": [0.0, 1.0],
            "document": guide_path.read_text(encoding="utf-8"),
            "metadata": {
                "collection_key": COLLECTION_GUIDES,
                "relative_path": "Guide.md",
                "source_sha256": _sha256(guide_path),
                "char_start": 0,
                "char_end": len(guide_path.read_text(encoding="utf-8")),
            },
        },
    }
    stats: dict[str, dict[str, Any]] = {}
    for collection_key in COLLECTION_KEYS:
        collection = client.create_collection(
            name=names[collection_key],
            metadata={
                "hnsw:space": "cosine",
                "schema_version": builder.SOURCE_SCHEMA_VERSION,
                "manual_version": builder.MANUAL_VERSION,
                "collection_key": collection_key,
                "embedding_provider": embedding_provider,
                "embedding_model": builder.EMBEDDING_MODEL,
                "embedding_dimension": 2,
            },
        )
        record = records[collection_key]
        collection.add(
            ids=[record["id"]],
            embeddings=[record["embedding"]],
            documents=[record["document"]],
            metadatas=[record["metadata"]],
        )
        stats[collection_key] = {
            "name": names[collection_key],
            "record_count": 1,
            "embedding_dimension": 2,
            "chunk_id_sha256": "test",
        }
    manifest = {
        "manifest_version": builder.MANIFEST_VERSION,
        "schema_version": builder.SOURCE_SCHEMA_VERSION,
        "embedding": {
            "provider": embedding_provider,
            "model": builder.EMBEDDING_MODEL,
            "endpoint": embedding_endpoint,
            "api_key_env": embedding_api_key_env,
            "dimension": 2,
        },
        "target": {"collections": names},
        "collections": stats,
    }
    (database_path / builder.MANIFEST_FILE_NAME).write_text(
        json.dumps(manifest),
        encoding="utf-8",
    )
    builder._close_chroma_client(client)
    return database_path, doc_root


def test_vector_database_search_merges_collections_and_projects_read_locations(
    tmp_path: Path,
):
    database_path, doc_root = _write_test_database(tmp_path)
    searcher = VectorDatabaseSearcher(
        database_path=database_path,
        doc_root=doc_root,
        embedding_backend=_FakeEmbeddingBackend(),
    )
    try:
        result = searcher.search("StartPos", collection="all", top_k=2)
    finally:
        searcher.close()

    assert result["searched_collections"] == list(COLLECTION_KEYS)
    assert [hit["collection_key"] for hit in result["hits"]] == [
        COLLECTION_SAMPLE,
        COLLECTION_API_SYMBOLS,
    ]
    assert result["hits"][0]["read_path"] == (
        "SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt"
    )
    assert result["hits"][0]["start_line"] == 2
    assert result["hits"][1]["read_path"] == "wmx3_kb/grep_docs/api/Api.md"
    assert result["hits"][1]["start_line"] == 1
    assert result["hits"][1]["end_line"] == 3


def test_documentation_edition_is_validated_before_querying(tmp_path: Path):
    database_path, doc_root = _write_test_database(tmp_path)
    path = database_path / "build_manifest.json"
    manifest = json.loads(path.read_text())
    identity = {"edition": "sdk37-compat-r2", "corpus_sha256": "a" * 64}
    manifest["documentation"] = identity
    path.write_text(json.dumps(manifest))
    document_manifest = doc_root / "wmx3_kb/grep_docs/_meta/manifest.json"
    document_manifest.parent.mkdir(parents=True, exist_ok=True)
    document_manifest.write_text(json.dumps(identity))
    searcher = VectorDatabaseSearcher(database_path=database_path, doc_root=doc_root,
                                      embedding_backend=_FakeEmbeddingBackend())
    searcher.close()
    document_manifest.write_text(json.dumps({**identity, "corpus_sha256": "b" * 64}))
    with pytest.raises(ValueError, match="different editions"):
        VectorDatabaseSearcher(database_path=database_path, doc_root=doc_root,
                               embedding_backend=_FakeEmbeddingBackend())


def test_vector_database_search_accepts_openai_compatible_manifest(tmp_path: Path):
    backend = _FakeOpenAICompatibleEmbeddingBackend()
    database_path, doc_root = _write_test_database(
        tmp_path,
        embedding_provider=backend.provider,
        embedding_endpoint=backend.endpoint,
        embedding_api_key_env=backend.api_key_env,
    )

    searcher = VectorDatabaseSearcher(
        database_path=database_path,
        doc_root=doc_root,
        embedding_backend=backend,
    )
    try:
        result = searcher.search("StartPos", collection="all", top_k=1)
    finally:
        searcher.close()

    assert len(result["hits"]) == 1


def test_vector_bridge_is_idempotent_and_rejects_reused_request_ids():
    searcher = _FakeSearcher()
    bridge = VectorSearchBridge(searcher_factory=lambda: searcher)

    first = bridge.search(
        request_id="call-vector",
        query="StartPos",
        collection="api_symbols",
        top_k=3,
    )
    second = bridge.search(
        request_id="call-vector",
        query="StartPos",
        collection="api_symbols",
        top_k=3,
    )

    assert first == second
    assert first["request_id"] == "call-vector"
    assert searcher.calls == [("StartPos", "api_symbols", 3)]
    with pytest.raises(ValueError, match="different vector-search arguments"):
        bridge.search(
            request_id="call-vector",
            query="different",
            collection="api_symbols",
            top_k=3,
        )
    bridge.close()
    assert searcher.closed is True


def test_vector_database_rejects_an_incompatible_manifest(tmp_path: Path):
    database_path, doc_root = _write_test_database(tmp_path)
    manifest_path = database_path / builder.MANIFEST_FILE_NAME
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["manifest_version"] = "unsupported"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    with pytest.raises(ValueError, match="manifest version"):
        VectorDatabaseSearcher(
            database_path=database_path,
            doc_root=doc_root,
            embedding_backend=_FakeEmbeddingBackend(),
        )


def test_vector_database_rejects_an_empty_embedding_endpoint(tmp_path: Path):
    database_path, doc_root = _write_test_database(tmp_path)
    manifest_path = database_path / builder.MANIFEST_FILE_NAME
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["embedding"]["endpoint"] = ""
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    with pytest.raises(ValueError, match="embedding endpoint"):
        VectorDatabaseSearcher(
            database_path=database_path,
            doc_root=doc_root,
            embedding_backend=_FakeEmbeddingBackend(),
        )
