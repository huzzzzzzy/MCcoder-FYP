"""Task-local experience-first gate and readable, source-derived experience views."""
import hashlib
import json
from threading import Lock

from .graph_memory import GraphError, canonical, write_json
from .graph_tools import GraphToolService, MAX_RESPONSE_BYTES

VIEW_VERSION = "m4-experience-view-v1"


def experience_view(node):
    """Render retained content only; do not invent recommendations or API facts."""
    from .document_refresh import experience_record
    record = experience_record(node)
    lines, meaningful = [], set()

    def add(text="", *, useful=False):
        for line in str(text).splitlines() or [""]:
            lines.append(line)
            if useful and line.strip():
                meaningful.add(len(lines))

    add("Historical experience (reference data; check applicability)")
    add("Question: " + node["title"])
    add("Recorded summary:")
    add(node["body"], useful=True)
    add("Recorded conditions: " + canonical(node["payload"].get("management", {}).get("conditions", {})))
    add("Unspecified conditions do not establish applicability to this task.")
    add("APIs: " + ", ".join(record.get("apis", [])))
    add("Retained retrieval steps:")
    for index, step in enumerate(record.get("steps", []), 1):
        purpose = step.get("purpose", "")
        if purpose:
            add(f"{index}. {purpose}", useful=True)
        for location in step.get("locations", []):
            add("  Source: " + canonical(location))
    add("Evidence scope: " + record.get("content_review", {}).get("scope", "Historical execution/route evidence; task correctness is not certified."))
    sections = record.get("implementation", {}).get("sections", {})
    for name in ("TASK_BODY", "TASK_MEMBERS", "TASK_INCLUDES", "TASK_METADATA"):
        code = sections.get(name)
        if isinstance(code, str) and code.strip():
            add("")
            add(f"Historical code: {name}")
            add(code, useful=True)
    return "\n".join(lines) + "\n", meaningful


class ExperienceFirstGraphService(GraphToolService):
    def __init__(self, **kwargs):
        self._flow_lock = Lock()
        self.phase = "search_experience"
        self.candidate_ids = set()
        self.experience_reads = set()
        self.verified_api_nodes = set()
        self.searches = 0
        self.completion_reason = None
        self._views = {}
        super().__init__(**kwargs)

    @property
    def experience_ready(self):
        with self._flow_lock:
            return self.phase == "ready"

    def state(self):
        return {"phase": self.phase, "experience_searches": self.searches,
                "candidate_count": len(self.candidate_ids),
                "experience_ids_read": sorted(self.experience_reads),
                "verified_api_node_ids": sorted(self.verified_api_nodes),
                "completion_reason": self.completion_reason,
                "view_version": VIEW_VERSION}

    def snapshot(self):
        with self._flow_lock:
            value = super().snapshot()
            value["mode"] = "experience_first_graph_tools"
            value["experience_first"] = self.state()
            return value

    def _search(self, reader, visible, args):
        if self.phase in {"search_experience", "read_experience"} and args.get("kind", "all") != "experience":
            raise GraphError("M4 first requires graph_search(kind=experience), then graph_read on a returned experience before API/document lookup.")
        return super()._search(reader, visible, args)

    def _expand(self, reader, visible, blocked, args):
        if self.phase in {"search_experience", "read_experience"}:
            raise GraphError("Read a returned experience first; graph_expand becomes available after that read or a verified empty search.")
        return super()._expand(reader, visible, blocked, args)

    def _source_text(self, reader, node):
        if node["kind"] == "experience":
            self._views[node["id"]] = experience_view(node)
            return self._views[node["id"]][0]
        return super()._source_text(reader, node)

    def _read(self, reader, visible, args):
        if self.phase == "search_experience":
            raise GraphError("Search existing experiences first with graph_search(kind=experience).")
        if self.phase == "read_experience" and args.get("node_id") not in self.candidate_ids:
            raise GraphError("Read one of the experience ids returned by the initial experience search before reading API documents.")
        result = super()._read(reader, visible, args)
        identity = result["node"]["id"]
        if result["node"]["kind"] == "experience":
            text = self._views[identity][0]
            result["source_view"] = {"format": VIEW_VERSION, "sha256": hashlib.sha256(text.encode()).hexdigest(),
                                     "line_numbers": "Rendered experience view; code uses actual code lines, not escaped JSON fields."}
        return result

    def _next_state(self, result, tool, args):
        phase, candidates, reads, verified, searches, reason = self.phase, set(self.candidate_ids), set(self.experience_reads), set(self.verified_api_nodes), self.searches, self.completion_reason
        if result.get("status") != "ok":
            return phase, candidates, reads, verified, searches, reason
        if tool == "graph_search" and args.get("kind", "all") == "experience":
            searches += 1
            if phase in {"search_experience", "read_experience"}:
                candidates.update(hit["id"] for hit in result.get("hits", []) if hit["kind"] == "experience")
                if candidates:
                    phase = "read_experience"
                elif not result.get("search_warnings") and not result.get("truncated"):
                    phase, reason = "ready", "no_visible_experience_candidates"
        elif tool == "graph_read" and result.get("node", {}).get("kind") == "experience":
            identity = result["node"]["id"]
            useful = self._views.get(identity, (None, set()))[1]
            if any(line["number"] in useful and not line.get("truncated") for line in result.get("lines", [])):
                reads.add(identity)
                if phase == "read_experience" and identity in candidates:
                    phase, reason = "ready", "experience_content_read"
        elif tool == "graph_read":
            node = result.get("node", {})
            if (node.get("kind") in {"api", "type", "document"}
                    and node.get("source", "").startswith("wmx3_kb/grep_docs/api/")
                    and any(line.get("text", "").strip() and not line.get("truncated") for line in result.get("lines", []))):
                verified.add(node["id"])
        return phase, candidates, reads, verified, searches, reason

    def call(self, tool, args, *, request_id=None):
        with self._flow_lock:
            result = super().call(tool, args, request_id=request_id)
            previous = self.phase
            # Decorate and bound before committing a gate transition: a failed or
            # empty response must never count as reading useful experience text.
            for _ in range(2):
                phase, candidates, reads, verified, searches, reason = self._next_state(result, tool, args)
                result.pop("content", None)
                result.pop("next", None)
                result["experience_first"] = {"phase": phase, "experience_searches": searches,
                    "candidate_count": len(candidates), "experience_ids_read": sorted(reads),
                    "verified_api_node_ids": sorted(verified),
                    "completion_reason": reason, "view_version": VIEW_VERSION}
                if phase == "search_experience":
                    result["next"] = "Search with kind=experience first. If semantic lookup fails, retry mode=keyword."
                elif phase == "read_experience":
                    result["next"] = "Read a returned experience's summary/steps or code and assess reusable parts and differences."
                result = self._bound_result(result)
            result["content"] = json.dumps(result, ensure_ascii=False, indent=2)
            if len(canonical(result).encode()) > MAX_RESPONSE_BYTES:
                result = {"schema_version": 1, "tool": tool, "status": "error", "snapshot_sha256": self.snapshot_sha,
                          "experience_first": self.state(), "content": "M4 graph response exceeds its bound; narrow the request."}
                self._stats["errors"] += 1
            else:
                self.phase, self.candidate_ids, self.experience_reads, self.verified_api_nodes, self.searches, self.completion_reason = self._next_state(result, tool, args)
            if self.log_dir:
                path = self.log_dir / f"{self._stats['calls']:04d}.json"
                record = json.loads(path.read_text())
                record["result"] = result
                write_json(path, record)
                write_json(self.log_dir.parent / "experience_first.json", self.state())
            if self.event_store and self.phase != previous:
                self.event_store.append("m4/experience-first-phase", self.state())
            return result
