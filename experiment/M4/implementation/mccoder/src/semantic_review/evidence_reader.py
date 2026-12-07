"""Deliver original text, with optional reading for material too large to inline."""
from __future__ import annotations

from typing import Any

from .evidence import RunEvidence, canonical


class EvidenceReader:
    def __init__(self, evidence: RunEvidence, settings: dict[str, Any]):
        self.evidence, self.settings = evidence, settings
        self.sources = {**evidence.texts, **evidence.logs}
        self.records = {"E0000": {"id": "E0000", "kind": "execution_status", "result": evidence.execution}}

    def catalog(self):
        return {"text_sources": {key: {"line_count": len(value.splitlines()),
                "bytes": len(value.encode("utf-8")), "kind": self._kind(key)}
                for key, value in self.sources.items()},
                "execution_evidence": self.records["E0000"],
                "read_limits": {"first_line": 1, "end_is_inclusive": True,
                                "max_result_bytes": self.settings["max_tool_result_bytes"]},
                "scope": "Original texts only; no numerical task checks are computed."}

    def _kind(self, source):
        if source in self.evidence.logs:
            return "log_text"
        if source == "program":
            return "static_text"
        return "runtime_text" if source.startswith("run_") else "build_text"

    def inline_all(self, max_bytes: int):
        """Deliver all original texts together when they fit; never summarize."""
        if sum(len(text.encode("utf-8")) for text in self.sources.values()) > max_bytes:
            return {"complete": False, "records": [], "reason": "Full original texts exceed context budget; use read_text."}
        records = []
        for source, text in self.sources.items():
            identity = f"E{len(self.records) + len(records):04d}"
            records.append({"id": identity, "kind": self._kind(source),
                "delivery": "initial_context", "result": {
                    "source": source, "total_lines": len(text.splitlines()),
                    "lines": [{"line": index, "text": line}
                              for index, line in enumerate(text.splitlines(), 1)],
                    "scope": "Complete original text; conclusions are made by the reviewer."}})
        if len(canonical(records).encode("utf-8")) > max_bytes:
            return {"complete": False, "records": [], "reason": "Numbered full texts exceed context budget; use read_text."}
        self.records.update({record["id"]: record for record in records})
        return {"complete": True, "records": records}

    def call(self, name: str, args: dict[str, Any]):
        if name != "read_text":
            raise ValueError("Only original-text reading is available")
        if not isinstance(args, dict) or set(args) - {"source", "start", "end"}:
            raise ValueError("Invalid text-reading arguments")
        source = args.get("source")
        if not isinstance(source, str) or source not in self.sources:
            raise ValueError("Unknown text source")
        lines = self.sources[source].splitlines()
        start, end = args.get("start", 1), args.get("end", len(lines) or 1)
        if type(start) is not int or type(end) is not int or start < 0 or end < start:
            raise ValueError("Use an ordered range of original line numbers")
        start, end = max(1, start), min(end, len(lines))
        if start > max(1, len(lines)):
            raise ValueError(f"{source} has {len(lines)} lines; start is past the end")
        result = {"source": source, "total_lines": len(lines), "lines": [],
                  "complete": False, "next_start": start,
                  "scope": "Original text only; any shortened window is explicitly reported."}
        budget = self.settings["max_tool_result_bytes"]
        size = len(canonical(result).encode("utf-8"))
        for index in range(start - 1, end):
            item = {"line": index + 1, "text": lines[index]}
            item_bytes = len(canonical(item).encode("utf-8")) + 1
            # Leave room for metadata and growing line numbers.
            if size + item_bytes + 128 > budget:
                break
            result["lines"].append(item)
            size += item_bytes
        last = result["lines"][-1]["line"] if result["lines"] else start - 1
        result["complete"] = last >= end
        result["next_start"] = None if last >= len(lines) else last + 1
        if end >= start and not result["lines"]:
            raise ValueError("One original line exceeds the configured result byte budget")
        if len(canonical(result).encode("utf-8")) > budget:
            raise ValueError("Original-text result exceeds configured byte budget")
        identity = f"E{len(self.records):04d}"
        record = {"id": identity, "kind": self._kind(source), "tool": name, "arguments": args, "result": result}
        self.records[identity] = record
        return record


def tool_schemas():
    return [
        {"type": "function", "function": {"name": "read_text", "description":
         "Read original text. Omit bounds to read as much as fits. Line numbers are one-based and inclusive; "
         "oversized windows are shortened with next_start supplied. No numerical checks are performed.",
         "parameters": {"type": "object", "properties": {"source": {"type": "string"},
             "start": {"type": "integer", "minimum": 0}, "end": {"type": "integer", "minimum": 1}},
             "required": ["source"], "additionalProperties": False}}},
        {"type": "function", "function": {"name": "submit_verdict", "description":
         "Return your overall judgment and explanation; additional observations are welcome.",
         "parameters": {"type": "object", "properties": {
             "verdict": {"type": "string", "enum": ["pass", "fail", "inconclusive"]},
             "reason": {"type": "string"}}, "required": ["verdict", "reason"], "additionalProperties": True}}},
    ]
