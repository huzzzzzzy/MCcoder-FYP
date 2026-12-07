"""Inspect the WMX3 corpus or build the two standard HAM-RAG indexes."""

import argparse
from collections import Counter
from contextlib import closing
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if __package__:
    from .wmx3_corpus import DEFAULT_DOC_ROOT, WMX3Corpus
else:
    from wmx3_corpus import DEFAULT_DOC_ROOT, WMX3Corpus


UPSTREAM = Path(__file__).resolve().parent / "HAM-RAG"
DEFAULT_OUTPUT = UPSTREAM / "VectorDatabase" / "wmx3_sdk37"
DEFAULT_SUMMARIES = UPSTREAM.parents[2] / "run_results/M6/image_summaries/results.json"


def corpus_counts(topics):
    kinds = Counter(topic.path.split("/", 1)[0] for topic in topics)
    illustrated = sum(bool(topic.images) for topic in topics)
    images = [figure.path for topic in topics for figure in topic.images]
    return {
        "topics": len(topics),
        "topics_by_directory": dict(sorted(kinds.items())),
        "topics_with_figures": illustrated,
        "figure_references": len(images),
        "unique_figures": len(set(images)),
    }


def load_saved_summaries(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    if not isinstance(data, dict) or not isinstance(data.get("results"), list):
        raise ValueError(f"Expected a saved image summary results list in {path}")
    summaries = {}
    for row in data["results"]:
        if not isinstance(row, dict):
            raise ValueError(f"Invalid image summary record in {path}")
        identity = row.get("record_id")
        if not isinstance(identity, str) or not identity or identity in summaries:
            raise ValueError(f"Missing or duplicate image summary record ID in {path}")
        summaries[identity] = row
    return summaries, hashlib.sha256(raw).hexdigest()


def build_indexes(corpus, topics, output, batch_size, summaries_path=DEFAULT_SUMMARIES):
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"Choose a new index output directory: {output}")
    if output.resolve().is_relative_to(corpus.root):
        raise ValueError("Write the indexes outside the WMX3 source documents.")
    if str(UPSTREAM) not in sys.path:
        sys.path.insert(0, str(UPSTREAM))
    from HAMRAG.ContextText2Vec import ContextText2Vec
    from HAMRAG.SummaryImg2Vec import ContextImgSummaryData, SummaryImg2Vec
    from lib.milvus_grpc_options import MILVUS_LITE_GRPC_OPTIONS
    from lib.wmx3_embeddings import INDEX_EMBEDDING, WMX3TextEmbedder
    from milvus_lite.server_manager import server_manager_instance
    from pymilvus import MilvusClient

    pages = {topic.path: topic for topic in topics}
    text_ids, image_ids = set(), set()
    saved_summaries, summaries_sha256 = load_saved_summaries(summaries_path)
    image_chunks, summary_models = {}, set()
    for topic in topics:
        chunks = []
        for index, figure in enumerate(topic.images):
            identity = hashlib.sha256(f"{topic.path}\0{figure.path}".encode()).hexdigest()
            if identity in image_ids:
                continue
            saved = saved_summaries.get(identity, {})
            content = saved.get("summary")
            if (saved.get("source_file") != topic.path or saved.get("image_path") != figure.path
                    or not isinstance(content, str) or not content.strip()):
                raise ValueError(f"Missing usable summary for {topic.path}: {figure.path}")
            image_ids.add(identity)
            if isinstance(saved.get("model"), str) and saved["model"]:
                summary_models.add(saved["model"])
            chunks.append(ContextImgSummaryData(
                source_file=topic.path,
                chunk_index=index,
                h1_title=topic.title,
                h2_title=topic.toc,
                h3_title="",
                img_url=figure.path,
                alt_text=figure.alt_text,
                img_above_text=topic.context,
                img_below_text="",
                summary_prompt="",
                content=content,
                hash=identity,
            ))
        if chunks:
            image_chunks[topic.path] = chunks

    class WMX3TextIndexer(ContextText2Vec):
        def get_md_files(self):
            return list(pages)

        def extract_chunks_from_markdown(self, file_path, filename):
            chunks = self.extract_chunks_from_text(pages[filename].markdown, filename)
            for chunk in chunks:
                chunk.hash = hashlib.sha256(f"{filename}\0{chunk.hash}".encode()).hexdigest()
                text_ids.add(chunk.hash)
            return chunks

    class WMX3ImageIndexer(SummaryImg2Vec):
        def get_md_files(self):
            return list(image_chunks)

        def extract_chunks_from_markdown(self, filename):
            return image_chunks[filename]

    output.parent.mkdir(parents=True, exist_ok=True)
    with (
        closing(WMX3TextEmbedder()) as embedding,
        TemporaryDirectory(prefix=".wmx3-index-", dir=output.parent) as staging,
    ):
        stage = Path(staging) / "index"
        stage.mkdir()
        options = {
            "model_path": None,
            "input_dir": str(corpus.root),
            "db_path": str(stage),
            "batch_size": batch_size,
            "save_json_backup": False,
            "embedding_model": embedding,
        }
        text_indexer = WMX3TextIndexer(**options)
        print(f"Embedding Markdown from {len(topics)} WMX3 topics.", file=sys.stderr, flush=True)
        text_indexer.run()
        if not text_ids:
            raise ValueError("The WMX3 topics yielded no text chunks.")
        image_indexer = WMX3ImageIndexer(
            **options, image_root_dir=str(corpus.root), use_saved_summaries=True,
        )
        try:
            print(f"Embedding {len(image_ids)} saved image summaries.", file=sys.stderr, flush=True)
            image_indexer.run()
        finally:
            image_indexer._stop_heartbeat.set()
            if image_indexer.heartbeat_thread is not None:
                image_indexer.heartbeat_thread.join()
            if image_indexer.milvus_client is not None:
                image_indexer.milvus_client.close()

        # Publish only complete indexes.
        for indexer, expected in ((text_indexer, text_ids), (image_indexer, image_ids)):
            client = MilvusClient(uri=indexer.db_path, grpc_options=MILVUS_LITE_GRPC_OPTIONS)
            try:
                client.flush(collection_name=indexer.collection_name)
                count = int(client.get_collection_stats(indexer.collection_name)["row_count"])
            finally:
                client.close()
                server_manager_instance.release_server(indexer.db_path)
            if count != len(expected):
                raise RuntimeError(f"{indexer.collection_name}: indexed {count} of {len(expected)} expected records")

        report = {
            **corpus_counts(topics),
            "text_records": len(text_ids),
            "image_records": len(image_ids),
            "summary_model": next(iter(summary_models)) if len(summary_models) == 1 else None,
            "summary_models": sorted(summary_models),
            "summaries_sha256": summaries_sha256,
            "embedding": INDEX_EMBEDDING,
            "embedding_requests": embedding.requests,
            "embedding_usage": dict(embedding.usage),
        }
        (stage / "wmx3_manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        stage.rename(output)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs-root", type=Path, default=DEFAULT_DOC_ROOT)
    parser.add_argument("--page", help="Inspect one corpus-relative API or guide Markdown file.")
    parser.add_argument("--build", action="store_true", help="Build indexes from Markdown and saved image summaries using the embedding API.")
    parser.add_argument("--summaries", type=Path, default=DEFAULT_SUMMARIES, help="JSON containing the saved image summary results.")
    parser.add_argument("--output", type=Path, help="New index directory. A single-page build requires an explicit output.")
    parser.add_argument("--batch-size", type=int, default=16)
    args = parser.parse_args()
    if args.batch_size < 1:
        parser.error("--batch-size must be positive.")
    if args.build and args.page and args.output is None:
        parser.error("Use --output for a single-page build.")

    try:
        corpus = WMX3Corpus(args.docs_root)
        topics = [corpus.topic(args.page)] if args.page else list(corpus.topics())
        if not topics:
            raise ValueError("No SDK topics found.")
        if args.build:
            output = (args.output or DEFAULT_OUTPUT).expanduser().absolute()
            result = build_indexes(corpus, topics, output, args.batch_size, args.summaries.expanduser())
        else:
            result = asdict(topics[0]) if args.page else corpus_counts(topics)
    except ImportError as error:
        parser.error(f"{error}. See the M6 README for installation requirements.")
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
