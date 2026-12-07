"""Versioned, evidence-cited graph edits over immutable M4 candidate records.

Similarity proposes candidates; semantic decisions enter as explicit plans. No
model is called and no summary or original vector document is silently changed.
"""
from __future__ import annotations

from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import tempfile

from .graph_memory import (
    MANAGED_METHOD, GraphError, GraphReader, add_edge, add_node,
    canonical, digest, file_hash, fork_graph, freeze_graph, get_meta,
    mutable_graph, safe_path, set_meta, write_json,
)

STATES = frozenset({"active", "candidate", "merged", "superseded", "retired"})
ACTIONS = frozenset({"set_conditions", "merge", "supplement", "conflict", "revise", "retire", "activate"})


def conditions(value):
    if not isinstance(value, dict) or len(value) > 16:
        raise GraphError("Conditions must be an object with at most 16 fields")
    for key, item in value.items():
        if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", key):
            raise GraphError("Invalid condition field")
        if type(item) not in (str, int, float, bool) or (isinstance(item, str) and (not item.strip() or len(item) > 512)):
            raise GraphError("Condition values must be bounded scalar values")
        if isinstance(item, float) and not math.isfinite(item):
            raise GraphError("Condition values must be finite")
    return dict(value)


def experience_nodes(conn):
    result = {}
    for row in conn.execute("SELECT * FROM nodes WHERE kind='experience' ORDER BY id"):
        node = dict(row)
        node["payload"] = json.loads(row["payload"])
        result[node["payload"]["path_id"]] = node
    return result


def _save(conn, node):
    conn.execute("UPDATE nodes SET payload=? WHERE id=?", (canonical(node["payload"]), node["id"]))


def _state(node):
    return node["payload"].get("management", {"state": "active", "conditions": {}})


def canonical_path(path_id, nodes):
    seen = set()
    while True:
        if path_id not in nodes or path_id in seen:
            raise GraphError("Missing or cyclic merged experience identity")
        seen.add(path_id)
        state = _state(nodes[path_id])
        if state["state"] != "merged":
            return path_id
        path_id = state["merged_into"]


def management_summary(conn):
    nodes = experience_nodes(conn)
    return {"schema_version": 1, "revision": get_meta(conn, "management", {}).get("revision", 0),
            "states": dict(Counter(_state(n)["state"] for n in nodes.values())),
            "event_count": conn.execute("SELECT count(*) FROM nodes WHERE kind='management_event'").fetchone()[0],
            "candidate_records_immutable": True,
            "semantic_decisions": "explicit_evidence_cited_plans",
            "model_calls": 0, "embedding_calls": 0}


def initialize_management(conn):
    """Enable retrieval of reviewed candidates, without certifying correctness."""
    for node in experience_nodes(conn).values():
        if "management" not in node["payload"]:
            record = node["payload"]["record"]
            pending = []
            if record.get("status") == "ineffective":
                pending.append("historically_ineffective")
            if record.get("candidate_quality", {}).get("rough_assessment") == "needs_supplement":
                pending.append("known_source_or_compatibility_supplement_required")
            state = "candidate" if pending else "active"
            node["payload"]["management"] = {"state": state, "conditions": {},
                "pending_reasons": pending,
                "basis": "preserved source review and quality flags; applicability still unverified"}
            _save(conn, node)
    set_meta(conn, "method", MANAGED_METHOD)
    set_meta(conn, "management", {**get_meta(conn, "management", {}), **management_summary(conn)})


def _evidence(conn, refs):
    if not isinstance(refs, list) or not 1 <= len(refs) <= 16:
        raise GraphError("Each management decision requires 1..16 evidence citations")
    task_ids = set()
    for ref in refs:
        if not isinstance(ref, dict) or set(ref) != {"node_id", "source_sha256", "quote"}:
            raise GraphError("Evidence requires node_id, source_sha256 and quote")
        row = conn.execute("SELECT kind,source_sha256,body,payload FROM nodes WHERE id=?", (ref["node_id"],)).fetchone()
        quote = ref["quote"]
        if (not row or row["kind"] not in {"document", "sample", "task", "step", "observation", "code", "execution"}
                or ref["source_sha256"] != row["source_sha256"]
                or not isinstance(quote, str) or not quote.strip() or len(quote) > 1200
                or quote not in row["body"]):
            raise GraphError("Management evidence hash or quoted source text is invalid")
        task = json.loads(row["payload"]).get("task_id")
        if task is not None:
            task_ids.add(task)
    instruction_ids = set()
    for row in conn.execute("SELECT payload FROM nodes WHERE kind='task'"):
        payload = json.loads(row[0])
        if payload.get("task_id") in task_ids:
            instruction_ids.add(payload["instruction_sha256"])
    return {"evidence_source_task_ids": sorted(task_ids),
            "evidence_source_instruction_sha256": sorted(instruction_ids)}


def _include_sources(state, sources):
    for key, values in sources.items():
        state[key] = sorted(set(state.get(key, [])) | set(values))


def apply_plan(conn, plan, base_snapshot, source):
    if (not isinstance(plan, dict) or plan.get("schema_version") != 1
            or plan.get("base_snapshot_sha256") != base_snapshot
            or not isinstance(plan.get("reviewed_by"), str) or not plan["reviewed_by"].strip()
            or len(plan["reviewed_by"]) > 200
            or not isinstance(plan.get("operations"), list) or len(plan["operations"]) > 200):
        raise GraphError("Management plan requires matching snapshot, reviewer and bounded operations")
    initialize_management(conn)
    revision = get_meta(conn, "management")["revision"] + 1
    for index, operation in enumerate(plan["operations"]):
        if not isinstance(operation, dict) or operation.get("action") not in ACTIONS:
            raise GraphError("Unknown experience management action")
        reason = operation.get("reason")
        if not isinstance(reason, str) or not reason.strip() or len(reason) > 2000:
            raise GraphError("Management decision requires a bounded reason")
        sources = _evidence(conn, operation.get("evidence"))
        nodes = experience_nodes(conn)
        subject = operation.get("path_id")
        if subject not in nodes:
            raise GraphError("Unknown management experience")
        node = nodes[subject]
        state = node["payload"]["management"]
        before = json.loads(canonical(state))
        _include_sources(state, sources)
        action = operation["action"]
        target = operation.get("target_path_id")
        relation = None
        if action in {"merge", "supplement", "conflict", "revise"}:
            if target not in nodes or target == subject:
                raise GraphError("Management relation requires a different existing target")
            target_state = _state(nodes[target])
            if state["state"] != "active" or target_state["state"] != "active":
                raise GraphError("Management relations require active source and target")
            if action == "merge":
                if state["conditions"] != target_state["conditions"]:
                    raise GraphError("Cannot merge experiences with different explicit conditions")
                state.update(state="merged", merged_into=target)
                relation = "MERGED_INTO"
            elif action == "revise":
                state.update(state="superseded", superseded_by=target)
                relation = "SUPERSEDED_BY"
            else:
                relation = "COMPLEMENTS" if action == "supplement" else "CONFLICTS_WITH"
            _include_sources(target_state, sources)
            _save(conn, nodes[target])
            add_edge(conn, node["id"], nodes[target]["id"], relation,
                     {"source": source, "operation": index, "reason": reason, "evidence": operation["evidence"]})
        elif action == "set_conditions":
            if state["state"] != "active":
                raise GraphError("Only active experiences can receive conditions")
            state["conditions"] = conditions(operation.get("conditions"))
            # Condition nodes preserve both current and historical assertions.
            for field, value in state["conditions"].items():
                condition = add_node(conn, "condition", digest([field, value]), f"{field} = {value}",
                                     canonical({field: value}), source=source, source_sha256=digest(plan),
                                     payload={"field": field, "value": value})
                add_edge(conn, node["id"], condition, "HAS_CONDITION_HISTORY",
                         {"source": source, "revision": revision, "evidence": operation["evidence"]})
        elif action == "retire":
            if state["state"] not in {"active", "candidate"}:
                raise GraphError("Only active or candidate experiences can be retired")
            state["state"] = "retired"
        elif action == "activate":
            if state["state"] not in {"candidate", "retired"}:
                raise GraphError("Merged or superseded experiences cannot be reactivated")
            state["state"] = "active"
        _save(conn, node)
        event_data = {"revision": revision, "operation": index, "decision": operation,
                      "reviewed_by": plan["reviewed_by"], "before": before, "after": state,
                      "base_snapshot_sha256": base_snapshot, "source_dependencies": sources}
        event = add_node(conn, "management_event", digest(event_data), f"{action}: {subject}", reason,
                         source=source + f"#/operations/{index}", source_sha256=digest(plan), payload=event_data)
        add_edge(conn, event, node["id"], "UPDATES_EXPERIENCE", {"source": source, "operation": index})
        for ref in operation["evidence"]:
            add_edge(conn, event, ref["node_id"], "CITES", ref)
    # Recheck aliases after every complete transaction, including old aliases.
    nodes = experience_nodes(conn)
    for path_id in nodes:
        canonical_path(path_id, nodes)
    summary = management_summary(conn)
    summary.update(revision=revision, parent_snapshot_sha256=base_snapshot, last_plan_sha256=digest(plan))
    set_meta(conn, "management", summary)
    return summary


def publish_management(graph, plan, output):
    """All operations succeed before a new snapshot becomes visible."""
    output = Path(output).absolute()
    if output.exists():
        raise GraphError("Managed output already exists")
    with GraphReader(graph) as reader:
        if reader.manifest["method"] != MANAGED_METHOD:
            raise GraphError("Build a managed v3 graph before applying plans; v2 remains an append-only control")
        base = reader.manifest["snapshot_sha256"]
    output.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".m4-manage-", dir=output.parent))
    try:
        working = stage / "working"
        fork_graph(graph, working)
        relative = "evidence/management/" + digest(plan) + ".json"
        artifact = safe_path(working, relative)
        artifact.parent.mkdir(parents=True, exist_ok=True)
        write_json(artifact, plan)
        with mutable_graph(working) as conn:
            apply_plan(conn, plan, base, relative)
        return freeze_graph(working, output)
    finally:
        shutil.rmtree(stage)


def query_groups(conn, query_conditions, task_id, instruction_sha):
    """Resolve duplicate identities before self-task and condition filtering."""
    required = conditions({} if query_conditions is None else query_conditions)
    nodes = experience_nodes(conn)
    groups = defaultdict(list)
    for path_id in nodes:
        groups[canonical_path(path_id, nodes)].append(path_id)
    eligible, excluded = {}, {}
    for canonical_id, members in groups.items():
        node = nodes[canonical_id]
        state = _state(node)
        source_ids = set()
        instruction_ids = set()
        for member in members:
            payload = nodes[member]["payload"]
            source_ids.update(payload["source_task_ids"])
            instruction_ids.update(payload["source_instruction_sha256"])
            source_ids.update(_state(nodes[member]).get("evidence_source_task_ids", []))
            instruction_ids.update(_state(nodes[member]).get("evidence_source_instruction_sha256", []))
        reason = None
        if task_id in source_ids or instruction_sha in instruction_ids:
            reason = "current_task_source"
        elif state["state"] != "active":
            reason = state["state"]
        elif any(key in state["conditions"] and (type(state["conditions"][key]) is not type(value)
                 or state["conditions"][key] != value) for key, value in required.items()):
            reason = "condition_mismatch"
        if reason:
            excluded.update({member: reason for member in members})
        else:
            eligible[canonical_id] = {"node": node, "members": members, "conditions": state["conditions"],
                "matched_conditions": sorted(set(required) & set(state["conditions"])),
                "unknown_conditions": sorted(set(required) - set(state["conditions"]))}
    return nodes, eligible, excluded


def similar_candidates(reader, vector_path, *, top_k=5):
    """Read existing candidate vectors locally; no query embedding or LLM call."""
    from .distilled_graph import validate_shared_index
    validate_shared_index(reader, vector_path)
    result = local_candidates(reader.conn, vector_path, top_k=top_k)
    result.update(base_snapshot_sha256=reader.manifest["snapshot_sha256"],
        plan_template={"schema_version": 1, "base_snapshot_sha256": reader.manifest["snapshot_sha256"],
                       "reviewed_by": "", "operations": []})
    return result


def local_candidates(conn, vector_path, *, top_k=5):
    """Used before publication too; vectors must belong to the staged graph."""
    import numpy as np
    from experiment.M4.implementation.mccoder.src.retrieval_history_vector import ChromaHistoryReader, _validate_manifest
    if type(top_k) is not int or not 1 <= top_k <= 10:
        raise GraphError("Candidate top_k must be in 1..10")
    manifest, metadata = _validate_manifest(Path(vector_path))
    identity = get_meta(conn, "shared_distillation")
    if (identity["vector_manifest_sha256"] != file_hash(Path(vector_path)/"build_manifest.json")
            or identity["vector_content_sha256"] != manifest["database_content_sha256"]):
        raise GraphError("Management vectors differ from the staged graph")
    nodes = experience_nodes(conn)
    if manifest["record_count"] == 0:
        if nodes:
            raise GraphError("Empty collection index cannot hide graph experiences")
        return {"source_vector_content_sha256": manifest["database_content_sha256"], "candidates": [],
                "decision": "similarity_only_not_merge_or_support", "model_calls": 0,
                "embedding_calls": 0, "record_count": 0}
    index = ChromaHistoryReader(Path(vector_path), metadata)
    try:
        stored = index.collection.get(include=["embeddings", "documents"])
    finally:
        index.close()
    expected = {record["path_id"]: record for record in manifest["records"]}
    identities = stored["ids"]
    if len(identities) != len(expected) or set(identities) != set(expected):
        raise GraphError("Management candidate vector identities differ from source index")
    for identity, document in zip(identities, stored["documents"], strict=True):
        if hashlib.sha256(document.encode()).hexdigest() != expected[identity]["document_sha256"]:
            raise GraphError("Management candidate document hash mismatch")
        if identity not in nodes or digest(json.loads(document)) != nodes[identity]["payload"]["record_sha256"]:
            raise GraphError("Management candidate differs from graph evidence")
    matrix = np.asarray(stored["embeddings"], dtype=float)
    if matrix.ndim != 2 or not np.isfinite(matrix).all() or np.any(np.linalg.norm(matrix, axis=1) == 0):
        raise GraphError("Invalid management candidate vectors")
    matrix /= np.linalg.norm(matrix, axis=1, keepdims=True)
    rows = []
    for position, identity in enumerate(identities):
        scores = matrix @ matrix[position]
        ranked = sorted((i for i in range(len(identities)) if i != position), key=lambda i: (-scores[i], identities[i]))[:top_k]
        rows.append({"path_id": identity, "candidates": [{"path_id": identities[i], "similarity": round(float(scores[i]), 6)} for i in ranked]})
    return {"source_vector_content_sha256": manifest["database_content_sha256"], "candidates": rows,
            "decision": "similarity_only_not_merge_or_support", "model_calls": 0, "embedding_calls": 0,
            "record_count": len(rows)}


def record_candidates(conn, vector_path, working):
    from time import perf_counter
    started = perf_counter()
    result = local_candidates(conn, vector_path)
    relative = "evidence/management/candidates-" + result["source_vector_content_sha256"] + ".json"
    path = Path(working)/relative
    path.parent.mkdir(parents=True, exist_ok=True)
    write_json(path, result)
    summary = get_meta(conn, "management")
    summary["candidate_search"] = {"source": relative, "sha256": file_hash(path),
        "record_count": result["record_count"], "model_calls": 0, "embedding_calls": 0,
        "elapsed_ms": round((perf_counter()-started)*1000, 3)}
    set_meta(conn, "management", summary)


def document_impact(reader, doc_root):
    changes = []
    for relative, old in reader.manifest["document_files"].items():
        path = safe_path(doc_root, relative)
        current = file_hash(path) if path.is_file() else None
        if current == old:
            continue
        affected = set()
        doc = reader.conn.execute("SELECT id FROM nodes WHERE kind='document' AND source=?", (relative,)).fetchone()
        if doc:
            for row in reader.conn.execute("SELECT n.payload FROM edges e JOIN nodes n ON n.id=e.src WHERE e.dst=? AND n.kind='experience'", (doc[0],)):
                affected.add(json.loads(row[0])["path_id"])
            for api in reader.conn.execute("SELECT dst FROM edges WHERE src=? AND relation='DESCRIBES'", (doc[0],)).fetchall():
                for row in reader.conn.execute("SELECT n.payload FROM edges e JOIN nodes n ON n.id=e.src WHERE e.dst=? AND n.kind='experience'", (api[0],)):
                    affected.add(json.loads(row[0])["path_id"])
        changes.append({"source": relative, "old_sha256": old, "current_sha256": current,
                        "affected_path_ids": sorted(affected)})
    return {"snapshot_sha256": reader.manifest["snapshot_sha256"], "changed_documents": changes,
            "status": "requires_revalidation" if changes else "unchanged", "model_calls": 0, "embedding_calls": 0}
