"""Local, source-grounded graph storage and bounded graph retrieval.

No model, embedding endpoint, controller or external graph server is used here.
Published snapshots are read-only and every file is hash-verified on open.
"""
from __future__ import annotations

from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import re
import shutil
import sqlite3
import tempfile

# Persisted graph-format identifiers are retained for existing snapshots.
METHOD = "m7-graph-v1"
VECTOR_METHOD = "m7-graph-vector-v2"
MANAGED_METHOD = "m7-managed-graph-v3"
SUPPORTED_METHODS = frozenset((METHOD, VECTOR_METHOD, MANAGED_METHOD))
SCHEMA = 1
DATABASE = "graph.sqlite3"


class GraphError(ValueError):
    pass


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def safe_path(root, relative):
    if Path(root).is_symlink():
        raise GraphError("Graph roots cannot be symbolic links")
    root = Path(root).resolve()
    relative = Path(relative)
    if relative.is_absolute() or ".." in relative.parts:
        raise GraphError("Graph file must use a contained relative path")
    path = root / relative
    if any(p.is_symlink() for p in (path, *path.parents) if p != root.parent):
        raise GraphError("Graph files cannot use symbolic links")
    if not path.resolve().is_relative_to(root):
        raise GraphError("Graph path escapes its root")
    return path


# Explicit bilingual query expansion, not learned semantic relations.
QUERY_TERMS = {
    "点位": "StartPos position", "定位": "StartPos position", "绝对": "absolute",
    "相对": "relative", "梯形": "trapezoidal", "S曲线": "s curve jerk",
    "直线": "linear", "圆弧": "circular", "整圆": "circle", "螺旋": "helical",
    "插补": "interpolation intpl", "前瞻": "lookahead look ahead",
    "连续": "continuous", "路径": "path", "三维": "3D", "二维": "2D",
    "缓冲": "buffer", "触发": "trigger", "事件": "event", "输入": "input",
    "输出": "output", "停止": "stop", "等待": "wait", "旋转": "rotation",
    "电子凸轮": "ecam cam", "速度": "velocity", "加速度": "acceleration",
    "减速度": "deceleration", "转矩": "torque", "实际位置": "actual position actualPos",
    "指令位置": "command position posCmd", "日志": "log logging", "回零": "homing home",
    "同步": "sync", "样条": "spline", "错误": "error", "编译": "compile build",
}
STOP_WORDS = frozenset("the a an and or to of in for with is be this that use using program wmx3 wmx3api int unsigned const void return api function axis motion".split())


def tokens(value, *, expand=False):
    if expand:
        value += " " + " ".join(english for chinese, english in QUERY_TERMS.items() if chinese.lower() in value.lower())
    # Preserve complete API identifiers as well as their component words.
    words = re.findall(r"[A-Za-z_][A-Za-z_0-9]*", value)
    output = [w.lower() for w in words]
    for word in words:
        parts = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", word)
        parts = re.sub(r"([A-Z])([A-Z][a-z])", r"\1 \2", parts)
        output.extend(p.lower() for p in re.split(r"[\s_]+", parts) if p)
    for run in re.findall(r"[\u3400-\u9fff]+", value):
        output.extend(run[i:i+2] for i in range(len(run)-1))
    return [w for w in output if len(w) > 1 and w not in STOP_WORDS]


def node_id(kind, key):
    return kind + ":" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:24]


def connect(path, *, readonly=False):
    if readonly:
        conn = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    else:
        conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def get_meta(conn, key, default=None):
    row = conn.execute("SELECT value FROM metadata WHERE key=?", (key,)).fetchone()
    return json.loads(row[0]) if row else default


def set_meta(conn, key, value):
    conn.execute("INSERT OR REPLACE INTO metadata VALUES (?, ?)", (key, canonical(value)))


def create_database(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    conn = connect(folder / DATABASE)
    conn.executescript("""
        CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE nodes(id TEXT PRIMARY KEY, kind TEXT NOT NULL, title TEXT NOT NULL,
                           body TEXT NOT NULL, source TEXT NOT NULL, source_sha256 TEXT NOT NULL,
                           payload TEXT NOT NULL);
        CREATE TABLE edges(src TEXT REFERENCES nodes(id), dst TEXT REFERENCES nodes(id),
                           relation TEXT NOT NULL, evidence TEXT NOT NULL,
                           PRIMARY KEY(src,dst,relation));
        CREATE INDEX edges_destination ON edges(dst);
        CREATE TABLE aliases(alias TEXT NOT NULL, node_id TEXT REFERENCES nodes(id),
                             PRIMARY KEY(alias,node_id));
        CREATE VIRTUAL TABLE search USING fts5(node_id UNINDEXED, title, body,
                                             tokenize='unicode61');
    """)
    set_meta(conn, "method", METHOD)
    set_meta(conn, "schema_version", SCHEMA)
    set_meta(conn, "state", "mutable")
    set_meta(conn, "bundles", [])
    set_meta(conn, "training_tasks", [])
    return conn


def add_node(conn, kind, key, title, body="", *, source="", source_sha256="", payload=None, aliases=()):
    identity = node_id(kind, key)
    if conn.execute("SELECT 1 FROM nodes WHERE id=?", (identity,)).fetchone():
        return identity
    conn.execute("INSERT INTO nodes VALUES (?,?,?,?,?,?,?)",
                 (identity, kind, title, body, source, source_sha256, canonical(payload or {})))
    conn.execute("INSERT INTO search VALUES (?,?,?)", (identity, " ".join(tokens(title)), " ".join(tokens(body))))
    for alias in {title, *aliases}:
        if alias:
            conn.execute("INSERT OR IGNORE INTO aliases VALUES (?,?)", (alias, identity))
    return identity


def add_edge(conn, src, dst, relation, evidence):
    if src != dst:
        conn.execute("INSERT OR IGNORE INTO edges VALUES (?,?,?,?)", (src, dst, relation, canonical(evidence)))


def counts(conn):
    return {
        "nodes": dict(conn.execute("SELECT kind,count(*) FROM nodes GROUP BY kind")),
        "edges": dict(conn.execute("SELECT relation,count(*) FROM edges GROUP BY relation")),
    }


@contextmanager
def mutable_graph(folder):
    folder = Path(folder)
    if (folder / "manifest.json").exists():
        raise GraphError("Frozen graph: fork to a new working directory before adding experience")
    database = safe_path(folder, DATABASE)
    if not database.is_file():
        raise GraphError("Working graph database is missing")
    conn = connect(database)
    try:
        if get_meta(conn, "method") not in SUPPORTED_METHODS or get_meta(conn, "state") != "mutable":
            raise GraphError("Not a mutable M4 graph")
        with conn:
            yield conn
    finally:
        conn.close()


def validate_snapshot(folder):
    folder = Path(folder)
    manifest = json.loads(safe_path(folder, "manifest.json").read_text(encoding="utf-8"))
    identity = dict(manifest)
    expected = identity.pop("snapshot_sha256", None)
    if (manifest.get("method") not in SUPPORTED_METHODS or manifest.get("schema_version") != SCHEMA
            or manifest.get("state") != "frozen" or digest(identity) != expected):
        raise GraphError("Invalid graph snapshot identity")
    if DATABASE not in manifest.get("files", {}):
        raise GraphError("Snapshot does not declare its graph database")
    for relative, sha in manifest["files"].items():
        if file_hash(safe_path(folder, relative)) != sha:
            raise GraphError("Graph snapshot file hash mismatch: " + relative)
    return manifest


class GraphReader:
    def __init__(self, folder, *, expected_sha256=None):
        self.folder = Path(folder)
        self.manifest = validate_snapshot(folder)
        if expected_sha256 and self.manifest["snapshot_sha256"] != expected_sha256:
            raise GraphError("Graph snapshot changed during evaluation; start a new run")
        self.conn = connect(self.folder / DATABASE, readonly=True)
        if (get_meta(self.conn, "state") != "frozen"
                or get_meta(self.conn, "method") != self.manifest["method"]):
            self.close()
            raise GraphError("Graph database is not a frozen M4 snapshot")

    def close(self):
        self.conn.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    def validate_documents(self, doc_root):
        for relative, sha in self.manifest["document_files"].items():
            if file_hash(safe_path(doc_root, relative)) != sha:
                raise GraphError("Documentation changed since graph build: " + relative)

    def node(self, identity):
        row = self.conn.execute("SELECT * FROM nodes WHERE id=?", (identity,)).fetchone()
        if row is None:
            raise GraphError("Unknown graph node: " + identity)
        value = dict(row)
        value["payload"] = json.loads(value["payload"])
        return value


def freeze_graph(source, output):
    """Publish a new verified snapshot; never alter the working graph."""
    source, output = Path(source), Path(output)
    if output.exists():
        raise GraphError("Snapshot output already exists")
    # Check before copying to avoid treating a frozen graph as a mutable source.
    with mutable_graph(source):
        pass
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".m4-freeze-", dir=output.parent))
    try:
        shutil.copy2(source / DATABASE, staging / DATABASE)
        for name in ("evidence", "learned"):
            if (source / name).exists():
                shutil.copytree(source / name, staging / name, symlinks=True)
        conn = connect(staging / DATABASE)
        with conn:
            set_meta(conn, "state", "frozen")
        conn.execute("VACUUM")
        train = get_meta(conn, "training_tasks", [])
        train_ids = get_meta(conn, "train_task_ids")
        complete_train = bool(train_ids) and sorted(t["task_id"] for t in train) == train_ids
        manifest = {
            "schema_version": SCHEMA, "method": get_meta(conn, "method"), "state": "frozen",
            "document_files": get_meta(conn, "document_files"),
            "corpus_sha256": get_meta(conn, "corpus_sha256"),
            "split_sha256": get_meta(conn, "split_sha256"),
            "train_task_ids": train_ids,
            "training_tasks": train, "complete_train": complete_train,
            "conditions_sha256": get_meta(conn, "conditions_sha256"),
            "bundles": get_meta(conn, "bundles", []), "counts": counts(conn),
            "builder_sources": get_meta(conn, "builder_sources"),
            "truth_boundary": "Edges report source text or observed execution; none certifies task correctness.",
        }
        if get_meta(conn, "method") in {VECTOR_METHOD, MANAGED_METHOD}:
            manifest["shared_distillation"] = get_meta(conn, "shared_distillation")
        if get_meta(conn, "method") == MANAGED_METHOD:
            manifest["management"] = get_meta(conn, "management")
        if get_meta(conn, "online") is not None:
            manifest["online"] = get_meta(conn, "online")
        if get_meta(conn, "documentation_refresh") is not None:
            manifest["documentation_refresh"] = get_meta(conn, "documentation_refresh")
        conn.close()
        manifest["files"] = {str(p.relative_to(staging)): file_hash(safe_path(staging, p.relative_to(staging)))
                             for p in sorted(staging.rglob("*")) if p.is_file()}
        manifest["snapshot_sha256"] = digest(manifest)
        write_json(staging / "manifest.json", manifest)
        validate_snapshot(staging)
        staging.rename(output)
        return manifest
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def fork_graph(source, output):
    validate_snapshot(source)
    output = Path(output)
    if output.exists():
        raise GraphError("Working output already exists")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, output)
    (output / "manifest.json").unlink()
    conn = connect(output / DATABASE)
    with conn:
        set_meta(conn, "state", "mutable")
    conn.close()


RELATION_PRIORITY = {"DESCRIBES": 1.0, "USES_API": 0.95, "RETRIEVED_DOCUMENT": 0.95,
                     "USES_TYPE": 0.85, "MENTIONS": 0.7, "FOLLOWED_BY": 0.75,
                     "HAS_EVIDENCE": 0.6, "EXPERIENCE_OF": 0.4, "IN_TOPIC": 0.35,
                     "MEMBER_OF": 0.2}


def excerpt(value, max_bytes):
    raw = value.encode("utf-8")
    return {"text": raw[:max_bytes].decode("utf-8", errors="ignore"), "truncated": len(raw) > max_bytes,
            "original_bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def code_context(code):
    """Spend context on actual task logic rather than the shared template header."""
    from experiment.M4.implementation.mccoder.src.task_code import extract_task_sections
    program_sha256 = hashlib.sha256(code.encode("utf-8")).hexdigest()
    try:
        sections = extract_task_sections(code)
    except ValueError:
        raw = code.encode("utf-8")
        shown = raw if len(raw) <= 6500 else raw[:2500] + b"\n[... omitted ...]\n" + raw[-3900:]
        return {"representation": "program_head_and_tail", "program_sha256": program_sha256,
                "text": shown.decode("utf-8", errors="ignore"), "original_bytes": len(raw),
                "truncated": len(raw) > 6500}
    budgets = {"TASK_INCLUDES": 500, "TASK_METADATA": 800, "TASK_MEMBERS": 1800, "TASK_BODY": 4000}
    values = {name: excerpt(text, budgets[name]) for name, text in sections.items()}
    return {"representation": "exact_task_sections", "program_sha256": program_sha256,
            "sections": values, "truncated": any(value["truncated"] for value in values.values())}


def query_graph(reader, query, *, task_id=None, content="docs_and_experience", hops=2,
                seed_k=8, max_nodes=16, experience_k=2, max_neighbors=32, max_bytes=28000):
    """FTS/identifier seeds followed by bounded, source-labelled graph traversal."""
    if content not in {"docs_only", "docs_and_experience"}:
        raise GraphError("Invalid graph content selection")
    limits = {"hops": (hops, 0, 2), "seed_k": (seed_k, 1, 30), "max_nodes": (max_nodes, 1, 80),
              "experience_k": (experience_k, 0, 10), "max_neighbors": (max_neighbors, 1, 100),
              "max_bytes": (max_bytes, 2000, 100000)}
    for name, (value, low, high) in limits.items():
        if type(value) is not int or not low <= value <= high:
            raise GraphError(f"Invalid query bound: {name}")
    terms = list(dict.fromkeys(tokens(query, expand=True)))[:64]
    seeds = []
    # Qualified symbols are exact. Ambiguous short aliases are deliberately not resolved.
    expanded = query + " " + " ".join(english for chinese, english in QUERY_TERMS.items() if chinese.lower() in query.lower())
    symbols = re.findall(r"[A-Za-z_]\w*(?:::[A-Za-z_]\w*)*", expanded)
    ambiguous_aliases = {}
    for symbol in symbols:
        if "::" not in symbol and not any(c.isupper() for c in symbol):
            continue
        rows = reader.conn.execute("SELECT node_id FROM aliases JOIN nodes ON nodes.id=aliases.node_id WHERE alias=? AND kind IN ('api','type','module') ORDER BY node_id", (symbol,)).fetchall()
        if len(rows) == 1:
            seeds.append((rows[0][0], 3.0))
        elif 1 < len(rows) <= seed_k and ("::" in symbol or any(c.isupper() for c in symbol)):
            # A search can return every candidate owner without asserting which one is meant.
            ambiguous_aliases[symbol] = [row[0] for row in rows]
            seeds.extend((row[0], 2.5) for row in rows)
    if terms:
        expression = " OR ".join('"' + term.replace('"', '""') + '"' for term in terms)
        rows = reader.conn.execute("SELECT node_id,bm25(search,0,6,1) AS rank FROM search WHERE search MATCH ? ORDER BY rank,node_id LIMIT ?",
                                   (expression, seed_k * 6)).fetchall()
        seeds.extend((row[0], 1.0 / (1 + i / 5)) for i, row in enumerate(rows))

    def eligible(identity):
        node = reader.node(identity)
        if node["kind"] in {"experience", "task", "evidence"}:
            if content == "docs_only" or node["payload"].get("task_id") == task_id:
                return False
            # Avoid same-instruction duplicates when using this as a direct local query.
            if node["payload"].get("instruction_sha256") == hashlib.sha256(query.encode()).hexdigest():
                return False
        return True

    best = {}
    for identity, score in seeds:
        if identity not in best and eligible(identity):
            best[identity] = (score, [identity], [])
        if len(best) >= seed_k:
            break
    seed_ids = list(best)
    frontier = dict(best)
    traversal_truncated = False
    for _ in range(hops):
        next_frontier = {}
        for identity, (score, path, path_edges) in frontier.items():
            rows = reader.conn.execute("SELECT * FROM edges WHERE src=? OR dst=? ORDER BY relation,src,dst", (identity, identity)).fetchall()
            rows = sorted(rows, key=lambda row: (-RELATION_PRIORITY.get(row["relation"], 0.1), row["src"], row["dst"]))
            traversal_truncated |= len(rows) > max_neighbors
            for row in rows[:max_neighbors]:
                neighbor = row["dst"] if row["src"] == identity else row["src"]
                if neighbor in path or not eligible(neighbor):
                    continue
                factor = RELATION_PRIORITY.get(row["relation"], 0.1)
                candidate = score * factor * 0.75
                if neighbor not in best or candidate > best[neighbor][0]:
                    best[neighbor] = (candidate, [*path, neighbor], [*path_edges, {**dict(row), "evidence": json.loads(row["evidence"])}])
                    next_frontier[neighbor] = best[neighbor]
        # Limit exploration as well as the final prompt size.
        frontier = {k: next_frontier[k] for k in sorted(next_frontier, key=lambda k: (-next_frontier[k][0], k))[:seed_k * max_neighbors]}

    def priority(identity):
        kind = reader.node(identity)["kind"]
        # Evidence and umbrella topics are still reachable, but do not displace direct API/doc context.
        factor = {"experience": 0.85, "document": 1.25, "api": 1.0, "type": 0.9,
                  "sample": 0.8, "module": 0.3, "topic": 0.4, "task": 0.2, "evidence": 0.1}.get(kind, 0.5)
        return (-best[identity][0] * factor, identity)

    selected = []
    experiences = 0
    ranked = sorted(best, key=priority)
    # Reserve room for a direct API/document anchor and the best experience
    # candidates. A large number of lexical document seeds must not crowd every
    # graph-reached experience out of the context budget.
    anchors = []
    for kind in ("api", "document"):
        match = next((identity for identity in ranked if reader.node(identity)["kind"] == kind), None)
        if match:
            anchors.append(match)
    experience_candidates = [identity for identity in ranked if reader.node(identity)["kind"] == "experience"]
    ordered = list(dict.fromkeys([*anchors, *experience_candidates[:experience_k], *ranked]))
    for identity in ordered:
        node = reader.node(identity)
        if node["kind"] == "experience":
            if experiences >= experience_k:
                continue
            experiences += 1
        score, path, path_edges = best[identity]
        payload = dict(node["payload"])
        # Full source stays in the graph/evidence. Every prompt excerpt declares its limit.
        if "code" in payload:
            payload["code"] = code_context(payload["code"])
        if "feedback" in payload:
            payload["feedback"] = excerpt(canonical(payload["feedback"]), 2500)
        selected.append({"id": identity, "kind": node["kind"], "title": node["title"],
                         "source": node["source"], "source_sha256": node["source_sha256"],
                         "body": excerpt(node["body"], 1200 if node["kind"] == "experience" else 2400), "payload": payload,
                         "score": round(score, 6), "path": path, "path_edges": path_edges})
        if len(selected) >= max_nodes:
            break
    result = {"method": METHOD, "snapshot_sha256": reader.manifest["snapshot_sha256"],
              "query_engine_sha256": file_hash(Path(__file__)),
              "corpus_sha256": reader.manifest["corpus_sha256"], "content": content,
              "complete_train": reader.manifest["complete_train"], "seed_ids": seed_ids,
              "ambiguous_query_aliases": ambiguous_aliases,
              "query_terms": terms, "hops": hops, "nodes": selected,
              "eligible_experience_count": len(experience_candidates),
              "candidate_count": len(best), "truncated": traversal_truncated or len(selected) < len(best)}
    result["truncated"] |= any(n["body"]["truncated"] or any(
        isinstance(n["payload"].get(field), dict) and n["payload"][field].get("truncated", False)
        for field in ("code", "feedback")) for n in selected)
    while len(canonical(result).encode("utf-8")) > max_bytes and result["nodes"]:
        result["nodes"].pop()
        result["truncated"] = True
    if len(canonical(result).encode("utf-8")) > max_bytes:
        raise GraphError("Query metadata exceeds the declared context budget")
    return result
