"""Reusable embedding clients for MCCoder experiments.

The user-configured OpenAI-compatible route calls ``text-embedding-3-large``
through the standard ``/embeddings`` API.

Remote Python example:

    from experiment.shared.userlib.embedding_api import build_embedding_client

    client = build_embedding_client()
    document_vectors = client.encode(["first document", "second document"])
    query_vector = client.embed_query("my name is Eric")
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence
from urllib.parse import urlsplit

import numpy as np
import requests


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_ENV_PATH = PROJECT_ROOT / ".env"
DEFAULT_REMOTE_MODEL = "text-embedding-3-large"
DEFAULT_REQUEST_TIMEOUT = 60.0
OPENAI_COMPATIBLE_API_KEY_ENV = "COMPAT_API_KEY"
OPENAI_COMPATIBLE_BASE_URL_ENV = "COMPAT_BASE_URL"


class EmbeddingApiError(RuntimeError):
    """Raised when the remote embedding service returns an invalid response."""


@dataclass(frozen=True)
class EmbeddingResult:
    """Validated embedding vectors plus optional provider usage metadata."""

    vectors: np.ndarray
    usage: dict[str, int] | None
    response_model: str | None


def _positive_int(value: int | str, *, name: str) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be a positive integer, got {value!r}.") from exc
    if parsed < 1:
        raise ValueError(f"{name} must be a positive integer, got {parsed}.")
    return parsed


def _load_environment(env_path: str | Path | None) -> None:
    if env_path is None:
        return
    path = Path(env_path).expanduser().resolve()
    if not path.is_file():
        return

    from dotenv import load_dotenv

    load_dotenv(dotenv_path=path, override=False)


def _coerce_text_batch(texts: str | Sequence[str]) -> list[str]:
    batch = [texts] if isinstance(texts, str) else list(texts)
    if not batch:
        raise ValueError("texts cannot be empty.")
    invalid_indexes = [
        index
        for index, text in enumerate(batch)
        if not isinstance(text, str) or not text.strip()
    ]
    if invalid_indexes:
        raise ValueError(
            "Every input must be a non-empty string; invalid indexes: "
            f"{invalid_indexes}."
        )
    return batch


def _parse_embedding_response(
    body: dict[str, Any],
    *,
    expected_count: int,
) -> np.ndarray:
    records = body.get("data")
    if not isinstance(records, list):
        raise EmbeddingApiError("Embedding response is missing the data list.")
    if len(records) != expected_count:
        raise EmbeddingApiError(
            "Embedding response count mismatch: "
            f"expected {expected_count}, got {len(records)}."
        )

    indexed_records: list[tuple[int, dict[str, Any]]] = []
    for position, record in enumerate(records):
        if not isinstance(record, dict):
            raise EmbeddingApiError(
                f"Embedding data item {position} is not an object."
            )
        try:
            index = int(record.get("index", position))
        except (TypeError, ValueError) as exc:
            raise EmbeddingApiError(
                f"Embedding data item {position} has an invalid index."
            ) from exc
        indexed_records.append((index, record))
    indexed_records.sort(key=lambda item: item[0])

    actual_indexes = [index for index, _ in indexed_records]
    expected_indexes = list(range(expected_count))
    if actual_indexes != expected_indexes:
        raise EmbeddingApiError(
            "Embedding response indexes are invalid: "
            f"expected {expected_indexes}, got {actual_indexes}."
        )

    vectors = [record.get("embedding") for _, record in indexed_records]
    try:
        array = np.asarray(vectors, dtype=np.float32)
    except (TypeError, ValueError) as exc:
        raise EmbeddingApiError(
            "Embedding response contains malformed vectors."
        ) from exc
    if (
        array.ndim != 2
        or array.shape[0] != expected_count
        or array.shape[1] < 1
        or not np.isfinite(array).all()
    ):
        raise EmbeddingApiError(
            f"Embedding response has an invalid vector shape: {array.shape}."
        )
    return array


def _redact_secret(value: Any, secret: str) -> str:
    text = str(value)
    return text.replace(secret, "<redacted>") if secret else text


def _compatible_embeddings_url(base_url: str) -> str:
    candidate = str(base_url).strip().rstrip("/")
    parsed = urlsplit(candidate)
    if (
        not candidate
        or parsed.scheme not in {"http", "https"}
        or not parsed.netloc
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError(
            f"{OPENAI_COMPATIBLE_BASE_URL_ENV} must be an HTTP(S) base URL."
        )
    if parsed.path.rstrip("/").endswith("/embeddings"):
        return candidate
    return f"{candidate}/embeddings"


class OpenAICompatibleEmbeddingClient:
    """Client for the OpenAI-compatible embedding service configured in .env."""

    # History manifests and document-search adapters also inspect the provider
    # on the class before a client exists. Keep that public contract available.
    provider = "openai-compatible"

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str = DEFAULT_REMOTE_MODEL,
        dimensions: int | None = None,
        timeout: float = DEFAULT_REQUEST_TIMEOUT,
        env_path: str | Path | None = DEFAULT_ENV_PATH,
        session: Any | None = None,
    ) -> None:
        if api_key is None or base_url is None:
            _load_environment(env_path)

        configured_api_key = (
            api_key
            if api_key is not None
            else os.getenv(OPENAI_COMPATIBLE_API_KEY_ENV, "")
        ).strip()
        configured_base_url = (
            base_url
            if base_url is not None
            else os.getenv(OPENAI_COMPATIBLE_BASE_URL_ENV, "")
        ).strip()
        configured_model = str(model).strip()

        if not configured_api_key:
            raise ValueError(f"{OPENAI_COMPATIBLE_API_KEY_ENV} is missing or empty.")
        if not configured_base_url:
            raise ValueError(f"{OPENAI_COMPATIBLE_BASE_URL_ENV} is missing or empty.")
        if not configured_model:
            raise ValueError("model cannot be empty.")

        try:
            configured_timeout = float(timeout)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"timeout must be positive, got {timeout!r}.") from exc
        if configured_timeout <= 0:
            raise ValueError(f"timeout must be positive, got {configured_timeout}.")

        self.endpoint = _compatible_embeddings_url(configured_base_url)
        self.provider = "openai-compatible"
        self.api_key_env = OPENAI_COMPATIBLE_API_KEY_ENV
        self.base_url = configured_base_url.rstrip("/")
        self.model = configured_model
        self.dimensions = (
            None
            if dimensions is None
            else _positive_int(dimensions, name="dimensions")
        )
        self.timeout = configured_timeout
        self._api_key = configured_api_key
        self._session = session if session is not None else self._new_session()

    @staticmethod
    def _new_session() -> requests.Session:
        return requests.Session()

    def encode(self, texts: str | Sequence[str]) -> np.ndarray:
        """Embed one or more texts and return a two-dimensional float32 array."""
        return self.encode_with_usage(texts).vectors

    def encode_with_usage(self, texts: str | Sequence[str]) -> EmbeddingResult:
        """Embed texts and retain optional usage/model fields from the response."""
        batch = _coerce_text_batch(texts)
        body = self._request_embeddings(batch)
        vectors = _parse_embedding_response(body, expected_count=len(batch))
        raw_usage = body.get("usage")
        usage = {
            key: value
            for key, value in (
                raw_usage.items() if isinstance(raw_usage, dict) else []
            )
            if isinstance(key, str)
            and isinstance(value, int)
            and not isinstance(value, bool)
            and value >= 0
        }
        response_model = body.get("model")
        return EmbeddingResult(
            vectors=vectors,
            usage=usage or None,
            response_model=(
                response_model if isinstance(response_model, str) else None
            ),
        )

    def embed_query(self, query: str) -> list[float]:
        """Embed one query and return its vector."""
        return self.encode(query)[0].tolist()

    def close(self) -> None:
        """Release the underlying HTTP session when it exposes ``close``."""
        close = getattr(self._session, "close", None)
        if callable(close):
            close()

    def _request_embeddings(self, batch: list[str]) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self.model,
            "input": batch,
        }
        if self.dimensions is not None:
            payload["dimensions"] = self.dimensions

        try:
            response = self._session.post(
                self.endpoint,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self._api_key}",
                },
                json=payload,
                timeout=self.timeout,
            )
        except requests.RequestException as exc:
            raise EmbeddingApiError(
                "Embedding request failed before receiving a response: "
                f"{_redact_secret(exc, self._api_key)}"
            ) from exc

        if not 200 <= response.status_code < 300:
            response_detail = (
                _redact_secret(response.text, self._api_key)
                .strip()
                .replace("\n", " ")[:500]
            )
            raise EmbeddingApiError(
                f"Embedding API returned HTTP {response.status_code}: "
                f"{response_detail or '<empty response>'}"
            )

        try:
            body = response.json()
        except ValueError as exc:
            raise EmbeddingApiError(
                "Embedding API returned a non-JSON response."
            ) from exc
        if not isinstance(body, dict):
            raise EmbeddingApiError(
                f"Embedding API returned {type(body).__name__}, expected an object."
            )
        return body


def build_embedding_client(
    *,
    api_key: str | None = None,
    base_url: str | None = None,
    model: str = DEFAULT_REMOTE_MODEL,
    dimensions: int | None = None,
    timeout: float = DEFAULT_REQUEST_TIMEOUT,
    env_path: str | Path | None = DEFAULT_ENV_PATH,
    session: Any | None = None,
) -> OpenAICompatibleEmbeddingClient:
    """Build the sole shared embedding route from COMPAT configuration."""
    common = {
        "api_key": api_key,
        "model": model,
        "dimensions": dimensions,
        "timeout": timeout,
        "env_path": env_path,
        "session": session,
    }
    return OpenAICompatibleEmbeddingClient(base_url=base_url, **common)


__all__ = [
    "DEFAULT_ENV_PATH",
    "DEFAULT_REMOTE_MODEL",
    "EmbeddingResult",
    "EmbeddingApiError",
    "OPENAI_COMPATIBLE_API_KEY_ENV",
    "OPENAI_COMPATIBLE_BASE_URL_ENV",
    "OpenAICompatibleEmbeddingClient",
    "build_embedding_client",
]
