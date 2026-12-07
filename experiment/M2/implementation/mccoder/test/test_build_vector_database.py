from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np

from experiment.M2.implementation.mccoder.src import build_vector_database as builder
from experiment.shared.userlib.wmx3_vector_sources import (
    COLLECTION_API_SYMBOLS,
    COLLECTION_GUIDES,
    COLLECTION_SAMPLE,
    TokenCounter,
)


class FakeEmbeddingBackend:
    endpoint = "https://aigc-api.example/v1/embeddings"

    def encode(self, texts: list[str]) -> np.ndarray:
        rows = []
        for text in texts:
            digest = hashlib.sha256(text.encode("utf-8")).digest()
            rows.append([value / 255.0 for value in digest[:8]])
        return np.asarray(rows, dtype=np.float32)


class FakeOpenAICompatibleEmbeddingBackend(FakeEmbeddingBackend):
    provider = "openai-compatible"
    model = "text-embedding-3-large"
    endpoint = "https://compatible.example/v1/embeddings"
    api_key_env = "COMPAT_API_KEY"


class CharacterTokenCounter:
    backend = "characters"

    @staticmethod
    def count(text: str) -> int:
        return len(text)


def _fixture_sources(tmp_path: Path) -> tuple[Path, Path, Path]:
    guide_root = tmp_path / "guide"
    api_root = tmp_path / "api"
    guide_root.mkdir()
    api_root.mkdir()
    (guide_root / "motion.md").write_text(
        "# Motion guide\n\nKeep this complete Markdown file.\n",
        encoding="utf-8",
    )
    (api_root / "StartPos.md").write_text(
        "# StartPos\n\n`Motion::StartPos` starts axis motion.\n",
        encoding="utf-8",
    )
    sample_path = tmp_path / "samples.txt"
    sample_path.write_text(
        "// Write C++ code for the first sample\n"
        "wmx3Api::Motion motion;\n"
        "motion.StartPos();\n"
        "//``\n"
        "// Write C++ code for the second sample\n"
        "wmx3Api::CoreMotion core;\n"
        "core.StartCommunication();\n"
        "//``\n",
        encoding="utf-8",
    )
    return guide_root, api_root, sample_path


def _fixture_bundle(tmp_path: Path) -> builder.CorpusBundle:
    guide_root, api_root, sample_path = _fixture_sources(tmp_path)
    return builder.load_corpus(
        guide_root=guide_root,
        api_root=api_root,
        sample_source_path=sample_path,
        counter=TokenCounter(builder.EMBEDDING_MODEL, mode="estimate"),
        sample_target_tokens=64,
        sample_max_tokens=256,
        expected_sample_count=2,
    )


def test_short_markdown_stays_one_complete_vector_document(tmp_path: Path):
    bundle = _fixture_bundle(tmp_path)

    assert bundle.report["collection_counts"] == {
        COLLECTION_API_SYMBOLS: 1,
        COLLECTION_GUIDES: 1,
        COLLECTION_SAMPLE: 2,
    }
    guide_chunk = next(
        chunk
        for chunk in bundle.chunks
        if chunk.collection_key == COLLECTION_GUIDES
    )
    expected = "# Motion guide\n\nKeep this complete Markdown file.\n"
    assert guide_chunk.page_content == expected
    assert guide_chunk.embedding_text == expected
    assert guide_chunk.metadata["part_index"] == 1
    assert guide_chunk.metadata["part_count"] == 1
    assert guide_chunk.metadata["char_start"] == 0
    assert guide_chunk.metadata["char_end"] == len(expected)
    assert guide_chunk.metadata["overlap_chars"] == 0
    assert guide_chunk.metadata["chunking_strategy"] == (
        builder.MARKDOWN_PARSER_VERSION
    )

    sample_chunks = [
        chunk
        for chunk in bundle.chunks
        if chunk.collection_key == COLLECTION_SAMPLE
    ]
    assert len(sample_chunks) == 2
    assert {
        chunk.metadata["chunking_strategy"] for chunk in sample_chunks
    } == {builder.SAMPLE_PARSER_VERSION}


def test_long_markdown_uses_token_limit_with_300_character_overlap(
    tmp_path: Path,
):
    api_root = tmp_path / "api"
    api_root.mkdir()
    text = "0123456789" * 900
    (api_root / "Long.md").write_text(text, encoding="utf-8")

    chunks, stats, _ = builder._markdown_chunks(
        api_root,
        collection_key=COLLECTION_API_SYMBOLS,
        corpus="api",
        knowledge_source="wmx3_markdown_api",
        counter=CharacterTokenCounter(),
    )

    assert len(chunks) == 2
    first, second = chunks
    assert len(first.embedding_text) == builder.MARKDOWN_MAX_TOKENS
    assert first.embedding_text[-builder.MARKDOWN_OVERLAP_CHARS :] == (
        second.embedding_text[: builder.MARKDOWN_OVERLAP_CHARS]
    )
    assert first.metadata["part_index"] == 1
    assert second.metadata["part_index"] == 2
    assert first.metadata["part_count"] == second.metadata["part_count"] == 2
    assert first.metadata["char_start"] == 0
    assert first.metadata["char_end"] == builder.MARKDOWN_MAX_TOKENS
    assert second.metadata["char_start"] == (
        builder.MARKDOWN_MAX_TOKENS - builder.MARKDOWN_OVERLAP_CHARS
    )
    assert second.metadata["char_end"] == len(text)
    assert first.metadata["overlap_chars"] == 0
    assert second.metadata["overlap_chars"] == builder.MARKDOWN_OVERLAP_CHARS
    assert all(
        chunk.metadata["embedding_token_count"]
        <= builder.MARKDOWN_MAX_TOKENS
        for chunk in chunks
    )
    assert stats["split_file_count"] == 1
    assert stats["split_files"][0]["chunk_count"] == 2
    assert stats["max_tokens_per_chunk"] == builder.MARKDOWN_MAX_TOKENS
    assert stats["overlap_chars"] == builder.MARKDOWN_OVERLAP_CHARS


def test_build_writes_three_valid_chroma_collections(tmp_path: Path):
    import chromadb

    bundle = _fixture_bundle(tmp_path)
    database_path = tmp_path / "vector_database" / "wmx3_knowledge"
    manifest = builder.build_vector_database(
        bundle,
        FakeEmbeddingBackend(),
        database_path=database_path,
        collection_prefix="test_wmx3",
        batch_size=2,
        max_retries=0,
        allowed_database_root=database_path.parent,
    )

    assert (database_path / builder.MANIFEST_FILE_NAME).is_file()
    assert manifest["embedding"]["provider"] == "openai-compatible"
    assert manifest["embedding"]["model"] == builder.EMBEDDING_MODEL
    assert manifest["embedding"]["endpoint"] == FakeEmbeddingBackend.endpoint
    assert manifest["embedding"]["api_key_env"] == "COMPAT_API_KEY"
    assert manifest["embedding"]["dimension"] == 8
    client = chromadb.PersistentClient(path=str(database_path))
    try:
        expected_counts = bundle.report["collection_counts"]
        for collection_key, collection_name in manifest["target"][
            "collections"
        ].items():
            collection = client.get_collection(name=collection_name)
            assert collection.count() == expected_counts[collection_key]
    finally:
        builder._close_chroma_client(client)


def test_build_records_openai_compatible_embedding_provenance(tmp_path: Path):
    bundle = _fixture_bundle(tmp_path)
    database_path = tmp_path / "vector_database" / "compatible_knowledge"

    manifest = builder.build_vector_database(
        bundle,
        FakeOpenAICompatibleEmbeddingBackend(),
        database_path=database_path,
        collection_prefix="test_compatible",
        batch_size=2,
        max_retries=0,
        allowed_database_root=database_path.parent,
    )

    assert manifest["embedding"] == {
        "provider": "openai-compatible",
        "model": "text-embedding-3-large",
        "endpoint": "https://compatible.example/v1/embeddings",
        "api_key_env": "COMPAT_API_KEY",
        "dimension": 8,
    }
