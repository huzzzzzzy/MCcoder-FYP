#!/usr/bin/env python
"""Run the M1 C++ evaluation pipeline with combined-source retrieval."""

from __future__ import annotations

import json
import os
import re
import sys
import textwrap
from collections.abc import Mapping
from contextlib import nullcontext
from dataclasses import dataclass, field
from pathlib import Path
from threading import Lock
from time import perf_counter
from typing import Any, Callable

import chromadb
from chromadb.config import Settings
import numpy as np
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi
import requests


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next(
    root for root in Path(__file__).resolve().parents
    if (root / "eval_test.py").is_file() and (root / "experiment/shared").is_dir()
)
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiment.shared.userlib import eval_wmx3_pipeline as shared_wmx3_pipeline
from experiment.shared.userlib.embedding_api import (
    DEFAULT_REMOTE_MODEL,
    OpenAICompatibleEmbeddingClient,
    build_embedding_client,
)
from experiment.shared.userlib.eval_retrieval_logging import save_retrieval_call
from experiment.shared.userlib.llm_registry import DEFAULT_DEEPSEEK_MODEL
from experiment.shared.userlib.eval_wmx3_pipeline import (
    execute_wmx3_attempt,
    save_wmx3_call_log,
    validation_failure_outcome,
)

ENV_PATH = PROJECT_ROOT / ".env"
CPP_TEMPLATE_PATH = PROJECT_ROOT / "experiment/shared/userlib" / "WMX3Initialization.cpp"
PROMPT_LIBRARY_DIR = PROJECT_ROOT / "experiment/M1" / "prompts"
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "run_results/M1/default"
EMBEDDING_MODEL_NAME = DEFAULT_REMOTE_MODEL
EMBEDDING_DIMENSION = 3072
TASK_DECOMPOSITION_PROMPT_PATH = (
    PROMPT_LIBRARY_DIR / "prompt_task_decomposition.txt"
)
CPP_CODE_GENERATION_PROMPT_PATH = (
    PROMPT_LIBRARY_DIR / "prompt_code_generation.txt"
)
CPP_CODE_CORRECTION_PROMPT_PATH = (
    PROMPT_LIBRARY_DIR / "prompt_code_correction.txt"
)
LLM_TIMEOUT_SECONDS = 300.0

VECTOR_MANIFEST_FILE_NAME = "build_manifest.json"

DEFAULT_TOP_K = 5
DEFAULT_CANDIDATE_K = 12
DEFAULT_MAX_CORRECTION_ATTEMPTS = 2
RRF_CONSTANT = 60
RRF_SOURCE_WEIGHT = 0.5

_EXACT_EDIT_PATTERN = re.compile(
    r"^<<<<<<< SEARCH[ \t]*\r?\n"
    r"(?P<search>.*?)\r?\n"
    r"^=======[ \t]*\r?\n"
    r"(?P<replacement>.*?)\r?\n"
    r"^>>>>>>> REPLACE[ \t]*$",
    re.DOTALL | re.MULTILINE,
)

JsonObject = dict[str, Any]
RetrievalItem = dict[str, Any]
RetrievalBatch = list[RetrievalItem]
ProgressCallback = Callable[[str, str], None]


def vector_database_config(
    source_mode: str,
    collection_keys: tuple[str, ...],
) -> JsonObject:
    return {
        "path": SCRIPT_DIR.parent / "vector_database" / f"wmx3_cpp_{source_mode}_sdk37",
        "source_mode": source_mode,
        "collection_keys": collection_keys,
        "embedding_provider": OpenAICompatibleEmbeddingClient.provider,
        "embedding_model": EMBEDDING_MODEL_NAME,
    }


DATABASE_NAME = "both"
DATABASE = vector_database_config(
    DATABASE_NAME,
    ("documents",),
)


def load_project_environment() -> None:
    """Load API credentials and the WMX3 endpoint from the repository .env."""
    load_dotenv(dotenv_path=ENV_PATH, override=False)


def load_prompt_template(prompt_path: Path) -> str:
    """Load a non-empty UTF-8 prompt template from the M1 directory."""
    if not prompt_path.is_file():
        raise FileNotFoundError(f"Prompt template not found: {prompt_path}")
    prompt = prompt_path.read_text(encoding="utf-8").strip()
    if not prompt:
        raise ValueError(f"Prompt template is empty: {prompt_path}")
    return prompt


def load_cpp_template() -> str:
    if not CPP_TEMPLATE_PATH.is_file():
        raise FileNotFoundError(
            f"C++ initialization template not found: {CPP_TEMPLATE_PATH}"
        )
    template = CPP_TEMPLATE_PATH.read_text(encoding="utf-8").strip()
    if not template:
        raise ValueError(
            f"C++ initialization template is empty: {CPP_TEMPLATE_PATH}"
        )
    return template


def language_label(language: str) -> str:
    if language != "cpp":
        raise ValueError(f"Unsupported generation language: {language}")
    return "C++"


def ensure_task_prefix(task: str, language: str = "cpp") -> str:
    task = task.strip()
    label = language_label(language)
    if re.match(rf"(?i)^write\s+{re.escape(label)}\s+code\b", task):
        return task
    task = re.sub(
        r"(?i)^write\s+(?:python|c#|csharp|c\+\+|cpp)\s+code\s+to\s+",
        "",
        task,
        count=1,
    )
    return f"Write {label} code to {task}"


def build_llms(model_name: str):
    """Use the requested model for every LLM stage."""
    requested_model = str(model_name).strip()
    if not requested_model:
        raise ValueError("model_name cannot be empty.")
    normalized = requested_model.lower()

    from experiment.shared.userlib.llm_api import build_provider_llm

    if normalized == "deepseek-v4-pro":
        runtime_model = "DeepSeek-V4-Pro"
    elif normalized == "deepseek-v4-flash":
        runtime_model = "DeepSeek-V4-Flash"
    else:
        runtime_model = requested_model

    temperature = None
    if normalized.startswith("deepseek"):
        temperature = 0
    elif normalized == "gpt-4o":
        temperature = 0.2

    llm = build_provider_llm(
        runtime_model,
        default_provider="deepseek" if normalized.startswith("deepseek") else "openai-compatible",
        temperature=temperature,
        timeout=LLM_TIMEOUT_SECONDS,
        name=f"MCCoder-M1-{normalized}",
    )
    display_name = "GPT-4o" if normalized == "gpt-4o" else runtime_model
    return llm, llm, display_name


def _call_chat_prompt(
    prompt_path: Path,
    llm,
    prompt_values: Mapping[str, Any],
    *,
    call_name: str,
    llm_log_path: Path | None,
    metadata: JsonObject | None,
) -> str:
    """Render and invoke one logged chat prompt."""
    ensure_project_import_path()
    from experiment.shared.userlib.llm_api import build_str_chain
    from experiment.shared.userlib.llm_calls import call_llm_api

    runnable = build_str_chain(load_prompt_template(prompt_path), llm)
    return call_llm_api(
        runnable,
        dict(prompt_values),
        log_path=llm_log_path,
        call_name=call_name,
        metadata=metadata,
    )


def decompose_with_llm(
    question: str,
    decomposition_llm,
    language: str = "cpp",
    llm_log_path: Path | None = None,
    metadata: JsonObject | None = None,
) -> list[str]:
    response = _call_chat_prompt(
        TASK_DECOMPOSITION_PROMPT_PATH,
        decomposition_llm,
        {"question": question},
        call_name="task_decomposition",
        llm_log_path=llm_log_path,
        metadata=metadata,
    )
    tasks = [line.strip() for line in response.splitlines() if line.strip()]
    if not tasks:
        raise ValueError("The LLM returned no decomposed tasks.")
    return [ensure_task_prefix(task, language) for task in tasks]


def tokenize_for_bm25(text: str) -> list[str]:
    """Tokenize identifiers, numbers, and CJK characters for local BM25."""
    return re.findall(
        r"[a-z_][a-z0-9_.]*|\d+(?:\.\d+)?|[\u4e00-\u9fff]",
        text.lower(),
    )


class EmbeddingSession(requests.Session):
    """Keep embedding requests on the configured service."""

    def post(self, url, **kwargs):
        return super().post(url, allow_redirects=False, **kwargs)


class HybridRetriever:
    """Remote embedding retrieval plus BM25 with reciprocal-rank fusion."""

    def __init__(self):
        database = dict(DATABASE)
        database_path = Path(database["path"])
        if not (database_path / "chroma.sqlite3").is_file():
            raise FileNotFoundError(f"Vector database not found: {database_path}")

        self.source_mode = str(database["source_mode"])
        manifest_path = database_path / VECTOR_MANIFEST_FILE_NAME
        manifest = self._load_manifest(manifest_path)
        manifest_embedding = manifest.get("embedding")
        if not isinstance(manifest_embedding, dict):
            raise TypeError(f"Manifest embedding must be an object: {manifest_path}")
        if manifest_embedding.get("dimension") != EMBEDDING_DIMENSION:
            raise ValueError("Vector database embedding dimension is incompatible")
        collection_names, manifest_collections = self._validate_manifest(
            manifest,
            manifest_path=manifest_path,
            database=database,
        )

        self.collections: dict[str, Any] = {}
        self.collection_counts: dict[str, int] = {}
        self.ids: list[str] = []
        self.documents: list[str] = []
        self.records_by_id: dict[str, RetrievalItem] = {}

        client = chromadb.PersistentClient(path=str(database_path), settings=Settings(anonymized_telemetry=False))
        for collection_key in database["collection_keys"]:
            collection, collection_count = self._load_collection(
                client,
                collection_key=str(collection_key),
                collection_name=str(collection_names[collection_key]),
                database=database,
                manifest_collections=manifest_collections,
            )
            self.collections[str(collection_key)] = collection
            self.collection_counts[str(collection_key)] = collection_count

        self.record_count = len(self.ids)
        self.bm25 = BM25Okapi(
            [tokenize_for_bm25(document) for document in self.documents]
        )
        session = EmbeddingSession()
        session.trust_env = False
        try:
            self.embedding_client = build_embedding_client(
                model=database["embedding_model"],
                env_path=ENV_PATH,
                session=session,
            )
            if self.embedding_client.endpoint != manifest_embedding.get("endpoint"):
                raise ValueError("Configured embedding endpoint differs from the SDK 3.7 index")
        except Exception:
            session.close()
            raise

    @staticmethod
    def _load_manifest(manifest_path: Path) -> JsonObject:
        if not manifest_path.is_file():
            raise FileNotFoundError(
                f"Vector database manifest not found: {manifest_path}"
            )
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"Invalid vector database manifest: {manifest_path}"
            ) from exc
        if not isinstance(manifest, dict):
            raise TypeError(
                f"Vector database manifest must be an object: {manifest_path}"
            )
        return manifest

    def _validate_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        manifest_path: Path,
        database: Mapping[str, Any],
    ) -> tuple[Mapping[str, Any], Mapping[str, Any]]:
        if manifest.get("source_mode") != self.source_mode:
            raise ValueError(
                "Vector database source mode mismatch: expected "
                f"{self.source_mode!r}, got {manifest.get('source_mode')!r}."
            )

        self._validate_manifest_embedding(
            manifest,
            manifest_path=manifest_path,
            database=database,
        )
        return self._manifest_collection_mappings(
            manifest,
            manifest_path=manifest_path,
            database=database,
        )

    @staticmethod
    def _validate_manifest_embedding(
        manifest: Mapping[str, Any],
        *,
        manifest_path: Path,
        database: Mapping[str, Any],
    ) -> None:
        manifest_embedding = manifest.get("embedding")
        if not isinstance(manifest_embedding, dict):
            raise TypeError(
                f"Manifest embedding must be an object: {manifest_path}"
            )
        actual_provider = str(manifest_embedding.get("provider", "")).strip()
        actual_model = str(manifest_embedding.get("model", "")).strip()
        if actual_provider != database["embedding_provider"]:
            raise ValueError(
                "Vector database embedding provider mismatch: "
                f"expected {database['embedding_provider']!r}, "
                f"got {actual_provider!r}."
            )
        if actual_model != database["embedding_model"]:
            raise ValueError(
                "Vector database embedding model mismatch: "
                f"expected {database['embedding_model']!r}, "
                f"got {actual_model!r}."
            )

    @staticmethod
    def _manifest_collection_mappings(
        manifest: Mapping[str, Any],
        *,
        manifest_path: Path,
        database: Mapping[str, Any],
    ) -> tuple[Mapping[str, Any], Mapping[str, Any]]:
        target = manifest.get("target")
        collection_names = (
            target.get("collections") if isinstance(target, dict) else None
        )
        if not isinstance(collection_names, dict):
            raise TypeError(
                f"Manifest collection mapping is invalid: {manifest_path}"
            )
        expected_collection_keys = tuple(database["collection_keys"])
        if set(collection_names) != set(expected_collection_keys):
            raise ValueError(
                "Vector database collection mismatch: "
                f"expected {sorted(expected_collection_keys)}, "
                f"got {sorted(collection_names)}."
            )

        manifest_collections = manifest.get("collections")
        if not isinstance(manifest_collections, dict):
            raise TypeError(
                f"Manifest collection stats are invalid: {manifest_path}"
            )
        return collection_names, manifest_collections

    def _load_collection(
        self,
        client,
        *,
        collection_key: str,
        collection_name: str,
        database: Mapping[str, Any],
        manifest_collections: Mapping[str, Any],
    ) -> tuple[Any, int]:
        collection = client.get_collection(name=collection_name)
        self._validate_collection_metadata(
            collection.metadata,
            collection_name=collection_name,
            collection_key=collection_key,
            database=database,
        )
        collection_count = self._validated_collection_count(
            collection,
            collection_name=collection_name,
            collection_key=collection_key,
            manifest_collections=manifest_collections,
        )
        ids, documents, metadatas = self._load_collection_payload(
            collection,
            collection_name=collection_name,
            collection_count=collection_count,
        )

        for document_id, document, metadata in zip(
            ids,
            documents,
            metadatas,
            strict=True,
        ):
            self._register_record(
                document_id,
                document,
                metadata,
                default_collection_key=collection_key,
            )
        return collection, collection_count

    def _validate_collection_metadata(
        self,
        metadata: Mapping[str, Any] | None,
        *,
        collection_name: str,
        collection_key: str,
        database: Mapping[str, Any],
    ) -> None:
        expected_metadata = {
            "collection_key": collection_key,
            "embedding_provider": database["embedding_provider"],
            "embedding_model": database["embedding_model"],
            "embedding_dimension": EMBEDDING_DIMENSION,
            "source_mode": self.source_mode,
        }
        collection_metadata = metadata or {}
        for key, expected_value in expected_metadata.items():
            if collection_metadata.get(key) != expected_value:
                raise ValueError(
                    f"Vector collection metadata mismatch for {key}: "
                    f"expected {expected_value!r}, got "
                    f"{collection_metadata.get(key)!r} "
                    f"in {collection_name!r}."
                )

    @staticmethod
    def _validated_collection_count(
        collection,
        *,
        collection_name: str,
        collection_key: str,
        manifest_collections: Mapping[str, Any],
    ) -> int:
        collection_count = collection.count()
        collection_stats = manifest_collections.get(collection_key)
        if (
            not isinstance(collection_stats, dict)
            or int(collection_stats.get("record_count", -1))
            != collection_count
        ):
            raise ValueError(
                "Vector collection count does not match manifest: "
                f"{collection_name}"
            )
        if collection_count < 1:
            raise ValueError(f"Vector collection is empty: {collection_name}")
        return collection_count

    @staticmethod
    def _load_collection_payload(
        collection,
        *,
        collection_name: str,
        collection_count: int,
    ) -> tuple[list[Any], list[Any], list[Any]]:
        payload = collection.get(include=["documents", "metadatas"])
        ids = payload["ids"]
        documents = payload["documents"]
        metadatas = payload["metadatas"]
        if (
            documents is None
            or metadatas is None
            or len(ids) != collection_count
            or len(documents) != collection_count
            or len(metadatas) != collection_count
        ):
            raise ValueError(
                f"Incomplete vector collection payload: {collection_name}"
            )
        return ids, documents, metadatas

    def _register_record(
        self,
        document_id: str,
        document: str,
        metadata: Mapping[str, Any] | None,
        *,
        default_collection_key: str,
    ) -> None:
        if document_id in self.records_by_id:
            raise ValueError(
                f"Duplicate vector ID across collections: {document_id}"
            )
        if not isinstance(document, str) or not document.strip():
            raise ValueError(f"Empty vector document: {document_id}")

        record_metadata = dict(metadata) if isinstance(metadata, Mapping) else {}
        record_metadata.setdefault("collection_key", default_collection_key)
        self.ids.append(document_id)
        self.documents.append(document)
        self.records_by_id[document_id] = {
            "collection_key": str(record_metadata["collection_key"]),
            "document": document,
            "metadata": record_metadata,
        }

    def _dense_ranking(
        self,
        query_embedding: list[float],
        candidate_k: int,
    ) -> tuple[list[str], dict[str, float]]:
        candidates: list[tuple[float, str]] = []
        for collection_key, collection in self.collections.items():
            dense_results = collection.query(
                query_embeddings=[query_embedding],
                n_results=min(
                    candidate_k,
                    self.collection_counts[collection_key],
                ),
                include=["distances"],
            )
            candidates.extend(
                (float(distance), document_id)
                for document_id, distance in zip(
                    dense_results["ids"][0],
                    dense_results["distances"][0],
                    strict=True,
                )
            )
        candidates.sort(key=lambda item: (item[0], item[1]))
        candidates = candidates[:candidate_k]
        return (
            [document_id for _, document_id in candidates],
            {
                document_id: distance
                for distance, document_id in candidates
            },
        )

    def _bm25_ranking(
        self,
        query: str,
        candidate_k: int,
    ) -> tuple[list[str], dict[str, float]]:
        scores = self.bm25.get_scores(tokenize_for_bm25(query))
        indices = np.argsort(scores)[::-1][:candidate_k]
        return (
            [self.ids[int(index)] for index in indices],
            {
                self.ids[int(index)]: float(scores[int(index)])
                for index in indices
            },
        )

    @staticmethod
    def _fuse_rankings(
        dense_ids: list[str],
        bm25_ids: list[str],
    ) -> dict[str, float]:
        scores: dict[str, float] = {}
        for ranking in (dense_ids, bm25_ids):
            for rank, document_id in enumerate(ranking, start=1):
                scores[document_id] = scores.get(document_id, 0.0) + (
                    RRF_SOURCE_WEIGHT / (RRF_CONSTANT + rank)
                )
        return scores

    def retrieve(
        self,
        query: str,
        top_k: int = DEFAULT_TOP_K,
        candidate_k: int = DEFAULT_CANDIDATE_K,
    ) -> RetrievalBatch:
        collection_size = self.record_count
        top_k = min(max(1, top_k), collection_size)
        candidate_k = min(max(top_k, candidate_k), collection_size)

        query_embedding = self.embedding_client.embed_query(query)
        dense_ids, dense_distance_by_id = self._dense_ranking(
            query_embedding,
            candidate_k,
        )
        bm25_ids, bm25_score_by_id = self._bm25_ranking(query, candidate_k)
        rrf_scores = self._fuse_rankings(dense_ids, bm25_ids)
        ranked_ids = sorted(
            rrf_scores,
            key=lambda document_id: rrf_scores[document_id],
            reverse=True,
        )[:top_k]

        retrieved: RetrievalBatch = []
        for rank, document_id in enumerate(ranked_ids, start=1):
            record = self.records_by_id[document_id]
            retrieved.append(
                {
                    "rank": rank,
                    "id": document_id,
                    "rrf_score": float(rrf_scores[document_id]),
                    "dense_distance": (
                        float(dense_distance_by_id[document_id])
                        if document_id in dense_distance_by_id
                        else None
                    ),
                    "bm25_score": bm25_score_by_id.get(document_id),
                    "collection_key": record["collection_key"],
                    "metadata": record["metadata"],
                    "document": record["document"],
                }
            )
        return retrieved

def build_context(
    subtasks: list[str],
    retrievals: list[RetrievalBatch],
) -> str:
    task_sections: list[str] = []
    for subtask, retrieved_items in zip(subtasks, retrievals):
        references: list[str] = []
        for item in retrieved_items:
            metadata = item["metadata"]
            source = metadata.get("source", "unknown")
            references.append(
                f"Reference {item['rank']} (source: {source}):\n"
                f"{item['document']}"
            )
        task_sections.append(
            f"Task: {subtask}\n" + "\n\n".join(references)
        )
    return "\n\n----------\n\n".join(task_sections)


def save_retrieval_outputs(
    task_dir: Path,
    subtasks: list[str],
    retrievals: list[RetrievalBatch],
    context: str,
) -> None:
    """Persist the initial retrieval call and the legacy task summary."""
    task_dir.mkdir(parents=True, exist_ok=True)
    results_path = task_dir / "retrieval_results.json"

    structured_results = {
        "subtask_count": len(subtasks),
        "retrieved_per_subtask": [len(items) for items in retrievals],
        "retrieval_context": context,
        "subtasks": [
            {
                "subtask": subtask,
                "retrieval": retrieved_items,
            }
            for subtask, retrieved_items in zip(subtasks, retrievals)
        ],
    }
    save_retrieval_call(
        task_dir,
        "initial",
        {
            "stage": "initial",
            "retrieval_method": "hybrid_dense_bm25",
            **structured_results,
        },
    )
    results_path.write_text(
        json.dumps(structured_results, ensure_ascii=False, indent=2, default=str)
        + "\n",
        encoding="utf-8",
    )
    print(f"Retrieval results saved: {results_path}", flush=True)


def generate_task_fragments(
    question: str,
    context: str,
    code_llm,
    language: str = "cpp",
    llm_log_path: Path | None = None,
    metadata: JsonObject | None = None,
) -> str:
    """Ask the LLM for task-only fragments to insert into Program.cpp."""
    language_label(language)
    return _call_chat_prompt(
        CPP_CODE_GENERATION_PROMPT_PATH,
        code_llm,
        {
            "question": question,
            "context": context,
            "cpp_template": load_cpp_template(),
        },
        call_name="code_generation",
        llm_log_path=llm_log_path,
        metadata=metadata,
    )


def format_correction_references(
    retrieved_items: RetrievalBatch,
) -> str:
    """Format error-specific retrieval results for the correction prompt."""
    if not retrieved_items:
        return "No additional error-specific references were retrieved."

    references = []
    for item in retrieved_items:
        metadata = item.get("metadata") or {}
        source = metadata.get("source", "unknown")
        references.append(
            f"Reference {item.get('rank', len(references) + 1)} "
            f"(source: {source}):\n{item.get('document', '')}"
        )
    return "\n\n".join(references)


def correct_task_fragments(
    question: str,
    current_candidate: str,
    failure: str,
    context: str,
    error_context: str,
    code_llm,
    *,
    llm_log_path: Path | None = None,
    metadata: JsonObject | None = None,
) -> str:
    """Ask the code LLM for exact edits grounded in concrete failure data."""
    return _call_chat_prompt(
        CPP_CODE_CORRECTION_PROMPT_PATH,
        code_llm,
        {
            "question": question,
            "current_candidate": current_candidate,
            "failure": failure,
            "context": context,
            "error_context": error_context,
        },
        call_name="code_correction",
        llm_log_path=llm_log_path,
        metadata=metadata,
    )


def _parse_exact_line_edits(response: str) -> list[tuple[str, str]]:
    """Parse exact contiguous-line SEARCH/REPLACE edits from one response."""
    if not isinstance(response, str) or not response.strip():
        raise ValueError("The correction patch is empty.")
    normalized = response.replace("\r\n", "\n").replace("\r", "\n")
    edits: list[tuple[str, str]] = []
    cursor = 0
    for match in _EXACT_EDIT_PATTERN.finditer(normalized):
        if normalized[cursor:match.start()].strip():
            raise ValueError(
                "Correction output may contain only SEARCH/REPLACE blocks."
            )
        search = match.group("search")
        replacement = match.group("replacement")
        if not search.strip():
            raise ValueError("Every SEARCH block must contain existing lines.")
        edits.append((search, replacement))
        cursor = match.end()
    if normalized[cursor:].strip():
        raise ValueError(
            "Correction output may contain only SEARCH/REPLACE blocks."
        )
    if not edits:
        raise ValueError(
            "A correction patch must contain at least one SEARCH/REPLACE block."
        )
    return edits


def _line_aligned_occurrences(text: str, snippet: str) -> list[int]:
    occurrences: list[int] = []
    cursor = 0
    while True:
        start = text.find(snippet, cursor)
        if start < 0:
            return occurrences
        end = start + len(snippet)
        starts_on_line = start == 0 or text[start - 1] == "\n"
        ends_on_line = end == len(text) or text[end] == "\n"
        if starts_on_line and ends_on_line:
            occurrences.append(start)
        cursor = start + 1


def apply_exact_line_edits(
    current_candidate: str,
    correction_patch: str,
) -> tuple[str, list[dict[str, Any]]]:
    """Apply unique exact matches while preserving every unmatched line."""
    if not isinstance(current_candidate, str):
        raise ValueError("The current fragment candidate must be text.")
    updated = current_candidate.replace("\r\n", "\n").replace("\r", "\n")
    edits = _parse_exact_line_edits(correction_patch)
    applied: list[dict[str, Any]] = []
    for edit_index, (search, replacement) in enumerate(edits, start=1):
        occurrences = _line_aligned_occurrences(updated, search)
        if not occurrences:
            raise ValueError(
                f"SEARCH block {edit_index} does not exactly match complete "
                "contiguous lines in the current candidate."
            )
        if len(occurrences) != 1:
            raise ValueError(
                f"SEARCH block {edit_index} matches {len(occurrences)} places; "
                "include more unchanged context lines to make it unique."
            )

        start = occurrences[0]
        end = start + len(search)
        start_line = updated.count("\n", 0, start) + 1
        old_line_count = search.count("\n") + 1
        new_line_count = 0 if not replacement else replacement.count("\n") + 1
        applied.append(
            {
                "edit_index": edit_index,
                "start_line": start_line,
                "end_line": start_line + old_line_count - 1,
                "old_line_count": old_line_count,
                "new_line_count": new_line_count,
                "search": search,
                "replacement": replacement,
            }
        )
        updated = updated[:start] + replacement + updated[end:]
    return updated, applied


def ensure_project_import_path() -> None:
    project_root = str(PROJECT_ROOT)
    if project_root not in sys.path:
        sys.path.insert(0, project_root)


def _fragment_section(response: str, name: str) -> str:
    pattern = re.compile(
        rf"<{re.escape(name)}>\s*(.*?)\s*</{re.escape(name)}>",
        re.DOTALL,
    )
    matches = pattern.findall(response)
    if len(matches) != 1:
        raise ValueError(
            f"The LLM fragment response must contain exactly one "
            f"<{name}>...</{name}> section."
        )
    content = matches[0].strip()
    if content.startswith("```") and content.endswith("```"):
        lines = content.splitlines()
        content = "\n".join(lines[1:-1]).strip()
    return textwrap.dedent(content).strip()


def _parse_axis_numbers(value: str) -> list[int]:
    if not value:
        return []
    if not re.fullmatch(r"\d+(?:\s*,\s*\d+)*", value.strip()):
        raise ValueError(
            "AXES must contain only comma-separated non-negative integers."
        )
    return sorted({int(item.strip()) for item in value.split(",")})


def _parse_io_addresses(value: str, section_name: str) -> list[tuple[int, int]]:
    if not value:
        return []
    pair_pattern = re.compile(r"\(\s*(\d+)\s*,\s*(\d+)\s*\)")
    pairs = [(int(byte), int(bit)) for byte, bit in pair_pattern.findall(value)]
    residual = pair_pattern.sub("", value).strip(" \t\r\n,;")
    if not pairs or residual:
        raise ValueError(
            f"{section_name} must contain only `(byte, bit)` pairs."
        )
    if any(bit > 7 for _, bit in pairs):
        raise ValueError(f"{section_name} bit values must be between 0 and 7.")
    return sorted(set(pairs))


def _format_task_metadata(
    axes: list[int],
    io_inputs: list[tuple[int, int]],
    io_outputs: list[tuple[int, int]],
) -> str:
    axes_value = "{" + ", ".join(str(axis) for axis in axes) + "}"

    def io_value(addresses: list[tuple[int, int]]) -> str:
        values = ", ".join(f"{{{byte}, {bit}}}" for byte, bit in addresses)
        return "{" + values + "}"

    return "\n".join(
        (
            f"const std::vector<int> Axes{axes_value};",
            f"const std::vector<IoBitAddress> IOInputs{io_value(io_inputs)};",
            f"const std::vector<IoBitAddress> IOOutputs{io_value(io_outputs)};",
        )
    )


def _validate_task_includes(
    value: str,
    *,
    template: str | None = None,
) -> str:
    if not value:
        return ""
    include_pattern = re.compile(
        r'#include\s+(?:<[A-Za-z0-9_./+\-]+>|"[A-Za-z0-9_./+\-]+")'
    )
    template = load_cpp_template() if template is None else template
    existing = {
        line.strip()
        for line in template.splitlines()
        if line.strip().startswith("#include ")
    }
    validated: list[str] = []
    for raw_line in value.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if not include_pattern.fullmatch(line):
            raise ValueError(
                "TASK_INCLUDES may contain only quoted or angle-bracket "
                "#include directives."
            )
        header = line.removeprefix("#include").strip()[1:-1]
        if header.startswith("/") or ".." in Path(header).parts:
            raise ValueError(
                "TASK_INCLUDES headers must not use absolute or parent paths."
            )
        if line not in existing and line not in validated:
            validated.append(line)
    return "\n".join(validated)


def _validate_task_fragments(body: str, members: str) -> None:
    if not body:
        raise ValueError("TASK_BODY cannot be empty.")

    combined = body + "\n" + members
    forbidden_text = (
        "SoftServo.WMX3ApiCLR",
        "WMX3ApiCLR",
        "class Program",
        "≠",
    )
    for text in forbidden_text:
        if text in combined:
            raise ValueError(
                f"Generated task fragments contain forbidden text: {text}"
            )
    if re.search(r"\bint\s+main\s*\(", combined):
        raise ValueError("Generated task fragments must not redefine main.")
    if re.search(r"\bvoid\s+RunTask\s*\(", combined):
        raise ValueError("Generated task fragments must not redefine RunTask.")
    if re.search(r"(?m)^\s*#\s*include\b", combined):
        raise ValueError(
            "#include directives must appear only inside TASK_INCLUDES."
        )
    if re.search(r"(?m)^\s*using\s+(?:System|WMX3ApiCLR)", combined):
        raise ValueError("C# using directives are not valid native C++.")

    protected_methods = (
        "InitializeWmx3",
        "HomeTaskAxesAtCurrentPosition",
        "StartTaskLog",
        "StopTaskLog",
        "Cleanup",
        "EnableTaskAxes",
        "DisableTaskAxesNoThrow",
        "StopTaskAxesNoThrow",
        "ValidateTaskMetadata",
    )
    for method_name in protected_methods:
        if re.search(
            rf"(?m)^\s*[A-Za-z_][\w:<>,*&\s]*\b"
            rf"{re.escape(method_name)}\s*\(",
            members,
        ):
            raise ValueError(
                f"TASK_MEMBERS cannot redefine template method {method_name}."
            )


@dataclass(frozen=True)
class CppTaskFragments:
    """Validated task-specific fragments extracted from an LLM response."""

    axes: list[int]
    io_inputs: list[tuple[int, int]]
    io_outputs: list[tuple[int, int]]
    includes: str
    body: str
    members: str

    @classmethod
    def parse(
        cls,
        response: str,
        *,
        template: str,
    ) -> CppTaskFragments:
        axes = _parse_axis_numbers(_fragment_section(response, "AXES"))
        io_inputs = _parse_io_addresses(
            _fragment_section(response, "IO_INPUTS"),
            "IO_INPUTS",
        )
        io_outputs = _parse_io_addresses(
            _fragment_section(response, "IO_OUTPUTS"),
            "IO_OUTPUTS",
        )
        includes = _validate_task_includes(
            _fragment_section(response, "TASK_INCLUDES"),
            template=template,
        )
        body = _fragment_section(response, "TASK_BODY")
        members = _fragment_section(response, "TASK_MEMBERS")
        _validate_task_fragments(body, members)
        return cls(
            axes=axes,
            io_inputs=io_inputs,
            io_outputs=io_outputs,
            includes=includes,
            body=body,
            members=members,
        )

    def template_regions(self) -> tuple[tuple[str, str], ...]:
        return (
            ("TASK_INCLUDES", self.includes),
            (
                "TASK_METADATA",
                _format_task_metadata(
                    self.axes,
                    self.io_inputs,
                    self.io_outputs,
                ),
            ),
            ("TASK_BODY", self.body),
            ("TASK_MEMBERS", self.members),
        )


def _replace_template_region(template: str, name: str, content: str) -> str:
    pattern = re.compile(
        rf"(?ms)^(?P<indent>[ \t]*)// <{re.escape(name)}>\s*$.*?"
        rf"^(?P=indent)// </{re.escape(name)}>\s*$"
    )

    def replacement(match: re.Match[str]) -> str:
        indent = match.group("indent")
        indented_content = textwrap.indent(textwrap.dedent(content).strip(), indent)
        middle = f"\n{indented_content}" if indented_content else ""
        return (
            f"{indent}// <{name}>"
            f"{middle}\n{indent}// </{name}>"
        )

    updated, count = pattern.subn(replacement, template)
    if count != 1:
        raise ValueError(
            f"C++ template must contain exactly one {name} insertion region."
        )
    return updated


def assemble_generated_cpp(fragment_response: str) -> str:
    """Build Program.cpp by inserting validated LLM fragments into the template."""
    template = load_cpp_template()
    fragments = CppTaskFragments.parse(
        fragment_response,
        template=template,
    )
    generated_code = template
    for region_name, content in fragments.template_regions():
        generated_code = _replace_template_region(
            generated_code,
            region_name,
            content,
        )
    return generated_code


def normalize_generated_cpp(code: str) -> str:
    """Apply only deterministic native C++ spelling normalization."""
    return code.replace("Wmx3Api", "WMX3Api")


# Keep the experiment module's public helper names while delegating their
# implementation to the shared post-generation pipeline.
validate_generated_cpp = shared_wmx3_pipeline.validate_generated_cpp
serialize_remote_command = shared_wmx3_pipeline.serialize_remote_command
serialize_wmx3_result = shared_wmx3_pipeline.serialize_wmx3_result
output_returned_logs_and_plot = (
    shared_wmx3_pipeline.output_returned_logs_and_plot
)
send_generated_cpp = shared_wmx3_pipeline.send_generated_cpp


def model_output_name(model_name: str) -> str:
    return model_name.strip().lower()


def llm_call_log_path(
    task_dir: Path,
    sequence: int,
    call_name: str,
) -> Path:
    """Return an M0-compatible path for one per-task LLM call record."""
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", call_name).strip("_")
    safe_name = safe_name or "llm_call"
    return task_dir / "llm_calls" / f"{sequence:02d}_{safe_name}.json"


@dataclass
class LlmCallLogSequence:
    """Allocate stable, monotonically increasing per-task LLM log names."""

    task_dir: Path
    sequence: int = 1

    def next(self, call_name: str) -> Path:
        path = llm_call_log_path(self.task_dir, self.sequence, call_name)
        self.sequence += 1
        return path


EVAL_MODEL_NAME = os.getenv(
    "MCEVAL_MODEL_NAME",
    DEFAULT_DEEPSEEK_MODEL,
).strip()
llm_name = f"{model_output_name(EVAL_MODEL_NAME)}-M1"
_EVAL_RETRIEVER: HybridRetriever | None = None
_EVAL_RETRIEVER_INIT_LOCK = Lock()
_EVAL_RETRIEVAL_CALL_LOCK = Lock()


def _eval_retriever() -> HybridRetriever:
    """Reuse the embedding API client and Chroma collections across tasks."""
    global _EVAL_RETRIEVER

    retriever = _EVAL_RETRIEVER
    if retriever is None:
        with _EVAL_RETRIEVER_INIT_LOCK:
            retriever = _EVAL_RETRIEVER
            if retriever is None:
                retriever = HybridRetriever()
                _EVAL_RETRIEVER = retriever
    return retriever


def _integer_environment(
    name: str,
    default: int,
    *,
    minimum: int,
    requirement: str,
) -> int:
    raw_value = os.getenv(name, str(default))
    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer.") from exc
    if value < minimum:
        raise ValueError(f"{name} must be {requirement}.")
    return value


def _positive_int_environment(name: str, default: int) -> int:
    return _integer_environment(
        name,
        default,
        minimum=1,
        requirement="a positive integer",
    )


def _nonnegative_int_environment(name: str, default: int) -> int:
    return _integer_environment(
        name,
        default,
        minimum=0,
        requirement="a non-negative integer",
    )


@dataclass(frozen=True)
class EvaluationSettings:
    """Per-process settings that control retrieval and correction bounds."""

    top_k: int
    candidate_k: int
    max_correction_attempts: int

    @classmethod
    def from_environment(cls) -> EvaluationSettings:
        return cls(
            top_k=_positive_int_environment(
                "MCCODER_M1_TOP_K",
                DEFAULT_TOP_K,
            ),
            candidate_k=_positive_int_environment(
                "MCCODER_M1_CANDIDATE_K",
                DEFAULT_CANDIDATE_K,
            ),
            max_correction_attempts=_nonnegative_int_environment(
                "MCCODER_M1_MAX_CORRECTION_ATTEMPTS",
                DEFAULT_MAX_CORRECTION_ATTEMPTS,
            ),
        )


@dataclass
class CppRetryResult:
    """Final code/run state after bounded LLM correction attempts."""

    generated_code: str
    raw_llm_response: str
    validation_errors: list[str]
    wmx3_run: JsonObject
    codereturn: str
    correction_attempts: int
    correction_history: list[JsonObject]
    wmx3_attempts: list[JsonObject]
    correction_llm_time: float


@dataclass(frozen=True)
class _RetryContext:
    """Immutable services, settings, and task data used by one retry loop."""

    question: str
    retrieval_context: str
    code_llm: Any
    retriever: HybridRetriever
    top_k: int
    candidate_k: int
    endpoint: tuple[str, int] | None
    artifacts_dir: Path
    llm_logs: LlmCallLogSequence
    metadata: JsonObject
    max_correction_attempts: int
    retrieval_lock: Any | None
    progress_callback: ProgressCallback | None


@dataclass
class _RetryState:
    """Mutable state owned by one bounded correction loop."""

    code: str
    raw_response: str
    validation_errors: list[str]
    correction_attempts: int = 0
    correction_history: list[JsonObject] = field(default_factory=list)
    wmx3_attempts: list[JsonObject] = field(default_factory=list)
    correction_llm_time: float = 0.0
    previous_failure: str | None = None

    @classmethod
    def initial(
        cls,
        generated_code: str,
        raw_llm_response: str,
        validation_errors: list[str],
    ) -> _RetryState:
        return cls(
            code=generated_code,
            raw_response=raw_llm_response,
            validation_errors=list(validation_errors),
        )

    def final_result(
        self,
        *,
        wmx3_run: JsonObject,
        codereturn: str,
    ) -> CppRetryResult:
        return CppRetryResult(
            generated_code=self.code,
            raw_llm_response=self.raw_response,
            validation_errors=self.validation_errors,
            wmx3_run=wmx3_run,
            codereturn=codereturn,
            correction_attempts=self.correction_attempts,
            correction_history=self.correction_history,
            wmx3_attempts=self.wmx3_attempts,
            correction_llm_time=self.correction_llm_time,
        )


@dataclass(frozen=True)
class _CandidateEvaluation:
    """Normalized validation or WMX3 result for the current code revision."""

    wmx3_run: JsonObject
    codereturn: str
    failure_stage: str
    correctable: bool

    @property
    def succeeded(self) -> bool:
        return bool(self.wmx3_run.get("ok", False))

    def stopped(self, note: str) -> _CandidateEvaluation:
        """Return the same failure with an explanatory terminal note."""
        return _CandidateEvaluation(
            wmx3_run=self.wmx3_run,
            codereturn=self.codereturn + note,
            failure_stage=self.failure_stage,
            correctable=False,
        )


@dataclass(frozen=True)
class _RetryCheckpoint:
    """Code and evaluation state to restore after an unusable correction."""

    code: str
    validation_errors: tuple[str, ...]
    evaluation: _CandidateEvaluation

    @classmethod
    def capture(
        cls,
        state: _RetryState,
        evaluation: _CandidateEvaluation,
    ) -> _RetryCheckpoint:
        return cls(
            code=state.code,
            validation_errors=tuple(state.validation_errors),
            evaluation=evaluation,
        )

    def restore(self, state: _RetryState) -> _CandidateEvaluation:
        state.code = self.code
        state.validation_errors = list(self.validation_errors)
        return self.evaluation


def _wmx3_failure_stage(wmx3_run: Mapping[str, Any]) -> str:
    build = wmx3_run.get("build") or {}
    run = wmx3_run.get("run") or {}
    if build.get("returncode") not in (None, 0):
        return "wmx3_build"
    if run.get("returncode") not in (None, 0):
        return "wmx3_run"
    return "wmx3_status"


def _is_correctable_wmx3_failure(wmx3_run: Mapping[str, Any]) -> bool:
    """Retry only failures confirmed by a completed build/run response."""
    if wmx3_run.get("ok", False):
        return False
    if str(wmx3_run.get("status", "")).lower() == "timeout":
        return False

    build = wmx3_run.get("build") or {}
    run = wmx3_run.get("run") or {}
    return (
        build.get("returncode") not in (None, 0)
        or run.get("returncode") not in (None, 0)
    )


def _has_runtime_error_marker(codereturn: str) -> bool:
    """Recognize legacy WMX3 error strings despite a nominally successful run."""
    return bool(re.search(r"(?i)\b(?:codeerr|error\s+code)\b", codereturn or ""))


def _normalize_wmx3_evaluation(
    wmx3_run: JsonObject,
    codereturn: str,
    error_kind: str | None,
) -> _CandidateEvaluation:
    failure_stage = error_kind or _wmx3_failure_stage(wmx3_run)
    correctable = _is_correctable_wmx3_failure(wmx3_run)
    if not (
        wmx3_run.get("ok", False)
        and _has_runtime_error_marker(codereturn)
    ):
        return _CandidateEvaluation(
            wmx3_run=wmx3_run,
            codereturn=codereturn,
            failure_stage=failure_stage,
            correctable=correctable,
        )

    return _CandidateEvaluation(
        wmx3_run={
            **wmx3_run,
            "ok": False,
            "semantic_error_marker": True,
            "error_kind": "runtime_error_marker",
        },
        codereturn=(
            "status: error\n"
            "error_kind: runtime_error_marker\n"
            f"{codereturn}"
        ),
        failure_stage="wmx3_run",
        correctable=True,
    )


def _report_retry_progress(
    callback: ProgressCallback | None,
    stage: str,
    message: str,
) -> None:
    if callback is None:
        return
    try:
        callback(stage, message)
    except Exception:
        # Progress reporting must not interrupt a hardware cleanup/retry path.
        pass


def _retrieve_correction_context(
    retriever: HybridRetriever,
    failure: str,
    *,
    top_k: int,
    candidate_k: int,
    retrieval_lock: Any | None,
) -> tuple[RetrievalBatch, str, str | None]:
    try:
        lock_context = (
            nullcontext() if retrieval_lock is None else retrieval_lock
        )
        with lock_context:
            retrieved_items = retriever.retrieve(
                failure,
                top_k=top_k,
                candidate_k=candidate_k,
            )
    except Exception as exc:
        retrieval_error = f"{type(exc).__name__}: {exc}"
        return (
            [],
            "Error-specific retrieval was unavailable; use the original context.",
            retrieval_error,
        )
    return retrieved_items, format_correction_references(retrieved_items), None


def _evaluate_candidate(
    state: _RetryState,
    retry_context: _RetryContext,
) -> _CandidateEvaluation:
    if state.validation_errors:
        outcome = validation_failure_outcome(
            state.validation_errors,
            error_kind="cpp_structural_validation",
        )
        return _CandidateEvaluation(
            wmx3_run=outcome.wmx3_run,
            codereturn=outcome.codereturn,
            failure_stage=(
                outcome.error_kind or "cpp_structural_validation"
            ),
            correctable=True,
        )

    execution_attempt = len(state.wmx3_attempts) + 1
    _report_retry_progress(
        retry_context.progress_callback,
        "validation",
        (
            "C++ validation complete; ready for the WMX3 scheduler "
            f"(WMX3 execution attempt {execution_attempt})"
        ),
    )
    outcome = execute_wmx3_attempt(
        state.code,
        endpoint=retry_context.endpoint,
        artifacts_dir=retry_context.artifacts_dir,
        send_code=send_generated_cpp,
        persist_call_log=False,
    )
    evaluation = _normalize_wmx3_evaluation(
        outcome.wmx3_run,
        outcome.codereturn,
        outcome.error_kind,
    )
    save_wmx3_call_log(
        evaluation.wmx3_run,
        evaluation.codereturn,
        retry_context.artifacts_dir,
    )
    state.wmx3_attempts.append(
        {
            "execution_attempt": execution_attempt,
            "code_revision": state.correction_attempts,
            "result": evaluation.wmx3_run,
            "summary": evaluation.codereturn,
        }
    )
    return evaluation


def _request_code_correction(
    state: _RetryState,
    *,
    evaluation: _CandidateEvaluation,
    retry_context: _RetryContext,
) -> tuple[str, JsonObject]:
    retrieved_items, error_context, retrieval_error = (
        _retrieve_correction_context(
            retry_context.retriever,
            evaluation.codereturn,
            top_k=retry_context.top_k,
            candidate_k=retry_context.candidate_k,
            retrieval_lock=retry_context.retrieval_lock,
        )
    )
    save_retrieval_call(
        retry_context.artifacts_dir,
        f"correction_{state.correction_attempts:02d}",
        {
            "stage": "failure_correction",
            "correction_attempt": state.correction_attempts,
            "failure_stage": evaluation.failure_stage,
            "query": evaluation.codereturn,
            "top_k": retry_context.top_k,
            "candidate_k": retry_context.candidate_k,
            "retrieval_error": retrieval_error,
            "retrieved_count": len(retrieved_items),
            "retrieval": retrieved_items,
            "retrieval_context": error_context,
        },
    )
    correction_metadata = {
        **retry_context.metadata,
        "correction_attempt": state.correction_attempts,
        "failure_stage": evaluation.failure_stage,
    }
    correction_started_at = perf_counter()
    correction_patch = correct_task_fragments(
        retry_context.question,
        state.raw_response,
        evaluation.codereturn,
        retry_context.retrieval_context,
        error_context,
        retry_context.code_llm,
        llm_log_path=retry_context.llm_logs.next(
            f"code_correction_{state.correction_attempts}"
        ),
        metadata=correction_metadata,
    )
    state.correction_llm_time += perf_counter() - correction_started_at
    return correction_patch, {
        "correction_attempt": state.correction_attempts,
        "trigger": evaluation.failure_stage,
        "failure": evaluation.codereturn,
        "error_retrieval": retrieved_items,
        "error_retrieval_error": retrieval_error,
        "correction_patch": correction_patch,
        "raw_llm_response": correction_patch,
    }


def _apply_corrected_response(
    state: _RetryState,
    correction_patch: str,
    correction_record: JsonObject,
) -> str | None:
    """Apply one exact patch, returning an error when it cannot be assembled."""
    applied_edits: list[dict[str, Any]] = []
    try:
        merged_response, applied_edits = apply_exact_line_edits(
            state.raw_response,
            correction_patch,
        )
        corrected_code = normalize_generated_cpp(
            assemble_generated_cpp(merged_response)
        )
    except (TypeError, ValueError) as exc:
        assembly_error = (
            f"Correction patch could not be applied or assembled: {exc}"
        )
        correction_record.update(
            {
                "code_changed": None,
                "edit_count": len(applied_edits),
                "edits": applied_edits,
                "assembly_error": str(exc),
                "validation": {
                    "ok": False,
                    "errors": [assembly_error],
                },
            }
        )
        state.correction_history.append(correction_record)
        state.validation_errors = [assembly_error]
        return assembly_error

    corrected_validation_errors = validate_generated_cpp(corrected_code)
    code_changed = corrected_code != state.code
    correction_record.update(
        {
            "code_changed": code_changed,
            "edit_count": len(applied_edits),
            "edits": applied_edits,
            "assembly_error": None,
            "validation": {
                "ok": not corrected_validation_errors,
                "errors": corrected_validation_errors,
            },
        }
    )
    state.correction_history.append(correction_record)
    state.raw_response = merged_response
    state.code = corrected_code
    state.validation_errors = corrected_validation_errors
    return None


def _correction_stop_evaluation(
    state: _RetryState,
    evaluation: _CandidateEvaluation,
    *,
    max_correction_attempts: int,
) -> _CandidateEvaluation | None:
    if (
        not evaluation.correctable
        or state.correction_attempts >= max_correction_attempts
    ):
        return evaluation
    if evaluation.codereturn == state.previous_failure:
        return evaluation.stopped(
            "\ncorrection_stopped: failure result was unchanged "
            "from the previous attempt"
        )
    return None


def _final_assembly_error_evaluation(
    state: _RetryState,
    evaluation: _CandidateEvaluation,
    checkpoint: _RetryCheckpoint,
    assembly_error: str,
    *,
    max_correction_attempts: int,
) -> _CandidateEvaluation | None:
    if state.correction_attempts < max_correction_attempts:
        return None
    restored_evaluation = checkpoint.restore(state)
    return restored_evaluation.stopped(
        f"\ncorrection_error: {assembly_error}"
    )


def _run_correction_loop(
    state: _RetryState,
    retry_context: _RetryContext,
) -> CppRetryResult:
    while True:
        evaluation = _evaluate_candidate(state, retry_context)
        if evaluation.succeeded:
            break

        checkpoint = _RetryCheckpoint.capture(state, evaluation)
        stop_evaluation = _correction_stop_evaluation(
            state,
            evaluation,
            max_correction_attempts=(
                retry_context.max_correction_attempts
            ),
        )
        if stop_evaluation is not None:
            evaluation = stop_evaluation
            break
        state.previous_failure = evaluation.codereturn

        state.correction_attempts += 1
        _report_retry_progress(
            retry_context.progress_callback,
            "correction",
            (
                f"Detected {evaluation.failure_stage}; starting correction "
                f"{state.correction_attempts}/"
                f"{retry_context.max_correction_attempts}"
            ),
        )
        correction_patch, correction_record = _request_code_correction(
            state,
            evaluation=evaluation,
            retry_context=retry_context,
        )
        previous_code = state.code
        assembly_error = _apply_corrected_response(
            state,
            correction_patch,
            correction_record,
        )
        if assembly_error is not None:
            final_evaluation = _final_assembly_error_evaluation(
                state,
                evaluation,
                checkpoint,
                assembly_error,
                max_correction_attempts=(
                    retry_context.max_correction_attempts
                ),
            )
            if final_evaluation is not None:
                evaluation = final_evaluation
                break
            continue

        if state.code == previous_code and not state.validation_errors:
            evaluation = evaluation.stopped(
                "\ncorrection_stopped: the LLM returned unchanged code"
            )
            break

    return state.final_result(
        wmx3_run=evaluation.wmx3_run,
        codereturn=evaluation.codereturn,
    )


def execute_generated_cpp_with_corrections(
    generated_code: str,
    validation_errors: list[str],
    raw_llm_response: str,
    *,
    question: str,
    context: str,
    code_llm,
    retriever: HybridRetriever,
    top_k: int,
    candidate_k: int,
    endpoint: tuple[str, int] | None,
    artifacts_dir: Path,
    llm_logs: LlmCallLogSequence,
    metadata: JsonObject,
    max_correction_attempts: int,
    retrieval_lock: Any | None = None,
    progress_callback: ProgressCallback | None = None,
) -> CppRetryResult:
    """Run native C++ and use failure-grounded corrections before bounded reruns."""
    if max_correction_attempts < 0:
        raise ValueError("max_correction_attempts must be non-negative.")

    state = _RetryState.initial(
        generated_code,
        raw_llm_response,
        validation_errors,
    )
    retry_context = _RetryContext(
        question=question,
        retrieval_context=context,
        code_llm=code_llm,
        retriever=retriever,
        top_k=top_k,
        candidate_k=candidate_k,
        endpoint=endpoint,
        artifacts_dir=artifacts_dir,
        llm_logs=llm_logs,
        metadata=metadata,
        max_correction_attempts=max_correction_attempts,
        retrieval_lock=retrieval_lock,
        progress_callback=progress_callback,
    )
    return _run_correction_loop(state, retry_context)


def _eval_task_output_dir(task_id: int) -> Path:
    output_root = Path(os.getenv("MCCODER_LOG_ROOT", str(DEFAULT_OUTPUT_DIR)))
    return output_root.expanduser().resolve() / llm_name / f"task{task_id}"


@dataclass
class PreparedEvalTask:
    """A generated task waiting for its exclusive turn on the WMX3 device."""

    task_id: int
    task_dir: Path
    generated_code: str
    validation_errors: list[str]
    result: JsonObject
    llm_time: float
    code_llm: Any
    retriever: HybridRetriever
    generation_question: str
    retrieval_context: str
    top_k: int
    candidate_k: int
    llm_logs: LlmCallLogSequence
    llm_metadata: JsonObject
    max_correction_attempts: int


@dataclass(frozen=True)
class GeneratedProgram:
    """One LLM response assembled into the shared C++ template."""

    raw_response: str
    code: str


def _report_task_progress(task_id: int, stage: str, message: str) -> None:
    from experiment.shared.userlib.eval_progress import report_progress

    report_progress(
        task_id,
        stage,
        message,
        agent="m1",
        model=llm_name,
    )


def _retrieve_subtask_context(
    retriever: HybridRetriever,
    subtasks: list[str],
    settings: EvaluationSettings,
    *,
    task_dir: Path,
) -> tuple[list[RetrievalBatch], str]:
    # The embedding client owns a shared requests session, so serialize calls
    # while other workers remain free to perform LLM work.
    with _EVAL_RETRIEVAL_CALL_LOCK:
        retrievals = [
            retriever.retrieve(
                subtask,
                top_k=settings.top_k,
                candidate_k=settings.candidate_k,
            )
            for subtask in subtasks
        ]
    context = build_context(subtasks, retrievals)
    save_retrieval_outputs(task_dir, subtasks, retrievals, context)
    return retrievals, context


def _generate_program(
    question: str,
    context: str,
    code_llm,
    *,
    llm_logs: LlmCallLogSequence,
    metadata: JsonObject,
) -> GeneratedProgram:
    raw_response = generate_task_fragments(
        question,
        context,
        code_llm,
        llm_log_path=llm_logs.next("code_generation"),
        metadata=metadata,
    )
    code = normalize_generated_cpp(assemble_generated_cpp(raw_response))
    return GeneratedProgram(
        raw_response=raw_response,
        code=code,
    )


def _initial_task_result(
    *,
    task_id: int,
    instruction: str,
    generation_question: str,
    difficulty: int | None,
    subtasks: list[str],
    retrievals: list[RetrievalBatch],
    retrieval_context: str,
    program: GeneratedProgram,
    validation_errors: list[str],
    llm_display_name: str,
    task_dir: Path,
    settings: EvaluationSettings,
) -> JsonObject:
    vm_host, vm_port = shared_wmx3_pipeline.resolve_wmx3_endpoint()
    return {
        "task_id": task_id,
        "instruction": instruction,
        "generation_question": generation_question,
        "difficulty": difficulty,
        "database": DATABASE_NAME,
        "decomposition_mode": "llm",
        "subtasks": subtasks,
        "retrieval": retrievals,
        "retrieval_context": retrieval_context,
        "generation_enabled": True,
        "generation_output_mode": "template_fragments",
        "language": "cpp",
        "cpp_template": str(CPP_TEMPLATE_PATH),
        "model_argument": EVAL_MODEL_NAME,
        "model_output_name": model_output_name(EVAL_MODEL_NAME),
        "llm": llm_display_name,
        "output_directory": str(task_dir),
        "wmx3_endpoint": {
            "host": vm_host,
            "port": vm_port,
        },
        "initial_raw_llm_response": program.raw_response,
        "raw_llm_response": program.raw_response,
        "generated_code": program.code,
        "cpp_validation": {
            "ok": not validation_errors,
            "errors": validation_errors,
        },
        "send_to_wmx3": not validation_errors,
        "wmx3_run": None,
        "wmx3_attempts": [],
        "correction": {
            "mode": "exact_contiguous_line_edits",
            "max_attempts": settings.max_correction_attempts,
            "attempts_used": 0,
            "history": [],
        },
    }


def prepare_eval_task(
    task_id: int,
    instruction: str,
    difficulty: int | None = None,
) -> PreparedEvalTask:
    """Perform LLM decomposition, retrieval, generation, and local validation."""
    started_at = perf_counter()
    load_project_environment()
    task_id = int(task_id)
    instruction = str(instruction).strip()
    if not instruction:
        raise ValueError("Instruction cannot be empty.")

    settings = EvaluationSettings.from_environment()
    code_llm, decomposition_llm, llm_display_name = build_llms(EVAL_MODEL_NAME)
    task_dir = _eval_task_output_dir(task_id)
    llm_logs = LlmCallLogSequence(task_dir)
    llm_metadata = {
        "task_id": str(task_id),
        "experiment_name": llm_name,
    }
    generation_question = ensure_task_prefix(instruction)
    _report_task_progress(task_id, "llm", "Calling the model to decompose the task")
    subtasks = decompose_with_llm(
        instruction,
        decomposition_llm,
        llm_log_path=llm_logs.next("task_decomposition"),
        metadata=llm_metadata,
    )

    _report_task_progress(task_id, "retrieval", "Waiting to retrieve relevant APIs")
    retriever = _eval_retriever()
    retrievals, context = _retrieve_subtask_context(
        retriever,
        subtasks,
        settings,
        task_dir=task_dir,
    )

    _report_task_progress(task_id, "llm", "Calling the model to generate C++ code")
    program = _generate_program(
        generation_question,
        context,
        code_llm,
        llm_logs=llm_logs,
        metadata=llm_metadata,
    )
    _report_task_progress(
        task_id,
        "validation",
        "Checking the generated code structure",
    )
    validation_errors = validate_generated_cpp(program.code)
    result = _initial_task_result(
        task_id=task_id,
        instruction=instruction,
        generation_question=generation_question,
        difficulty=difficulty,
        subtasks=subtasks,
        retrievals=retrievals,
        retrieval_context=context,
        program=program,
        validation_errors=validation_errors,
        llm_display_name=llm_display_name,
        task_dir=task_dir,
        settings=settings,
    )
    return PreparedEvalTask(
        task_id=task_id,
        task_dir=task_dir,
        generated_code=program.code,
        validation_errors=validation_errors,
        result=result,
        llm_time=perf_counter() - started_at,
        code_llm=code_llm,
        retriever=retriever,
        generation_question=generation_question,
        retrieval_context=context,
        top_k=settings.top_k,
        candidate_k=settings.candidate_k,
        llm_logs=llm_logs,
        llm_metadata=llm_metadata,
        max_correction_attempts=settings.max_correction_attempts,
    )


def _apply_retry_result(
    prepared: PreparedEvalTask,
    retry_result: CppRetryResult,
) -> None:
    """Update one prepared task with its final correction/execution state."""
    prepared.generated_code = retry_result.generated_code
    prepared.validation_errors = retry_result.validation_errors
    prepared.llm_time += retry_result.correction_llm_time
    prepared.result.update(
        {
            "raw_llm_response": retry_result.raw_llm_response,
            "generated_code": retry_result.generated_code,
            "cpp_validation": {
                "ok": not retry_result.validation_errors,
                "errors": retry_result.validation_errors,
            },
            "send_to_wmx3": bool(retry_result.wmx3_attempts),
            "wmx3_run": retry_result.wmx3_run,
            "wmx3_attempts": retry_result.wmx3_attempts,
            "correction": {
                "mode": "exact_contiguous_line_edits",
                "max_attempts": prepared.max_correction_attempts,
                "attempts_used": retry_result.correction_attempts,
                "history": retry_result.correction_history,
            },
        }
    )


def execute_prepared_eval_task(
    prepared: PreparedEvalTask,
) -> tuple[JsonObject, str]:
    """Run exactly one prepared task on WMX3; callers must serialize this call."""

    def report_retry(stage: str, message: str) -> None:
        _report_task_progress(
            prepared.task_id,
            stage,
            message,
        )

    retry_result = execute_generated_cpp_with_corrections(
        prepared.generated_code,
        prepared.validation_errors,
        prepared.result["raw_llm_response"],
        question=prepared.generation_question,
        context=prepared.retrieval_context,
        code_llm=prepared.code_llm,
        retriever=prepared.retriever,
        top_k=prepared.top_k,
        candidate_k=prepared.candidate_k,
        endpoint=None,
        artifacts_dir=prepared.task_dir,
        llm_logs=prepared.llm_logs,
        metadata=prepared.llm_metadata,
        max_correction_attempts=prepared.max_correction_attempts,
        retrieval_lock=_EVAL_RETRIEVAL_CALL_LOCK,
        progress_callback=report_retry,
    )
    _apply_retry_result(prepared, retry_result)
    codereturn = retry_result.codereturn
    save_task_outputs(prepared.result, prepared.task_dir, codereturn)
    return prepared.result, codereturn


def prepare_task(
    task_id: int,
    message: str,
    difficulty: int | None = None,
) -> PreparedEvalTask:
    """Public preparation hook used by eval_test.py's bounded worker pool."""
    return prepare_eval_task(int(task_id), str(message), difficulty=difficulty)


def execute_prepared_task(prepared: PreparedEvalTask) -> str:
    """Public exclusive-device hook used by eval_test.py's WMX3 queue."""
    _, codereturn = execute_prepared_eval_task(prepared)
    return codereturn + f"\nllm_time: {prepared.llm_time:.3f}s"


def run_eval_task(
    task_id: int,
    instruction: str,
    difficulty: int | None = None,
) -> tuple[dict[str, Any], str]:
    """Run M1's complete generation pipeline for one eval_test task."""
    prepared = prepare_eval_task(task_id, instruction, difficulty=difficulty)
    return execute_prepared_eval_task(prepared)


# Final status classification and persistence are shared across all experiments.
has_execution_error = shared_wmx3_pipeline.has_execution_error
save_task_outputs = shared_wmx3_pipeline.save_task_outputs


if __name__ == "__main__":
    raise SystemExit(
        "Use `python eval_test.py --agent m1` from the project root."
    )
