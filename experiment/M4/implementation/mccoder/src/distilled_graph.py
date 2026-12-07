"""M4's distilled experiences, retrieved by shared vectors plus graph relations.

Distillation and index embeddings are performed once by the M4 builder. Building
this graph makes no model/embedding call and never turns raw attempts into learned
experience. Querying reuses M4's exact vector reader and one query embedding.
"""
from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import tempfile

from experiment.M4.implementation.mccoder.src.training_sources import load_training_set
from experiment.M4.implementation.mccoder.src.learn_m2_trajectories import source_metadata
from experiment.M4.implementation.mccoder.base_m2.m2_experiment import _tool_result
from experiment.M4.implementation.mccoder.src.import_retrieval_routes import index_session, _result_locations
from experiment.M4.implementation.mccoder.src.retrieval_history import initialize_database, load_history_paths, _bounded_hit
from experiment.M4.implementation.mccoder.src.retrieval_history_vector import (
    _validate_manifest, build_empty_collection_index, query_prompt_history,
)
from .build_graph import alias_index, build_documents, resolve_references
from .graph_memory import (
    MANAGED_METHOD, VECTOR_METHOD, GraphError, add_edge, add_node, canonical, digest, excerpt,
    file_hash, freeze_graph, fork_graph, get_meta, mutable_graph, node_id, safe_path, set_meta,
    write_json,
)


def shared_identity(memory):
    """Validate a completed shared distillation before any graph/model work."""
    memory = Path(memory).resolve()
    report_path = safe_path(memory, "manifest.json")
    report = json.loads(report_path.read_text(encoding="utf-8"))
    if (report.get("method") != "M4" or report.get("status") != "ready"
            or report.get("runtime_ready") is not True):
        raise GraphError("Shared M4/M4 distillation is not ready; previews are not learned memory")
    vector, _ = _validate_manifest(memory/"vector_database")
    history = safe_path(memory, "history.sqlite3")
    if file_hash(history) != vector["source_database_sha256"]:
        raise GraphError("Shared distilled history differs from its vector index")
    return report, vector, {
        "source_bundle_sha256": report["source_bundle_sha256"],
        "build_manifest_sha256": file_hash(report_path),
        "vector_manifest_sha256": file_hash(memory/"vector_database/build_manifest.json"),
        "vector_content_sha256": vector["database_content_sha256"],
        "history_sha256": vector["source_database_sha256"],
        "records_sha256": vector["records_sha256"],
        "record_count": vector["record_count"],
        "learning_model": report.get("learning_model"),
    }


def publish_document_memory(doc_root, output, report, split_manifest=None):
    """Publish a document graph and a matching zero-record history."""
    from .experience_management import initialize_management, record_candidates
    from .trajectory_graph import add_document_versions

    output = Path(output).absolute()
    if output.exists():
        raise FileExistsError(f"Initial memory already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".m4-initial-", dir=output.parent) as temporary:
        stage = Path(temporary) / "memory"
        stage.mkdir()
        initialize_database(stage / "history.sqlite3")
        vector = build_empty_collection_index(stage / "history.sqlite3", stage / "vector_database")
        vector["source_database"] = str(output / "history.sqlite3")
        write_json(stage / "vector_database/build_manifest.json", vector)
        write_json(stage / "manifest.json", report)
        _, _, identity = shared_identity(stage)
        working = Path(temporary) / "working_graph"
        build_documents(doc_root, split_manifest, working)
        with mutable_graph(working) as conn:
            set_meta(conn, "shared_distillation", identity)
            add_document_versions(conn)
            initialize_management(conn)
            record_candidates(conn, stage / "vector_database", working)
        freeze_graph(working, stage / "graph")
        stage.rename(output)
    return output


def _route_provenance(record, tasks):
    origins = set()
    for step in record["steps"]:
        match = re.fullmatch(r"task([1-9][0-9]*)", step.get("source_task", ""))
        if not match or int(match[1]) not in tasks:
            raise GraphError("Distilled route contains test/outside-partition source")
        number = int(match[1]); origins.add(number)
        task = tasks[number]
        session = task["sessions"][0]
        if step["source_run"] != session["source_run"]:
            raise GraphError("Distilled route source session differs from training evidence")
        calls, _, results = index_session(session["records"])
        succeeded = {result[0] for row in session["records"]
                     if (result := _tool_result(row)) is not None and result[1]}
        call = calls.get(step["event_id"])
        result = results.get(call["call_id"]) if call else None
        if (not call or call["call_id"] not in succeeded or not result
                or step["tool"] != call["tool"] or step["arguments"] != call["arguments"]
                or step["locations"] != _result_locations(call["tool"], call["arguments"], result["text"])
                or step["document_version"] != "tool-result-sha256:" + hashlib.sha256(result["text"].encode()).hexdigest()):
            raise GraphError("Distilled route is not supported by the original successful retrieval")
    if not origins:
        raise GraphError("Distilled experience has no training provenance")
    if len(origins) != 1 or record.get('training_source') != source_metadata(tasks[next(iter(origins))]):
        raise GraphError("Distilled guidance/conditions metadata differs from its training source")
    implementation = record.get("implementation")
    if implementation and not any(tasks[number]['attempts'][-1].get('ok')
                                  and tasks[number]['attempts'][-1]['code_sha256'] == implementation['program_sha256']
                                  for number in origins):
        raise GraphError("Distilled implementation lacks actual successful submission evidence")
    return sorted(origins)


def build_from_m4(memory, bundle, doc_root, split_manifest, output, *, managed=False):
    """Publish graph nodes from exactly the same learned records indexed by M4."""
    memory, output = Path(memory).resolve(), Path(output).absolute()
    if output.exists():
        raise GraphError("Graph output already exists")
    report, vector, identity = shared_identity(memory)
    bundle_manifest, source_tasks = load_training_set(bundle)
    if (report["source_bundle_sha256"] != bundle_manifest["bundle_sha256"]
            or report["task_order"] != bundle_manifest["task_order"]):
        raise GraphError("M4 and M4 must use the identical distilled training source")
    records = load_history_paths(memory/"history.sqlite3")
    expected = {item["path_id"]: item for item in vector["records"]}
    if len(records) != len(expected):
        raise GraphError("Distilled route catalog differs from the vector catalog")
    tasks = {task["task_id"]: task for task in source_tasks}
    model = report.get("learning_model") or {}
    if any(task["conditions"].get("provider") != model.get("provider")
           or task["conditions"].get("runtime_model") != model.get("model") for task in tasks.values()):
        raise GraphError("Shared experience learning model differs from its frozen training source")
    origins = {}
    for record in records:
        entry = expected.get(record["path_id"])
        if not entry or digest(record) != entry["document_sha256"]:
            raise GraphError("Distilled route hash differs from M4's indexed document")
        origins[record["path_id"]] = _route_provenance(record, tasks)
    output.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".m4-distilled-", dir=output.parent))
    working = stage/"working"
    try:
        build_documents(doc_root, split_manifest, working)
        with mutable_graph(working) as conn:
            allowed = get_meta(conn, "train_instructions")
            for number, task in tasks.items():
                if str(number) not in allowed or hashlib.sha256(task["instruction"].encode()).hexdigest() != allowed[str(number)]["instruction_sha256"]:
                    raise GraphError("Source task is outside the current train split or has a changed instruction")
            proofs = working/"learned";proofs.mkdir()
            write_json(proofs/"records.json", records)
            shutil.copy2(memory/"manifest.json", proofs/"m4_build_manifest.json")
            shutil.copy2(memory/"vector_database/build_manifest.json", proofs/"vector_manifest.json")
            # Freeze original evidence once; no second distillation or vector build.
            evidence = working/"evidence"/bundle_manifest["bundle_sha256"]
            evidence.mkdir(parents=True)
            for name in sorted(source_tasks.files):
                target = evidence/name;target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(safe_path(bundle, name), target)
            # Only learning files are frozen; the package's evaluation directory
            # remains outside this graph evidence snapshot.
            _, frozen_tasks = load_training_set(evidence)
            for _ in frozen_tasks:
                pass
            aliases = defaultdict(set)
            for row in conn.execute("SELECT alias,node_id FROM aliases JOIN nodes ON aliases.node_id=nodes.id WHERE kind IN ('api','type','module')"):
                aliases[row["alias"].casefold()].add(row["node_id"])
            documents = {r["source"]: r["id"] for r in conn.execute("SELECT id,source FROM nodes WHERE kind='document'")}
            for record in records:
                path_id = record["path_id"]
                task_ids = origins[path_id]
                payload = {"representation": "distilled_m4_route", "path_id": path_id,
                           "source_task_ids": task_ids, "source_instruction_sha256": [hashlib.sha256(tasks[n]["instruction"].encode()).hexdigest() for n in task_ids],
                           "record": record, "record_sha256": digest(record),
                           "correctness": "unverified", "partition": "train"}
                experience = add_node(conn, "experience", path_id, record["question"], record["summary"],
                                      source="learned/records.json#" + path_id, source_sha256=digest(record), payload=payload)
                for api in record["apis"]:
                    candidates = aliases.get(api.casefold(), set()) or aliases.get("wmx3api::" + api.casefold(), set())
                    if len(candidates) == 1:
                        add_edge(conn, experience, next(iter(candidates)), "USES_API", {"path_id": path_id, "api": api, "basis": "distilled route API label"})
                for step in record["steps"]:
                    for location in step["locations"]:
                        doc = documents.get(location["read_path"])
                        if doc:
                            add_edge(conn, experience, doc, "REFERENCES_DOCUMENT", {"path_id": path_id, "source_run": step["source_run"], "event_id": step["event_id"], "location": location})
                            for described in conn.execute("SELECT dst FROM edges WHERE src=? AND relation='DESCRIBES'", (doc,)).fetchall():
                                add_edge(conn, experience, described[0], "DOCUMENTED_API", {"path_id": path_id, "document_node": doc, "basis": "retained document describes this API"})
            set_meta(conn, "method", VECTOR_METHOD)
            set_meta(conn, "shared_distillation", identity)
            set_meta(conn, "conditions_sha256", bundle_manifest["conditions_sha256"])
            set_meta(conn, "training_tasks", [{"task_id": n, "instruction_sha256": hashlib.sha256(tasks[n]["instruction"].encode()).hexdigest(),
                     "bundle_sha256": bundle_manifest["bundle_sha256"]} for n in sorted(tasks)])
            set_meta(conn, "bundles", [{"bundle_sha256": bundle_manifest["bundle_sha256"], "task_ids": sorted(tasks), "complete_source_bundle": bundle_manifest["complete_train"]}])
            set_meta(conn, "builder_sources", {p.name: file_hash(p) for p in (Path(__file__), Path(__file__).with_name("build_graph.py"), Path(__file__).with_name("graph_memory.py"))})
            if managed:
                from .experience_management import initialize_management, record_candidates
                from .trajectory_graph import add_document_versions, add_trajectory
                for number, task in tasks.items():
                    relative = f"evidence/trajectories/task{number}.json"
                    path = working/relative
                    path.parent.mkdir(parents=True, exist_ok=True)
                    write_json(path, task)
                    add_trajectory(conn, task, relative)
                add_document_versions(conn)
                initialize_management(conn)
                record_candidates(conn, memory/"vector_database", working)
                set_meta(conn, "builder_sources", {name: file_hash(Path(__file__).with_name(name)) for name in
                    ("distilled_graph.py", "graph_memory.py", "build_graph.py", "experience_management.py", "trajectory_graph.py")})
        manifest = freeze_graph(working, output)
        return manifest
    finally:
        shutil.rmtree(stage)


def validate_shared_index(reader, vector_path):
    if reader.manifest["method"] not in {VECTOR_METHOD, MANAGED_METHOD}:
        raise GraphError("M4 requires distilled experiences plus vector retrieval; raw-attempt v1 graph is only an archived prototype")
    identity = reader.manifest["shared_distillation"]
    vector_path = Path(vector_path)
    manifest, _ = _validate_manifest(vector_path)
    if (file_hash(vector_path/"build_manifest.json") != identity["vector_manifest_sha256"]
            or manifest["database_content_sha256"] != identity["vector_content_sha256"]):
        raise GraphError("M4 graph and shared M4 vector index are from different experience snapshots")
    return identity


def append_online_experience(source_graph, memory, task, imported, output):
    """Locally link this completed task's M4 summaries; no second model call."""
    memory, output = Path(memory), Path(output)
    working = memory/"graph_working"
    fork_graph(source_graph, working)
    try:
        report, vector, identity = shared_identity(memory)
        new_ids = {p["path_id"] for p in imported["paths"]}
        records = [r for r in load_history_paths(memory/"history.sqlite3") if r["path_id"] in new_ids]
        if len(records) != len(new_ids):
            raise GraphError("Online graph routes differ from the published history")
        with mutable_graph(working) as conn:
            # The provenance marker survives when a collected library becomes
            # the initial state of a formal test. Only the active writer phase
            # determines whether new tasks must belong to the source partition.
            collecting = report.get("online_method") == "m4-source-collection"
            if collecting and task["task_id"] not in get_meta(conn, "train_task_ids"):
                raise GraphError("Source collection cannot learn held-out tasks")
            aliases = defaultdict(set)
            for row in conn.execute("SELECT alias,node_id FROM aliases JOIN nodes ON aliases.node_id=nodes.id WHERE kind IN ('api','type','module')"):
                aliases[row["alias"].casefold()].add(row["node_id"])
            documents = {r["source"]: r["id"] for r in conn.execute("SELECT id,source FROM nodes WHERE kind='document'")}
            proof = working/"evidence/online"/f"task{task['task_id']}"
            proof.mkdir(parents=True)
            write_json(proof/"records.json", records)
            write_json(proof/"execution.json", task)
            for record in records:
                path_id = record["path_id"]
                if any(step["source_task"] != f"task{task['task_id']}" for step in record["steps"]):
                    raise GraphError("Online experience contains another task's source")
                payload = {"representation": "distilled_m4_route", "path_id": path_id,
                    "source_task_ids": [task["task_id"]],
                    "source_instruction_sha256": [hashlib.sha256(task["instruction"].encode()).hexdigest()],
                    "record": record, "record_sha256": digest(record),
                    "correctness": "unverified", "partition": "train" if collecting else "online_observed"}
                experience = add_node(conn, "experience", path_id, record["question"], record["summary"],
                    source=f"evidence/online/task{task['task_id']}/records.json#{path_id}",
                    source_sha256=digest(record), payload=payload)
                for api in record["apis"]:
                    candidates = aliases.get(api.casefold(), set()) or aliases.get("wmx3api::"+api.casefold(), set())
                    if len(candidates) == 1:
                        add_edge(conn, experience, next(iter(candidates)), "USES_API", {"path_id": path_id, "api": api, "basis": "online distilled route label"})
                for step in record["steps"]:
                    for location in step["locations"]:
                        doc = documents.get(location["read_path"])
                        if doc:
                            add_edge(conn, experience, doc, "REFERENCES_DOCUMENT", {"path_id": path_id, "event_id": step["event_id"], "location": location})
                            for row in conn.execute("SELECT dst FROM edges WHERE src=? AND relation='DESCRIBES'", (doc,)).fetchall():
                                add_edge(conn, experience, row[0], "DOCUMENTED_API", {"path_id": path_id, "document_node": doc})
            set_meta(conn, "shared_distillation", identity)
            if collecting:
                training = get_meta(conn, "training_tasks", [])
                if any(t["task_id"] == task["task_id"] for t in training):
                    raise GraphError("Source task was already collected")
                set_meta(conn, "training_tasks", [*training, {"task_id": task["task_id"],
                    "instruction_sha256": hashlib.sha256(task["instruction"].encode()).hexdigest(),
                    "bundle_sha256": report["source_bundle_sha256"]}])
            if get_meta(conn, "method") == MANAGED_METHOD:
                from .experience_management import initialize_management, record_candidates
                from .trajectory_graph import add_trajectory
                add_trajectory(conn, task, f"evidence/online/task{task['task_id']}/execution.json")
                initialize_management(conn)
                record_candidates(conn, memory/"vector_database", working)
            set_meta(conn, "online", {"protocol": "prequential_online_v1", "observed_task_ids": report["online_task_ids"],
                                      "previous_snapshot_sha256": json.loads((Path(source_graph)/"manifest.json").read_text())["snapshot_sha256"]})
        return freeze_graph(working, output)
    finally:
        shutil.rmtree(working)


RELATIONS = {"USES_API": 1.0, "DOCUMENTED_API": 1.0, "REFERENCES_DOCUMENT": 1.0,
             "DESCRIBES": 0.8, "USES_TYPE": 0.55, "MENTIONS": 0.45, "IN_TOPIC": 0.2, "MEMBER_OF": 0.15,
             "COMPLEMENTS": 0.65}


def query_distilled_graph(reader, vector_path, instruction, *, task_id=None, seed_k=2,
                          experience_k=2, hops=2, graph_weight=0.2, max_neighbors=40,
                          max_reference_nodes=4, max_bytes=60000,
                          embedding_factory=None, vector_reader_factory=None, query_conditions=None,
                          exclude_instruction_sha256=None):
    validate_shared_index(reader, vector_path)  # Fails before any embedding call.
    for name, value, low, high in (("seed_k",seed_k,1,5),("experience_k",experience_k,1,5),("hops",hops,0,2),
                                  ("max_neighbors",max_neighbors,1,100),("max_reference_nodes",max_reference_nodes,0,10),
                                  ("max_bytes",max_bytes,4000,60000)):
        if type(value) is not int or not low <= value <= high:
            raise GraphError("Invalid graph retrieval bound: " + name)
    if isinstance(graph_weight, bool) or not isinstance(graph_weight, (float,int)) or not 0 <= graph_weight <= 0.5:
        raise GraphError("graph_weight must be in 0..0.5")
    managed = reader.manifest["method"] == MANAGED_METHOD
    groups = excluded = {}
    # An execution-time subquery is not the task Instruction. Keep self-source
    # exclusion tied to the original task even when the Agent changes its query.
    instruction_sha = exclude_instruction_sha256 or hashlib.sha256(instruction.encode()).hexdigest()
    if managed:
        from .experience_management import canonical_path, query_groups
        management_nodes, groups, excluded = query_groups(reader.conn, query_conditions, task_id, instruction_sha)
    elif query_conditions:
        raise GraphError("Condition filtering requires a managed v3 graph")
    options = {"top_k": seed_k, "include_ranked_candidates": True}
    if embedding_factory is not None: options["embedding_factory"] = embedding_factory
    if vector_reader_factory is not None: options["reader_factory"] = vector_reader_factory
    vector = query_prompt_history(Path(vector_path), instruction, **options)
    candidates = {}
    for item in vector.get("ranked_candidates", []):
        identity = node_id("experience", item["path_id"])
        node = reader.node(identity)
        if digest(item["record"]) != node["payload"]["record_sha256"]:
            raise GraphError("Vector result differs from the graph's distilled experience")
        if managed:
            path_id = canonical_path(item["path_id"], management_nodes)
            if path_id not in groups:
                continue
            representative = groups[path_id]["node"]
            item = {**item, "path_id": path_id, "record": representative["payload"]["record"]}
            identity = representative["id"]
            if identity in candidates and candidates[identity]["distance"] <= item["distance"]:
                continue
        if (task_id in node["payload"]["source_task_ids"]
                or instruction_sha in node["payload"]["source_instruction_sha256"]):
            continue
        candidates[identity] = {**item, "semantic_score": max(-1.0,min(1.0,1-float(item["distance"]))) }
    seeds = sorted(candidates, key=lambda identity: (candidates[identity]["distance"], candidates[identity]["path_id"]))[:seed_k]
    reached = {identity: {"strength": 1.0, "path": [identity], "edges": []} for identity in seeds}
    api_seeds = []
    if managed and hops:
        api_seeds = sorted(resolve_references(instruction, alias_index(reader.conn)))[:seed_k]
        reached.update({identity: {"strength": 1.0, "path": [identity], "edges": []} for identity in api_seeds})
    frontier = dict(reached)
    clipped = False
    for _ in range(hops):
        next_frontier = {}
        for identity, visit in frontier.items():
            rows = reader.conn.execute("SELECT * FROM edges WHERE src=? OR dst=?", (identity,identity)).fetchall()
            rows = sorted(rows,key=lambda r:(-RELATIONS.get(r["relation"],0),r["src"],r["dst"]))
            clipped |= len(rows)>max_neighbors
            for row in rows[:max_neighbors]:
                other = row["dst"] if row["src"]==identity else row["src"]
                node = reader.node(other)
                if other in visit["path"] or (node["kind"]=="experience" and other not in candidates): continue
                degree = reader.conn.execute("SELECT count(*) FROM edges WHERE src=? OR dst=?",(other,other)).fetchone()[0]
                # Downweight umbrella nodes so a shared large module is not a shortcut to every task.
                hub = 1/math.sqrt(max(1,degree)) if node["kind"]!="experience" else 1.0
                strength = visit["strength"]*RELATIONS.get(row["relation"],0)*0.75*hub
                if strength <= 0:continue
                if other not in reached or strength>reached[other]["strength"]:
                    step={**dict(row),"evidence":json.loads(row["evidence"])}
                    value={"strength":strength,"path":[*visit["path"],other],"edges":[*visit["edges"],step]}
                    reached[other]=value;next_frontier[other]=value
        frontier=dict(sorted(next_frontier.items(),key=lambda item:(-item[1]["strength"],item[0]))[:seed_k*max_neighbors])
    ranked=[]
    for identity, visit in reached.items():
        if identity not in candidates:continue
        item=candidates[identity]
        bonus=0.0 if identity in seeds else graph_weight*visit["strength"]
        ranked.append((item["semantic_score"]+bonus,identity,bonus))
    ranked.sort(key=lambda item:(-item[0],candidates[item[1]]["path_id"]))
    hits=[];paths={}
    for score,identity,bonus in ranked[:experience_k]:
        item=candidates[identity]
        from .document_refresh import experience_record
        hit=_bounded_hit(item["path_id"],experience_record(reader.node(identity)),score=score)
        hit.update(vector_score=round(item["semantic_score"],6),graph_bonus=round(bonus,6),distance=round(item["distance"],6))
        if managed:
            group = groups[item["path_id"]]
            hit["management"] = {key: group[key] for key in
                ("members", "conditions", "matched_conditions", "unknown_conditions")}
            hit["management"]["state"] = "active"
        hits.append(hit)
        visit=reached[identity]
        paths[item["path_id"]]={"node_ids":visit["path"],"edges":visit["edges"]}
    references=[]
    for identity,visit in sorted(reached.items(),key=lambda item:(-item[1]["strength"],item[0])):
        node=reader.node(identity)
        if node["kind"] in {"api","type","document"}:
            references.append({"id":identity,"kind":node["kind"],"title":node["title"],"source":node["source"],
                               "source_sha256":node["source_sha256"],"excerpt":excerpt(node["body"],900)})
        if len(references)>=max_reference_nodes:break
    if max_reference_nodes==0:references=[]
    result={"method":reader.manifest["method"],"snapshot_sha256":reader.manifest["snapshot_sha256"],
            "shared_vector_content_sha256":vector.get("database_content_sha256"),
            "seed_path_ids":[candidates[s]["path_id"] for s in seeds],"seed_k":seed_k,"experience_k":experience_k,
            "hops":hops,"graph_weight":graph_weight,"candidate_count":len(candidates),"graph_reached_experiences":len(ranked),
            "hits":hits,"graph_paths":paths,"references":references,"truncated":clipped or any(h["truncated"] for h in hits),
            "embedding_api_calls":vector["embedding_api_calls"],"vector_query_count":vector["vector_query_count"],
            "embedding_elapsed_ms":vector["embedding_elapsed_ms"],"embedding_usage":vector["usage"],
            "embedding_usage_status":vector["usage_status"],"query_vector_sha256":vector.get("query_vector_sha256"),
            "query_engine_sha256":file_hash(Path(__file__))}
    if managed:
        from collections import Counter
        warnings = []
        for hit in hits:
            identity = node_id("experience", hit["path_id"])
            for edge in reader.conn.execute("SELECT * FROM edges WHERE (src=? OR dst=?) AND relation='CONFLICTS_WITH'", (identity, identity)):
                other = reader.node(edge["dst"] if edge["src"] == identity else edge["src"])
                if excluded.get(other["payload"]["path_id"]) == "current_task_source":
                    continue
                warnings.append({"path_id": hit["path_id"], "conflicting_path_id": other["payload"]["path_id"],
                                 "conditions": other["payload"].get("management", {}).get("conditions", {}),
                                 "evidence": excerpt(canonical(json.loads(edge["evidence"])), 1200)})
        result["management"] = {"query_conditions": query_conditions or {},
            "excluded": dict(list(sorted(excluded.items()))[:20]), "excluded_count": len(excluded),
            "excluded_counts": dict(Counter(excluded.values())),
            "unknown_conditions_are_not_verified_matches": True, "conflicts": warnings,
            "api_seed_ids": api_seeds, "revision": reader.manifest["management"]["revision"]}
        result["management_engine_sha256"] = file_hash(Path(__file__).with_name("experience_management.py"))
        result["truncated"] |= len(excluded) > 20
        while len(canonical(result).encode()) > max_bytes and result["management"]["conflicts"]:
            result["management"]["conflicts"].pop(); result["truncated"] = True
        while len(canonical(result).encode()) > max_bytes and result["management"]["excluded"]:
            result["management"]["excluded"].popitem(); result["truncated"] = True
    while len(canonical(result).encode())>max_bytes and result["references"]:
        result["references"].pop();result["truncated"]=True
    while len(canonical(result).encode())>max_bytes and result["hits"]:
        dropped=result["hits"].pop();result["graph_paths"].pop(dropped["path_id"],None);result["truncated"]=True
    if len(canonical(result).encode())>max_bytes:raise GraphError("Graph retrieval metadata exceeds prompt budget")
    return result
