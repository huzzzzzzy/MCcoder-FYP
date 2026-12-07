"""Shared authenticated bridge for the published WMX3 knowledge database."""

from __future__ import annotations

from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import secrets
from threading import Condition, Lock, Thread
from typing import Any, Callable, Mapping, Protocol

from experiment.shared.userlib.embedding_api import (
    DEFAULT_ENV_PATH,
    DEFAULT_REMOTE_MODEL,
    OpenAICompatibleEmbeddingClient,
    OPENAI_COMPATIBLE_API_KEY_ENV,
    build_embedding_client,
)
from experiment.shared.userlib.wmx3_vector_sources import (
    COLLECTION_API_SYMBOLS,
    COLLECTION_GUIDES,
    COLLECTION_KEYS,
    COLLECTION_SAMPLE,
    DEFAULT_VECTOR_DATABASE_PATH,
    VECTOR_MANIFEST_VERSION,
    VECTOR_SOURCE_SCHEMA_VERSION,
)

DEFAULT_DATABASE_PATH = DEFAULT_VECTOR_DATABASE_PATH
MANIFEST_FILE_NAME = "build_manifest.json"
MANIFEST_VERSION = VECTOR_MANIFEST_VERSION
SOURCE_SCHEMA_VERSION = VECTOR_SOURCE_SCHEMA_VERSION


VECTOR_SEARCH_PATH = "/v1/vector/search"
VECTOR_SEARCH_SCHEMA_VERSION = 1
DEFAULT_VECTOR_TOP_K = 5
MAX_VECTOR_TOP_K = 8
MAX_VECTOR_QUERY_CHARS = 2_000
MAX_VECTOR_REQUEST_BYTES = 16 * 1024
MAX_VECTOR_EXCERPT_CHARS = 8_000
VECTOR_COLLECTION_ALL = "all"
VECTOR_COLLECTIONS = (VECTOR_COLLECTION_ALL, *COLLECTION_KEYS)


class VectorSearcher(Protocol):
    """Search one validated vector database and release its local client."""

    def search(
        self,
        query: str,
        *,
        collection: str,
        top_k: int,
    ) -> dict[str, Any]:
        """Return ranked, bounded retrieval records for one query."""

    def close(self) -> None:
        """Release local database resources."""


VectorSearcherFactory = Callable[[], VectorSearcher]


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


def _load_json_object(path: Path, label: str) -> dict[str, Any]:
    if path.is_symlink() or not path.is_file():
        raise FileNotFoundError(f"{label} not found as a regular file: {path}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid {label}: {path}") from exc
    if not isinstance(value, dict):
        raise TypeError(f"{label} must be a JSON object: {path}")
    return value


def _normalized_query(value: Any) -> str:
    if not isinstance(value, str):
        raise ValueError("query must be a string")
    query = value.strip()
    if not query:
        raise ValueError("query must be non-empty")
    if len(query) > MAX_VECTOR_QUERY_CHARS:
        raise ValueError(
            f"query exceeds {MAX_VECTOR_QUERY_CHARS} characters"
        )
    return query


def _normalized_collection(value: Any) -> str:
    if not isinstance(value, str) or value not in VECTOR_COLLECTIONS:
        raise ValueError(
            "collection must be one of " + ", ".join(VECTOR_COLLECTIONS)
        )
    return value


def _normalized_top_k(value: Any) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError("top_k must be an integer")
    if value < 1 or value > MAX_VECTOR_TOP_K:
        raise ValueError(f"top_k must be in 1..{MAX_VECTOR_TOP_K}")
    return value


def _safe_relative_path(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{label} must be a non-empty relative path")
    path = PurePosixPath(value.replace("\\", "/"))
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError(f"{label} must be a confined relative path")
    return path.as_posix()


def _bounded_excerpt(document: str) -> tuple[str, bool]:
    if len(document) <= MAX_VECTOR_EXCERPT_CHARS:
        return document, False
    marker = "\n... vector result excerpt truncated; use read for the source ...\n"
    head_chars = 6_000
    tail_chars = MAX_VECTOR_EXCERPT_CHARS - head_chars - len(marker)
    return f"{document[:head_chars]}{marker}{document[-tail_chars:]}", True


class VectorDatabaseSearcher:
    """Validate and query the shared WMX3 vector database."""

    def __init__(
        self,
        *,
        database_path: Path = DEFAULT_DATABASE_PATH,
        doc_root: Path,
        embedding_backend: Any | None = None,
    ) -> None:
        self.database_path = Path(database_path).expanduser().resolve()
        self.doc_root = Path(doc_root).expanduser().resolve()
        self._source_cache: dict[str, tuple[str, str]] = {}
        self._client: Any | None = None
        self._collections: dict[str, Any] = {}
        self._collection_counts: dict[str, int] = {}
        self._embedding_dimension = 0
        self._embedding_backend = embedding_backend
        self._load_database()

    def _load_database(self) -> None:
        if self.database_path.is_symlink() or not self.database_path.is_dir():
            raise FileNotFoundError(
                f"Published vector database not found: {self.database_path}"
            )
        if not (self.database_path / "chroma.sqlite3").is_file():
            raise FileNotFoundError(
                f"Chroma marker not found: {self.database_path / 'chroma.sqlite3'}"
            )
        manifest_path = self.database_path / MANIFEST_FILE_NAME
        manifest = _load_json_object(manifest_path, "vector database manifest")
        if manifest.get("manifest_version") != MANIFEST_VERSION:
            raise ValueError("Vector database manifest version is unsupported")
        if manifest.get("schema_version") != SOURCE_SCHEMA_VERSION:
            raise ValueError("Vector database source schema is incompatible")
        documentation = manifest.get("documentation")
        if documentation is not None:
            current = _load_json_object(
                self.doc_root / "wmx3_kb/grep_docs/_meta/manifest.json", "documentation manifest")
            if not isinstance(documentation, dict) or any(current.get(key) != value for key, value in documentation.items()):
                raise ValueError("Vector index and documentation belong to different editions")
        embedding = manifest.get("embedding")
        if not isinstance(embedding, dict):
            raise TypeError("Vector database manifest embedding must be an object")
        raw_embedding_provider = embedding.get("provider")
        if raw_embedding_provider != OpenAICompatibleEmbeddingClient.provider:
            raise ValueError("Vector database embedding provider is incompatible")
        if embedding.get("model") != DEFAULT_REMOTE_MODEL:
            raise ValueError("Vector database embedding model is incompatible")
        if embedding.get("api_key_env") != OPENAI_COMPATIBLE_API_KEY_ENV:
            raise ValueError("Vector database embedding API key is incompatible")
        dimension = embedding.get("dimension")
        if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
            raise ValueError("Vector database embedding dimension is invalid")
        if not isinstance(embedding.get("endpoint"), str) or not embedding["endpoint"].strip():
            raise ValueError("Vector database embedding endpoint is incompatible")

        if self._embedding_backend is None:
            self._embedding_backend = build_embedding_client(
                model=DEFAULT_REMOTE_MODEL,
                env_path=DEFAULT_ENV_PATH,
            )
            expected_endpoint = str(
                getattr(self._embedding_backend, "endpoint", "")
            ).strip()
            if not expected_endpoint:
                raise ValueError("Vector query embedding endpoint is unavailable")

        target = manifest.get("target")
        collection_names = target.get("collections") if isinstance(target, dict) else None
        if not isinstance(collection_names, dict) or set(collection_names) != set(COLLECTION_KEYS):
            raise ValueError("Vector database collection mapping is invalid")
        collection_stats = manifest.get("collections")
        if not isinstance(collection_stats, dict):
            raise TypeError("Vector database collection statistics must be an object")
        if set(collection_stats) != set(COLLECTION_KEYS):
            raise ValueError("Vector database collection statistics are incomplete")

        import chromadb

        client = chromadb.PersistentClient(path=str(self.database_path))
        try:
            for collection_key in COLLECTION_KEYS:
                collection_name = collection_names.get(collection_key)
                if not isinstance(collection_name, str) or not collection_name:
                    raise ValueError(
                        f"Vector collection name is invalid: {collection_key}"
                    )
                collection = client.get_collection(name=collection_name)
                metadata = collection.metadata or {}
                expected_metadata = {
                    "hnsw:space": "cosine",
                    "collection_key": collection_key,
                    "embedding_provider": raw_embedding_provider,
                    "embedding_model": DEFAULT_REMOTE_MODEL,
                    "embedding_dimension": dimension,
                    "schema_version": SOURCE_SCHEMA_VERSION,
                }
                for key, expected in expected_metadata.items():
                    if metadata.get(key) != expected:
                        raise ValueError(
                            f"Vector collection {collection_name!r} has invalid {key}"
                        )
                count = collection.count()
                stats = collection_stats.get(collection_key)
                if (
                    not isinstance(stats, dict)
                    or stats.get("name") != collection_name
                    or stats.get("record_count") != count
                    or stats.get("embedding_dimension") != dimension
                    or count < 1
                ):
                    raise ValueError(
                        f"Vector collection count does not match manifest: {collection_name}"
                    )
                self._collections[collection_key] = collection
                self._collection_counts[collection_key] = count
        except Exception:
            self._collections.clear()
            _close_chroma_client(client)
            raise
        self._client = client
        self._embedding_dimension = dimension

    def close(self) -> None:
        self._collections.clear()
        client = self._client
        self._client = None
        _close_chroma_client(client)

    def _query_vector(self, query: str) -> list[float]:
        values = self._embedding_backend.embed_query(query)
        if not isinstance(values, list) or len(values) != self._embedding_dimension:
            raise ValueError(
                "Embedding query dimension does not match the vector database"
            )
        try:
            vector = [float(value) for value in values]
        except (TypeError, ValueError) as exc:
            raise ValueError("Embedding query returned malformed values") from exc
        if not all(math.isfinite(value) for value in vector):
            raise ValueError("Embedding query returned non-finite values")
        return vector

    def _read_path(self, collection_key: str, metadata: Mapping[str, Any]) -> str:
        if collection_key == COLLECTION_SAMPLE:
            source = _safe_relative_path(metadata.get("source"), "source")
            if not source.startswith("doc/"):
                raise ValueError("Sample source is outside the document root")
            return source.removeprefix("doc/")
        relative_path = _safe_relative_path(
            metadata.get("relative_path"),
            "relative_path",
        )
        prefix = (
            "wmx3_kb/grep_docs/api"
            if collection_key == COLLECTION_API_SYMBOLS
            else "wmx3_kb/grep_docs/guide"
        )
        return f"{prefix}/{relative_path}"

    def _source_text(
        self,
        read_path: str,
        expected_sha256: Any,
    ) -> str:
        if not isinstance(expected_sha256, str) or len(expected_sha256) != 64:
            raise ValueError("Vector result source_sha256 is invalid")
        cached = self._source_cache.get(read_path)
        if cached is not None:
            digest, text = cached
            if digest != expected_sha256:
                raise ValueError(f"Vector result source hash changed: {read_path}")
            return text
        target = self.doc_root.joinpath(*read_path.split("/"))
        if target.is_symlink() or not target.is_file():
            raise FileNotFoundError(f"Vector result source is unavailable: {target}")
        resolved = target.resolve()
        try:
            resolved.relative_to(self.doc_root)
        except ValueError as exc:
            raise ValueError("Vector result source escaped the document root") from exc
        raw = resolved.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if not secrets.compare_digest(digest, expected_sha256):
            raise ValueError(f"Vector result source hash changed: {read_path}")
        text = raw.decode("utf-8", errors="strict")
        self._source_cache[read_path] = (digest, text)
        return text

    def _line_range(
        self,
        collection_key: str,
        metadata: Mapping[str, Any],
        read_path: str,
    ) -> tuple[int | None, int | None]:
        if collection_key == COLLECTION_SAMPLE:
            start = metadata.get("start_line")
            end = metadata.get("end_line")
            if (
                isinstance(start, bool)
                or not isinstance(start, int)
                or isinstance(end, bool)
                or not isinstance(end, int)
                or start < 1
                or end < start
            ):
                raise ValueError("Sample vector result has an invalid line range")
            self._source_text(read_path, metadata.get("source_sha256"))
            return start, end
        start = metadata.get("char_start")
        end = metadata.get("char_end")
        if (
            isinstance(start, bool)
            or not isinstance(start, int)
            or isinstance(end, bool)
            or not isinstance(end, int)
            or start < 0
            or end <= start
        ):
            raise ValueError("Markdown vector result has an invalid character range")
        source = self._source_text(read_path, metadata.get("source_sha256"))
        if end > len(source):
            raise ValueError("Markdown vector result exceeds its source file")
        final_character = max(start, end - 1)
        return (
            source.count("\n", 0, start) + 1,
            source.count("\n", 0, final_character) + 1,
        )

    def _collection_candidates(
        self,
        collection_key: str,
        vector: list[float],
        top_k: int,
    ) -> list[tuple[float, str, str, str, Mapping[str, Any]]]:
        collection = self._collections[collection_key]
        response = collection.query(
            query_embeddings=[vector],
            n_results=min(top_k, self._collection_counts[collection_key]),
            include=["documents", "distances", "metadatas"],
        )
        ids = response.get("ids", [[]])[0]
        documents = response.get("documents", [[]])[0]
        distances = response.get("distances", [[]])[0]
        metadatas = response.get("metadatas", [[]])[0]
        if (
            not isinstance(ids, list)
            or not isinstance(documents, list)
            or not isinstance(distances, list)
            or not isinstance(metadatas, list)
            or not (len(ids) == len(documents) == len(distances) == len(metadatas))
        ):
            raise ValueError(f"Incomplete Chroma query result: {collection_key}")
        candidates: list[tuple[float, str, str, str, Mapping[str, Any]]] = []
        for document_id, document, distance, metadata in zip(
            ids,
            documents,
            distances,
            metadatas,
            strict=True,
        ):
            if (
                not isinstance(document_id, str)
                or not document_id
                or not isinstance(document, str)
                or not document.strip()
                or isinstance(distance, bool)
                or not isinstance(distance, (int, float))
                or not math.isfinite(float(distance))
                or not isinstance(metadata, Mapping)
                or metadata.get("collection_key") != collection_key
            ):
                raise ValueError(f"Malformed Chroma query record: {collection_key}")
            candidates.append(
                (
                    float(distance),
                    document_id,
                    collection_key,
                    document,
                    metadata,
                )
            )
        return candidates

    def search(
        self,
        query: str,
        *,
        collection: str = VECTOR_COLLECTION_ALL,
        top_k: int = DEFAULT_VECTOR_TOP_K,
    ) -> dict[str, Any]:
        resolved_query = _normalized_query(query)
        resolved_collection = _normalized_collection(collection)
        resolved_top_k = _normalized_top_k(top_k)
        selected = (
            COLLECTION_KEYS
            if resolved_collection == VECTOR_COLLECTION_ALL
            else (resolved_collection,)
        )
        vector = self._query_vector(resolved_query)
        candidates = [
            candidate
            for collection_key in selected
            for candidate in self._collection_candidates(
                collection_key,
                vector,
                resolved_top_k,
            )
        ]
        candidates.sort(key=lambda item: (item[0], item[1]))
        hits: list[dict[str, Any]] = []
        for rank, (distance, document_id, collection_key, document, metadata) in enumerate(
            candidates[:resolved_top_k],
            start=1,
        ):
            read_path = self._read_path(collection_key, metadata)
            start_line, end_line = self._line_range(
                collection_key,
                metadata,
                read_path,
            )
            excerpt, excerpt_truncated = _bounded_excerpt(document)
            hits.append(
                {
                    "rank": rank,
                    "id": document_id,
                    "collection_key": collection_key,
                    "distance": distance,
                    "read_path": read_path,
                    "start_line": start_line,
                    "end_line": end_line,
                    "excerpt": excerpt,
                    "excerpt_truncated": excerpt_truncated,
                    "metadata": dict(metadata),
                }
            )
        return {
            "schema_version": VECTOR_SEARCH_SCHEMA_VERSION,
            "query": resolved_query,
            "collection": resolved_collection,
            "top_k": resolved_top_k,
            "searched_collections": list(selected),
            "hits": hits,
        }


class _LoopbackServer(ThreadingHTTPServer):
    daemon_threads = False
    block_on_close = True


class VectorSearchBridge:
    """Own one task's authenticated and idempotent vector-search endpoint."""

    def __init__(
        self,
        *,
        database_path: Path = DEFAULT_DATABASE_PATH,
        doc_root: Path | None = None,
        searcher_factory: VectorSearcherFactory | None = None,
    ) -> None:
        if doc_root is None and searcher_factory is None:
            raise ValueError("doc_root is required for a real vector searcher")
        self.database_path = Path(database_path)
        self.doc_root = Path(doc_root) if doc_root is not None else None
        self.token = secrets.token_urlsafe(32)
        self.url: str | None = None
        self._searcher_factory = searcher_factory or (
            lambda: VectorDatabaseSearcher(
                database_path=self.database_path,
                doc_root=self.doc_root,
            )
        )
        self._searcher: VectorSearcher | None = None
        self._searcher_lock = Lock()
        self._condition = Condition()
        self._active_request_id: str | None = None
        self._requests: dict[str, tuple[str, str, int]] = {}
        self._responses: dict[str, dict[str, Any]] = {}
        self._server: _LoopbackServer | None = None
        self._thread: Thread | None = None

    def _get_searcher(self) -> VectorSearcher:
        with self._searcher_lock:
            if self._searcher is None:
                self._searcher = self._searcher_factory()
            return self._searcher

    def start(self) -> None:
        if self._server is not None:
            raise RuntimeError("Vector-search bridge is already running")
        bridge = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def do_POST(self) -> None:  # noqa: N802 - stdlib callback name
                bridge._handle_http(self)

            def log_message(self, _format: str, *_args: Any) -> None:
                return

        server = _LoopbackServer(("127.0.0.1", 0), Handler)
        thread = Thread(
            target=server.serve_forever,
            kwargs={"poll_interval": 0.05},
            name="wmx3-vector-search-bridge",
            daemon=False,
        )
        self._server = server
        self._thread = thread
        host, port = server.server_address
        self.url = f"http://{host}:{port}{VECTOR_SEARCH_PATH}"
        thread.start()

    def close(self) -> None:
        server = self._server
        thread = self._thread
        self._server = None
        self._thread = None
        if server is not None:
            server.shutdown()
            server.server_close()
            if thread is not None:
                thread.join(timeout=5)
                if thread.is_alive():
                    raise RuntimeError(
                        "Vector-search bridge listener did not reach quiescence"
                    )
        with self._searcher_lock:
            searcher = self._searcher
            self._searcher = None
        if searcher is not None:
            searcher.close()

    @staticmethod
    def _write_http(
        handler: BaseHTTPRequestHandler,
        status: int,
        payload: Mapping[str, Any],
    ) -> None:
        body = json.dumps(
            dict(payload),
            ensure_ascii=False,
            separators=(",", ":"),
            default=str,
        ).encode("utf-8")
        handler.send_response(status)
        handler.send_header("Content-Type", "application/json; charset=utf-8")
        handler.send_header("Content-Length", str(len(body)))
        handler.send_header("Connection", "close")
        handler.end_headers()
        handler.wfile.write(body)

    def _handle_http(self, handler: BaseHTTPRequestHandler) -> None:
        if handler.path != VECTOR_SEARCH_PATH:
            self._write_http(handler, 404, {"error": "unknown bridge path"})
            return
        authorization = handler.headers.get("Authorization", "")
        if not secrets.compare_digest(authorization, f"Bearer {self.token}"):
            self._write_http(handler, 401, {"error": "invalid bridge credential"})
            return
        raw_length = handler.headers.get("Content-Length", "")
        try:
            length = int(raw_length)
        except ValueError:
            self._write_http(handler, 400, {"error": "invalid Content-Length"})
            return
        if length < 1 or length > MAX_VECTOR_REQUEST_BYTES:
            self._write_http(
                handler,
                413,
                {"error": "bridge request body is out of bounds"},
            )
            return
        try:
            payload = json.loads(handler.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError("request must be a JSON object")
            if payload.get("schema_version") != VECTOR_SEARCH_SCHEMA_VERSION:
                raise ValueError("unsupported vector-search request schema")
            response = self.search(
                request_id=payload.get("request_id"),
                query=payload.get("query"),
                collection=payload.get("collection", VECTOR_COLLECTION_ALL),
                top_k=payload.get("top_k", DEFAULT_VECTOR_TOP_K),
            )
        except ValueError as exc:
            self._write_http(handler, 400, {"error": str(exc)})
            return
        except Exception as exc:
            self._write_http(
                handler,
                500,
                {
                    "error": (
                        "Vector-search bridge failed: "
                        f"{type(exc).__name__}: {exc}"
                    )
                },
            )
            return
        self._write_http(handler, 200, response)

    @staticmethod
    def _request_id(value: Any) -> str:
        if not isinstance(value, str) or not value or len(value) > 256:
            raise ValueError(
                "request_id must be a non-empty string of at most 256 characters"
            )
        if any(ord(character) < 32 or ord(character) == 127 for character in value):
            raise ValueError("request_id contains a control character")
        return value

    def search(
        self,
        *,
        request_id: Any,
        query: Any,
        collection: Any = VECTOR_COLLECTION_ALL,
        top_k: Any = DEFAULT_VECTOR_TOP_K,
    ) -> dict[str, Any]:
        resolved_request_id = self._request_id(request_id)
        resolved_query = _normalized_query(query)
        resolved_collection = _normalized_collection(collection)
        resolved_top_k = _normalized_top_k(top_k)
        request = (resolved_query, resolved_collection, resolved_top_k)
        with self._condition:
            while True:
                prior = self._requests.get(resolved_request_id)
                if prior is not None and prior != request:
                    raise ValueError(
                        "request_id was reused with different vector-search arguments"
                    )
                self._requests[resolved_request_id] = request
                cached = self._responses.get(resolved_request_id)
                if cached is not None:
                    return deepcopy(cached)
                if self._active_request_id is None:
                    self._active_request_id = resolved_request_id
                    break
                self._condition.wait()

        try:
            response = self._get_searcher().search(
                resolved_query,
                collection=resolved_collection,
                top_k=resolved_top_k,
            )
            result = dict(response)
            result["schema_version"] = VECTOR_SEARCH_SCHEMA_VERSION
            result["request_id"] = resolved_request_id
        except Exception:
            with self._condition:
                self._active_request_id = None
                self._condition.notify_all()
            raise
        with self._condition:
            self._responses[resolved_request_id] = deepcopy(result)
            self._active_request_id = None
            self._condition.notify_all()
        return result


def create_vector_search_bridge(
    *,
    doc_root: Path,
    database_path: Path = DEFAULT_DATABASE_PATH,
    searcher_factory: VectorSearcherFactory | None = None,
) -> VectorSearchBridge:
    """Create one experiment's endpoint backed by the shared knowledge store."""
    return VectorSearchBridge(
        database_path=database_path,
        doc_root=doc_root,
        searcher_factory=searcher_factory,
    )


__all__ = [
    "DEFAULT_DATABASE_PATH",
    "DEFAULT_VECTOR_TOP_K",
    "MAX_VECTOR_QUERY_CHARS",
    "MAX_VECTOR_TOP_K",
    "VECTOR_COLLECTIONS",
    "VECTOR_SEARCH_PATH",
    "VECTOR_SEARCH_SCHEMA_VERSION",
    "VectorDatabaseSearcher",
    "VectorSearchBridge",
    "VectorSearcher",
    "VectorSearcherFactory",
    "create_vector_search_bridge",
]
