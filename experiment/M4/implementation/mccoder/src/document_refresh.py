"""Refresh a managed graph from current docs and source-bound learned records."""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path
import json
import shutil
import tempfile

from .build_graph import build_documents
from .distilled_graph import validate_shared_index
from .experience_management import experience_nodes, management_summary
from .graph_memory import (
    MANAGED_METHOD, GraphError, GraphReader, add_edge, canonical, file_hash, freeze_graph,
    get_meta, mutable_graph, safe_path, set_meta, write_json,
)
from .trajectory_graph import add_document_versions


def reference_mapper(previous_docs, current_docs, source_hashes):
    previous_docs, current_docs = Path(previous_docs), Path(current_docs)
    canonical_paths = {}
    for relative in source_hashes:
        canonical_paths.setdefault(relative.casefold(), []).append(relative)

    @lru_cache(maxsize=None)
    def documents(relative):
        old = safe_path(previous_docs, relative)
        new = safe_path(current_docs, relative)
        if relative not in source_hashes or file_hash(old) != source_hashes[relative]:
            raise GraphError("Historical document differs from the source graph: " + relative)
        if not new.is_file():
            raise GraphError("Current documentation reference is missing: " + relative)
        old_lines, new_lines = old.read_text().splitlines(), new.read_text().splitlines()
        blocks = SequenceMatcher(None, old_lines, new_lines, autojunk=False).get_matching_blocks()
        return old_lines, new_lines, blocks

    def relocate(location):
        relative = location["read_path"]
        if relative not in source_hashes:
            candidates = canonical_paths.get(relative.casefold(), [])
            if len(candidates) != 1:
                raise GraphError("Historical reference has no unique source path: " + relative)
            relative = candidates[0]
        old, new, blocks = documents(relative)
        start = location.get("offset", 1) - 1
        end = min(len(old), start + location.get("limit", 80))
        # A range is relocated only when its complete text remains contiguous.
        for block in blocks:
            if 0 <= start < end and block.a <= start and end <= block.a + block.size:
                offset = block.b + start - block.a + 1
                return {"read_path": relative, "offset": offset, "limit": end - start}, "exact_text_relocated"
        target = relative
        if relative == "SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt":
            target = "wmx3_kb/grep_docs/guide/sdk37-compat/compiler_audit.md"
            new = safe_path(current_docs, target).read_text().splitlines()
        return {"read_path": target, "offset": 1, "limit": min(80, len(new))}, "current_entry_requires_verification"

    return relocate


def experience_record(node):
    """Project current read locations while preserving the stored original record."""
    record = deepcopy(node["payload"]["record"])
    migration = node["payload"].get("document_migration")
    if migration is None:
        return record
    references = migration["references"]
    for step in record["steps"]:
        step["locations"] = [ref["current"] for ref in references
                             if ref["source_run"] == step["source_run"] and ref["event_id"] == step["event_id"]]
        step.pop("arguments", None)
        step["reference_scope"] = "Current documentation entry points. Verify API applicability before reuse."
    record["document_migration"] = {key: migration[key] for key in
                                     ("target_corpus_sha256", "reference_status_counts")}
    return record


def refresh_documents(source_graph, memory, current_docs, previous_docs, split_manifest, output):
    """Build and atomically publish a refreshed snapshot, making no remote calls."""
    source_graph, memory = Path(source_graph).resolve(), Path(memory).resolve()
    current_docs, previous_docs = Path(current_docs).resolve(), Path(previous_docs).resolve()
    output = Path(output).absolute()
    if output.exists():
        raise GraphError("Refreshed graph output already exists")
    with GraphReader(source_graph) as source:
        if source.manifest["method"] != MANAGED_METHOD:
            raise GraphError("Document refresh requires a managed graph")
        source.validate_documents(previous_docs)
        validate_shared_index(source, memory / "vector_database")
        original = experience_nodes(source.conn)
        source_manifest = source.manifest
        previous_management = get_meta(source.conn, "management")
        document_kinds = ("api", "type", "module", "document", "document_version", "sample", "topic")
        marks = ",".join("?" for _ in document_kinds)
        learned_nodes = [dict(row) for row in source.conn.execute(
            f"SELECT * FROM nodes WHERE kind NOT IN ({marks})", document_kinds)]
        learned_ids = {row["id"] for row in learned_nodes}
        learned_edges = [dict(row) for row in source.conn.execute("SELECT * FROM edges")
                         if row["src"] in learned_ids and row["dst"] in learned_ids]
        learned_aliases = [tuple(row) for row in source.conn.execute("SELECT * FROM aliases") if row["node_id"] in learned_ids]
        learned_search = [tuple(row) for row in source.conn.execute("SELECT * FROM search") if row["node_id"] in learned_ids]
        metadata = {row["key"]: json.loads(row["value"]) for row in source.conn.execute("SELECT * FROM metadata")}
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".document-refresh-", dir=output.parent) as temp:
        stage = Path(temp)
        working = stage / "working"
        build_documents(current_docs, split_manifest, working)
        for name in ("evidence", "learned"):
            if (source_graph / name).is_dir():
                shutil.copytree(source_graph / name, working / name)
        relocate = reference_mapper(previous_docs, current_docs, source_manifest["document_files"])
        statuses = Counter()
        with mutable_graph(working) as conn:
            if (get_meta(conn, "split_sha256") != source_manifest["split_sha256"] or
                    get_meta(conn, "train_task_ids") != source_manifest["train_task_ids"]):
                raise GraphError("Document refresh must retain the source training partition")
            protected = {"state", "method", "schema_version", "document_files", "corpus_sha256",
                         "split_sha256", "train_task_ids", "train_instructions", "builder_sources", "documentation_refresh"}
            for key, value in metadata.items():
                if key not in protected:
                    set_meta(conn, key, value)
            set_meta(conn, "method", MANAGED_METHOD)
            conn.executemany("INSERT INTO nodes VALUES (?,?,?,?,?,?,?)",
                             [tuple(node[key] for key in ("id", "kind", "title", "body", "source", "source_sha256", "payload"))
                              for node in learned_nodes])
            conn.executemany("INSERT INTO aliases VALUES (?,?)", learned_aliases)
            conn.executemany("INSERT INTO search VALUES (?,?,?)", learned_search)
            for edge in learned_edges:
                add_edge(conn, edge["src"], edge["dst"], edge["relation"], json.loads(edge["evidence"]))
            add_document_versions(conn)
            current = experience_nodes(conn)
            if set(current) != set(original):
                raise GraphError("Document refresh changed learned experience identities")
            documents = {row["source"]: row["id"] for row in conn.execute("SELECT id,source FROM nodes WHERE kind='document'")}
            samples = sorted((json.loads(row["payload"])["line_start"], row["id"])
                             for row in conn.execute("SELECT id,payload FROM nodes WHERE kind='sample'"))
            aliases = {}
            for row in conn.execute("SELECT alias,node_id FROM aliases JOIN nodes ON nodes.id=aliases.node_id WHERE kind IN ('api','type','module')"):
                aliases.setdefault(row["alias"].casefold(), set()).add(row["node_id"])
            for path_id, node in current.items():
                old = original[path_id]
                if node["payload"]["record_sha256"] != old["payload"]["record_sha256"]:
                    raise GraphError("Document refresh changed a learned record")
                node["payload"]["management"] = deepcopy(old["payload"]["management"])
                references = []
                for step in node["payload"]["record"]["steps"]:
                    for location in step["locations"]:
                        mapped, status = relocate(location)
                        statuses[status] += 1
                        references.append({"source_run": step["source_run"], "event_id": step["event_id"],
                                           "historical": location, "current": mapped, "status": status})
                node["payload"]["document_migration"] = {
                    "source_snapshot_sha256": source_manifest["snapshot_sha256"],
                    "target_corpus_sha256": get_meta(conn, "corpus_sha256"), "references": references,
                    "reference_status_counts": dict(Counter(ref["status"] for ref in references)),
                }
                conn.execute("UPDATE nodes SET payload=? WHERE id=?", (canonical(node["payload"]), node["id"]))
                conn.execute("DELETE FROM edges WHERE src=? AND relation IN ('REFERENCES_DOCUMENT','DOCUMENTED_API')", (node["id"],))
                for api in node["payload"]["record"]["apis"]:
                    candidates = aliases.get(api.casefold(), set()) or aliases.get("wmx3api::" + api.casefold(), set())
                    if len(candidates) == 1:
                        add_edge(conn, node["id"], next(iter(candidates)), "USES_API",
                                 {"path_id": path_id, "api": api, "basis": "historical API label resolved in current documentation"})
                for reference in references:
                    location = reference["current"]
                    if location["read_path"] == "SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt":
                        candidates = [identity for start, identity in samples if start <= location["offset"]]
                        if not candidates:
                            raise GraphError("Current sample reference has no corresponding sample node")
                        doc = candidates[-1]
                    else:
                        doc = documents[location["read_path"]]
                    proof = {"path_id": path_id, **reference}
                    add_edge(conn, node["id"], doc, "REFERENCES_DOCUMENT", proof)
                    for described in conn.execute("SELECT dst FROM edges WHERE src=? AND relation='DESCRIBES'", (doc,)).fetchall():
                        add_edge(conn, node["id"], described[0], "DOCUMENTED_API", proof)
            set_meta(conn, "management", {**previous_management, **management_summary(conn)})
            edition_path = current_docs / "wmx3_kb/grep_docs/_meta/manifest.json"
            edition = json.loads(edition_path.read_text()).get("edition") if edition_path.is_file() else None
            report = {"source_snapshot_sha256": source_manifest["snapshot_sha256"],
                      "source_corpus_sha256": source_manifest["corpus_sha256"],
                      "target_corpus_sha256": get_meta(conn, "corpus_sha256"), "edition": edition,
                      "experience_count": len(current), "reference_count": sum(statuses.values()),
                      "reference_status_counts": dict(statuses), "model_calls": 0, "embedding_calls": 0,
                      "historical_records_preserved": True}
            write_json(working / "evidence/document_refresh.json", report)
            set_meta(conn, "documentation_refresh", report)
            builders = get_meta(conn, "builder_sources", {})
            set_meta(conn, "source_graph_builder_sources", source_manifest["builder_sources"])
            builders[Path(__file__).name] = file_hash(__file__)
            set_meta(conn, "builder_sources", builders)
        release = stage / "release"
        manifest = freeze_graph(working, release)
        with GraphReader(release) as reader:
            reader.validate_documents(current_docs)
            validate_shared_index(reader, memory / "vector_database")
            if len(experience_nodes(reader.conn)) != len(original):
                raise GraphError("Published graph has incomplete learned memory")
        release.rename(output)
        return manifest
