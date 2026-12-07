"""Deterministic documentation graph and incremental M2 training evidence import."""
from __future__ import annotations

from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile

from .graph_memory import (METHOD, GraphError, add_edge, add_node, canonical, counts, create_database,
                           digest, file_hash, get_meta, mutable_graph, safe_path, set_meta)

DOC_PATHS = ("wmx3_kb/grep_docs/api", "wmx3_kb/grep_docs/guide",
             "SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt")


def sha_text(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def field(text, name):
    match = re.search(r"^" + re.escape(name) + r":\s*(.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def read_partition(path):
    path = Path(path).resolve()
    split = json.loads(path.read_text(encoding="utf-8"))
    train, test = split.get("train_task_ids"), split.get("test_task_ids")
    if (split.get("schema_version") != 1 or not train or not isinstance(test, list)
            or any(type(i) is not int or i < 1 for i in [*train, *test])
            or len(set([*train, *test])) != len(train) + len(test)):
        raise GraphError("Use a disjoint unified train/test split manifest")
    # Read solver-facing training tasks only. No reference code, logs or test answers.
    instructions = {}
    for number in train:
        task_path = safe_path(path.parent, f"{number}_Task.json")
        task = json.loads(task_path.read_text(encoding="utf-8"))
        if task.get("TaskId") != number or not isinstance(task.get("Instruction"), str):
            raise GraphError("Invalid training task identity")
        instructions[str(number)] = {"instruction_sha256": sha_text(task["Instruction"]),
                                     "task_json_sha256": file_hash(task_path)}
    return split, instructions


def alias_index(conn):
    index = defaultdict(set)
    for row in conn.execute("SELECT alias,node_id FROM aliases JOIN nodes ON nodes.id=aliases.node_id WHERE kind IN ('api','type','module')"):
        index[row["alias"]].add(row["node_id"])
    return index


def resolve_references(text, index):
    """Only exact qualified symbols or unique short names; no guessed API owners."""
    found = {}
    for symbol in set(re.findall(r"[A-Za-z_]\w*(?:::[A-Za-z_]\w*)*", text)):
        candidates = index.get(symbol, set()) or index.get("wmx3Api::" + symbol, set())
        if len(candidates) == 1:
            found[next(iter(candidates))] = symbol
    return found


def build_documents(doc_root, split_manifest, output):
    """Atomically create a mutable graph from the exact M2 native document corpus."""
    doc_root, output = Path(doc_root).resolve(), Path(output).absolute()
    if output.exists():
        raise GraphError("Graph output already exists")
    if split_manifest is None:
        split, instructions, split_sha = {"train_task_ids": []}, {}, None
    else:
        split, instructions = read_partition(split_manifest)
        split_sha = file_hash(split_manifest)
    files = []
    for relative in DOC_PATHS:
        path = safe_path(doc_root, relative)
        files.extend(sorted(path.rglob("*.md")) if path.is_dir() else [path])
    if not files:
        raise GraphError("Documentation corpus is empty")
    docs = {str(path.relative_to(doc_root)): path.read_text(encoding="utf-8") for path in files}
    hashes = {str(path.relative_to(doc_root)): file_hash(path) for path in files}
    output.parent.mkdir(parents=True, exist_ok=True)
    stage_parent = Path(tempfile.mkdtemp(prefix=".m4-build-", dir=output.parent))
    stage = stage_parent / "graph"
    conn = create_database(stage)
    try:
        with conn:
            for key, value in {"document_files": hashes, "corpus_sha256": digest(hashes),
                               "split_sha256": split_sha,
                               "train_task_ids": sorted(split["train_task_ids"]),
                               "train_instructions": instructions,
                               "builder_sources": {p.name: file_hash(p) for p in
                                   (Path(__file__), Path(__file__).with_name("graph_memory.py"))}}.items():
                set_meta(conn, key, value)
            symbols, document_nodes = {}, {}
            # First establish symbol identity, then resolve cross-document references.
            for relative, text in docs.items():
                if not relative.endswith(".md"):
                    continue
                title = text.splitlines()[0].removeprefix("# ").strip()
                doc_id = add_node(conn, "document", relative, title, text,
                                  source=relative, source_sha256=hashes[relative])
                document_nodes[relative] = doc_id
                if relative.startswith(DOC_PATHS[0] + "/") and field(text, "Kind") != "migration entry":
                    kind = "api" if field(text, "Kind") == "method family" else "type"
                    symbol = add_node(conn, kind, title, title,
                                      source=relative, source_sha256=hashes[relative],
                                      payload={"owner": field(text, "Owner"), "kind": field(text, "Kind")},
                                      aliases=(title.rsplit("::", 1)[-1],))
                    symbols[title] = symbol
                    add_edge(conn, doc_id, symbol, "DESCRIBES", {"source": relative, "field": "heading/Kind"})
            for relative, doc_id in document_nodes.items():
                text = docs[relative]
                if relative.startswith(DOC_PATHS[0] + "/"):
                    title = text.splitlines()[0].removeprefix("# ").strip()
                    if title not in symbols:
                        continue
                    owner = field(text, "Owner")
                    if owner:
                        parent = symbols.get(owner)
                        if parent is None:
                            parent = add_node(conn, "module", owner, owner, source=relative,
                                              source_sha256=hashes[relative], aliases=(owner.rsplit("::", 1)[-1],))
                            symbols[owner] = parent
                        add_edge(conn, symbols[title], parent, "MEMBER_OF", {"source": relative, "field": "Owner"})
                else:
                    toc = field(text, "TOC")
                    previous = None
                    parts = [p.strip() for p in toc.split(">") if p.strip()]
                    for depth in range(len(parts)):
                        key = " > ".join(parts[:depth+1])
                        topic = add_node(conn, "topic", key, key, source=relative, source_sha256=hashes[relative])
                        if previous:
                            add_edge(conn, topic, previous, "IN_TOPIC", {"source": relative, "field": "TOC"})
                        previous = topic
                    if previous:
                        add_edge(conn, doc_id, previous, "IN_TOPIC", {"source": relative, "field": "TOC"})
            index = alias_index(conn)
            for relative, doc_id in document_nodes.items():
                text = docs[relative]
                described = {r[0] for r in conn.execute("SELECT dst FROM edges WHERE src=? AND relation='DESCRIBES'", (doc_id,))}
                for target, symbol in resolve_references(text, index).items():
                    if target not in described:
                        add_edge(conn, doc_id, target, "MENTIONS", {"source": relative, "symbol": symbol})
                signatures = re.split(r"^## ", text.split("## Signatures", 1)[-1], maxsplit=1, flags=re.M)[0] if "## Signatures" in text else ""
                for target, symbol in resolve_references(signatures, index).items():
                    if conn.execute("SELECT kind FROM nodes WHERE id=?", (target,)).fetchone()[0] == "type":
                        for origin in described:
                            add_edge(conn, origin, target, "USES_TYPE", {"source": relative, "symbol": symbol, "section": "Signatures"})
            sample_path = DOC_PATHS[2]
            sample_text = docs[sample_path]
            # Native sample separators are comments containing two backticks.
            start = 0
            for end in [m.start() for m in re.finditer(r"^\s*//\s*``\s*$", sample_text, re.M)] + [len(sample_text)]:
                body = sample_text[start:end].strip()
                line = sample_text.count("\n", 0, start) + 1
                if (body and not re.fullmatch(r"//\s*``", body) and
                        "// SDK 3.7 project revision. This legacy snippet is superseded." not in body):
                    key = f"{sample_path}#L{line}"
                    first = next((s.strip("/ ") for s in body.splitlines() if s.strip() and "``" not in s), "SDK sample")
                    sample = add_node(conn, "sample", key, f"SDK sample at L{line}: {first[:100]}", body,
                                      source=key, source_sha256=hashes[sample_path],
                                      payload={"source_kind": "provided_sdk_sample", "line_start": line})
                    for target, symbol in resolve_references(body, index).items():
                        add_edge(conn, sample, target, "MENTIONS", {"source": key, "symbol": symbol})
                start = end
            result = counts(conn)
        conn.close()
        stage.rename(output)
        return result
    finally:
        conn.close()
        shutil.rmtree(stage_parent)


def ingest_bundle(graph, bundle):
    """Append verified *training* observations transactionally; frozen graphs reject writes."""
    from experiment.M4.implementation.mccoder.base_m2.training_trajectories import load_bundle
    from experiment.M4.implementation.mccoder.base_m2.m2_experiment import _tool_result
    from experiment.M4.implementation.mccoder.src.import_retrieval_routes import index_session, _result_locations

    manifest, tasks = load_bundle(bundle)
    if not tasks:
        raise GraphError("Training bundle is empty")
    bundle_sha = manifest["bundle_sha256"]
    graph = Path(graph)
    staged_evidence = None
    published_evidence = None
    try:
        with mutable_graph(graph) as conn:
            if get_meta(conn, "method") != METHOD:
                raise GraphError("Raw attempt import is only for the archived v1 prototype; use distilled M4 experience for active M4")
            training = get_meta(conn, "training_tasks", [])
            old_ids = {row["task_id"] for row in training}
            expected = get_meta(conn, "train_instructions")
            for task in tasks:
                identity = expected.get(str(task["task_id"]))
                if identity is None:
                    raise GraphError("Test/outside-partition task cannot be ingested")
                if task["task_id"] in old_ids:
                    raise GraphError("Training task already imported; keep alternative runs in a separate graph")
                if sha_text(task["instruction"]) != identity["instruction_sha256"]:
                    raise GraphError("Training instruction differs from the graph's dataset version")
            previous_conditions = get_meta(conn, "conditions_sha256")
            if previous_conditions and previous_conditions != manifest["conditions_sha256"]:
                raise GraphError("Cannot mix M2 collection conditions in one graph")
            evidence_root = graph / "evidence"
            evidence_root.mkdir(exist_ok=True)
            staged_evidence = Path(tempfile.mkdtemp(prefix=".incoming-", dir=evidence_root))
            for item in [{"path": "manifest.json"}, *manifest["tasks"]]:
                relative = item["path"]
                destination = staged_evidence / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(safe_path(bundle, relative), destination)
            copied_manifest, copied_tasks = load_bundle(staged_evidence)
            if copied_manifest != manifest or copied_tasks != tasks:
                raise GraphError("Training evidence changed while being copied")
            index = alias_index(conn)
            docs_by_path = {r["source"]: r["id"] for r in conn.execute("SELECT id,source FROM nodes WHERE kind='document'")}
            for task, item in zip(tasks, manifest["tasks"]):
                number = task["task_id"]
                source = f"evidence/{bundle_sha}/{item['path']}"
                common = {"task_id": number, "instruction_sha256": sha_text(task["instruction"]),
                          "bundle_sha256": bundle_sha, "source_run": task["sessions"][0]["source_run"],
                          "correctness": "unverified", "partition": "train"}
                task_node = add_node(conn, "task", f"{bundle_sha}:{number}", f"Training task {number}", task["instruction"],
                                     source=source, source_sha256=item["sha256"], payload=common)
                evidence_node = add_node(conn, "evidence", source, f"Verified M2 evidence for task {number}",
                                         source=source, source_sha256=item["sha256"], payload=common)
                session = task["sessions"][0]["records"]
                calls, _, results = index_session(session)
                succeeded = {value[0] for event in session if (value := _tool_result(event)) is not None and value[1]}
                retrieved = []
                for call in calls.values():
                    result = results.get(call["call_id"])
                    if call["tool"] in {"read", "grep", "vector_search"} and call["call_id"] in succeeded and result:
                        for location in _result_locations(call["tool"], call["arguments"], result["text"]):
                            path = location["read_path"]
                            if path in docs_by_path:
                                retrieved.append((docs_by_path[path], {"source": source, "tool": call["tool"],
                                                 "event_id": call["event_id"], "location": location,
                                                 "scope": "observed_in_same_session; not a causal claim"}))
                previous = None
                attempts = task["attempts"] or [None]
                for ordinal, attempt in enumerate(attempts):
                    outcome = "no_submission" if attempt is None else "execution_succeeded" if attempt.get("ok") else "execution_failed"
                    code = task["final_code"] if attempt is None else attempt["code"]
                    feedback = {k: v for k, v in (attempt or {}).items() if k != "code"}
                    payload = {**common, "attempt_index": ordinal if attempt is not None else None,
                               "outcome": outcome, "code": code, "code_sha256": sha_text(code),
                               "code_submitted": attempt is not None, "feedback": feedback,
                               "terminal_status": task["terminal_status"],
                               "truth_boundary": task["truth_boundary"]}
                    experience = add_node(conn, "experience", f"{bundle_sha}:{number}:{ordinal}",
                                          f"Task {number}, attempt {ordinal+1}: {outcome}",
                                          task["instruction"] + "\n" + canonical(feedback),
                                          source=source, source_sha256=item["sha256"], payload=payload)
                    add_edge(conn, experience, task_node, "EXPERIENCE_OF", {"source": source, "task_id": number})
                    add_edge(conn, experience, evidence_node, "HAS_EVIDENCE", {"source": source, "sha256": item["sha256"]})
                    for target, symbol in resolve_references(code, index).items():
                        add_edge(conn, experience, target, "USES_API", {"source": source, "code_sha256": sha_text(code), "symbol": symbol})
                    for target, provenance in retrieved:
                        add_edge(conn, experience, target, "RETRIEVED_DOCUMENT", provenance)
                    if previous:
                        add_edge(conn, previous, experience, "FOLLOWED_BY", {"source": source, "basis": "actual submission order"})
                    previous = experience
                training.append({"task_id": number, "instruction_sha256": common["instruction_sha256"],
                                 "bundle_sha256": bundle_sha, "evidence_sha256": item["sha256"]})
            set_meta(conn, "training_tasks", sorted(training, key=lambda row: row["task_id"]))
            set_meta(conn, "conditions_sha256", manifest["conditions_sha256"])
            set_meta(conn, "bundles", [*get_meta(conn, "bundles", []), {"bundle_sha256": bundle_sha,
                     "task_ids": manifest["task_order"], "complete_source_bundle": manifest["complete_train"]}])
            published_evidence = evidence_root / bundle_sha
            if published_evidence.exists():
                raise GraphError("Evidence bundle directory already exists")
            staged_evidence.rename(published_evidence)
            staged_evidence = None
            result = counts(conn)
        return result
    except Exception:
        if published_evidence is not None and published_evidence.exists():
            shutil.rmtree(published_evidence)
        raise
    finally:
        if staged_evidence is not None and staged_evidence.exists():
            shutil.rmtree(staged_evidence)
