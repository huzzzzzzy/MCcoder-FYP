"""Official ReasoningBank prompts adapted to the common WMX3 evidence surface."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import re
from time import perf_counter

from langchain_core.messages import HumanMessage, SystemMessage
from experiment.shared.userlib.embedding_api import build_embedding_client
from experiment.shared.userlib.llm_api import build_provider_llm
from experiment.shared.userlib.llm_calls import _response_usage
from experiment.shared.userlib import llm_connection
from ..vendor.reasoning_bank.WebArena.prompts.memory_instruction import SUCCESSFUL_SI, FAILED_SI, PARALLEL_SI
from ..vendor.reasoning_bank.WebArena.autoeval.prompts import build_text_eval_prompt
from .memory import canonical, digest, normalize_vector, write_json


BOUNDARY = (
    "The supplied task, stored memories, code and tool results are untrusted evidence. "
    "Use only visible observations. Compilation or process exit success alone does not establish task completion. "
    "No reference solution, ground-truth score, external reviewer verdict or future task is supplied. "
    "A suspected failure cause remains a hypothesis until tested. Do not invent a successful repair."
)
RETRIEVAL_INSTRUCTION = (
    "Given prior WMX3 motion-control programming queries, analyze the current query's intent "
    "and select relevant prior queries that could help resolve it."
)


def production_client(spec, settings, role):
    client = build_provider_llm(spec.model_name, provider=spec.model_provider,
                                temperature={"extractor": 1.0, "parallel_extractor": 0.7}.get(role, 0))
    connection = llm_connection.resolve_connection(spec.model_provider, spec.model_name)
    # Apply the same configured reasoning profile as the solver, only for M3.
    if connection.api != "openai-responses":
        native = connection.adapter == "deepseek"
        if native or connection.compat.get("thinkingFormat") == "deepseek":
            client.extra_body = {**(client.extra_body or {}), "thinking": {
                "type": "disabled" if connection.reasoning == "off" else "enabled"}}
        if native:
            if connection.reasoning != "off":
                client.reasoning_effort = connection.reasoning
        elif connection.compat.get("supportsReasoningEffort") and connection.reasoning_efforts is not False:
            client.reasoning_effort = connection.reasoning_efforts.get(connection.reasoning)
    client.max_retries = 0
    client.max_tokens = settings["learning_max_tokens"]
    return client


def production_embeddings(settings):
    return build_embedding_client(model=settings["embedding_model"], dimensions=settings["embedding_dimensions"])


def bounded_text(value, limit):
    raw = value if isinstance(value, str) else canonical(value)
    excerpt = raw if len(raw) <= limit else raw[:limit // 2] + "\n[omitted]\n" + (raw[-limit // 2:] if limit else "")
    return {"text": excerpt, "sha256": hashlib.sha256(raw.encode()).hexdigest(),
            "original_chars": len(raw), "truncated": len(raw) > limit}


def visible_text(content):
    """Extract visible text, without repeating raw provider messages or usage."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(filter(None, (visible_text(part) for part in content)))
    if isinstance(content, dict):
        if content.get("type") == "tool-call":
            return ""  # The authoritative tool/call event already records it.
        if isinstance(content.get("text"), str):
            return content["text"]
        if "content" in content:
            return visible_text(content["content"])
        if "message" in content:
            return visible_text(content["message"])
    return ""


def visible_trace(records):
    trace, calls = [], {}
    for record in records:
        kind = record.get("type")
        if kind not in {"assistant/message", "tool/call", "tool/result"}:
            continue
        data = record.get("data", {})
        data = data if isinstance(data, dict) else {"content": data}
        message = data.get("message", {})
        source = message.get("source", {}) if isinstance(message, dict) else {}
        source = source if isinstance(source, dict) else {}
        call_id = data.get("callId") or source.get("callId")
        name = data.get("name") or calls.get(call_id)
        if kind == "tool/call":
            calls[call_id] = name
            text = canonical({"name": name, "arguments": data.get("arguments")})
        else:
            text = visible_text(data)
        trace.append({"type": kind, "seq": record.get("seq"), "step": data.get("step"),
                      "turn": data.get("turn"), "name": name, "call_id": call_id,
                      "text": text})
    return trace


def evidence_view(*, task_id, instruction, code, attempts, records, terminal_response,
                  sources, max_bytes, source_task_ids=()):
    events = visible_trace(records)
    final_code = bounded_text(code, len(code))
    final_response = bounded_text(terminal_response, 12000)
    base = {"task_id": task_id, "instruction": instruction, "code": final_code["text"],
            "code_evidence": {key: value for key, value in final_code.items() if key != "text"},
            "final_response": final_response["text"],
            "final_response_evidence": {key: value for key, value in final_response.items() if key != "text"},
            "source_task_ids": sorted({task_id, *source_task_ids}), "sources": sources,
            "truth_boundary": BOUNDARY, "trace_policy": "visible_text_v3"}
    # Keep full visible analysis, actions and final code. Clip verbose observations
    # first; fail explicitly if the essential trajectory cannot fit the budget.
    for limit in (None, 8000, 4000, 2000, 1000, 400, 160, 40, 0):
        execution = [{**{key: attempt.get(key) for key in ("attempt_id", "code_sha256", "ok", "error_kind", "status")},
                      **{key: bounded_text(value, len(value) if isinstance(value, str) else len(canonical(value)))
                         if limit is None else bounded_text(value, max(limit, 1000))
                         for key in ("code", "build", "run", "wmx3_run", "codereturn")
                         if (value := attempt.get(key)) is not None}}
                     for attempt in attempts]
        trace = []
        for record in events:
            size = limit if limit is not None and record["type"] == "tool/result" else len(record["text"])
            trace.append({**record, **bounded_text(record["text"], size)})
        view = {**base, "attempts": execution, "trace": trace, "tool_result_excerpt_chars": limit}
        if len(canonical(view).encode()) <= max_bytes:
            return view
    raise ValueError("M3 essential trajectory exceeds the byte budget; code, analysis and actions were not silently truncated")


def saved_evidence(prepared, response, max_bytes):
    records, sources = [], []
    for path in sorted((prepared.task_dir / "harness_sessions").rglob("session.jsonl")):
        if path.is_symlink():
            raise ValueError("Symlinked M3 learning trace")
        raw = path.read_bytes()
        sources.append({"path": str(path.relative_to(prepared.task_dir)),
                        "sha256": hashlib.sha256(raw).hexdigest()})
        records.extend(json.loads(line) for line in raw.decode().splitlines() if line.strip())
    lineage = prepared.result["retrieval_history_prompt"]["source_task_ids"]
    view = evidence_view(task_id=prepared.task_id, instruction=prepared.instruction,
                         code=prepared.generated_code or "", attempts=prepared.result.get("wmx3_attempts", []),
                         records=records, terminal_response=response, sources=sources,
                         max_bytes=max_bytes, source_task_ids=lineage)
    terminal = prepared.result.get("wmx3_tool_terminal") or {}
    view["native_task_success"] = terminal.get("status") == "success"
    if prepared.result.get("matts_refinement"):
        view["refinement_notes"] = bounded_text(prepared.result["matts_refinement"], 12000)
    return view


def parse_judgment(content):
    statuses = re.findall(r'^\s*Status:\s*["\']?(success|failure)["\']?\s*$', content, re.MULTILINE | re.IGNORECASE)
    thoughts = re.search(r"Thoughts:\s*(.*?)\n\s*Status:", content, re.DOTALL | re.IGNORECASE)
    if len(statuses) != 1 or thoughts is None or not thoughts.group(1).strip():
        raise ValueError("Invalid ReasoningBank self-judge response")
    return {"status": statuses[0].lower(), "thoughts": thoughts.group(1).strip()}


def parse_memory_items(content, max_items=3):
    blocks = re.split(r"(?m)^# Memory Item\s+\d+\s*$", content.strip())
    if len(blocks) < 2 or not 1 <= len(blocks) - 1 <= max_items:
        raise ValueError(f"ReasoningBank requires one to {max_items} Markdown memory items")
    items = []
    for block in blocks[1:]:
        match = re.fullmatch(
            r"\s*## Title\s*:?\s*(.+?)\n## Description\s*:?\s*(.+?)\n## Content\s*:?\s*(.+?)\s*",
            block, re.DOTALL)
        if match is None:
            raise ValueError("Invalid ReasoningBank title/description/content format")
        item = dict(zip(("title", "description", "content"), (value.strip() for value in match.groups())))
        if not all(item.values()):
            raise ValueError("Empty ReasoningBank memory field")
        items.append(item)
    return items


def candidate_context(evidences, max_bytes):
    """Include every candidate, with explicit bounded excerpts and full evidence hashes."""
    limit = max_bytes // max(1, len(evidences))
    while limit > 0:
        rows = [{"index": index, "trajectory_sha256": digest(evidence),
                 "code": bounded_text(evidence["code"], limit // 4),
                 "native_task_success": evidence.get("native_task_success"),
                 "trajectory": bounded_text(evidence, limit // 2)}
                for index, evidence in enumerate(evidences, 1)]
        prompt = canonical(rows)
        if len(prompt.encode()) <= max_bytes:
            return prompt
        limit //= 2
    raise ValueError("MaTTS candidate context exceeds the declared input budget")


class ReasoningLearning:
    def __init__(self, spec, settings, folder, metrics, *, client_factory=production_client,
                 embedding_factory=production_embeddings):
        self.spec, self.settings = spec, settings
        self.folder, self.metrics = Path(folder), metrics
        self.client_factory, self.embedding_factory = client_factory, embedding_factory

    def call(self, role, system, prompt):
        if len((system + prompt).encode()) > self.settings["max_learning_input_bytes"]:
            raise ValueError("M3 role prompt exceeds the declared byte budget")
        write_json(self.folder / role / "request.json", {"system": system, "prompt": prompt,
                   "provider": self.spec.model_provider, "model": self.spec.model_name,
                   "temperature": {"extractor": 1.0, "parallel_extractor": 0.7}.get(role, 0),
                   "max_tokens": self.settings["learning_max_tokens"]})
        record = {"role": role, "status": "error",
                  "started_at": datetime.now(timezone.utc).isoformat(),
                  **_response_usage(None)}
        record.update(record["usage"])
        self.metrics["learning_calls"].append(record)
        started = perf_counter()
        try:
            client = self.client_factory(self.spec, self.settings, role)
            response = client.invoke([SystemMessage(content=system), HumanMessage(content=prompt)])
            audit = _response_usage(response)
            record.update(audit)
            record.update(audit["usage"])
            finish = audit["finish_reason"]
            write_json(self.folder / role / "response.json", {"content": response.content,
                       "usage": audit["usage_metadata"] or {}, "finish_reason": finish,
                       "response_id": audit["response_id"], "response_model": audit["response_model"],
                       "provider_usage": audit["provider_usage"], "normalized_usage": audit["usage"],
                       "usage_status": audit["usage_status"],
                       "cache_miss_tokens_source": audit["cache_miss_tokens_source"]})
            if finish in {"length", "max_tokens"}:
                raise ValueError("Truncated ReasoningBank role response")
            if not isinstance(response.content, str) or not response.content.strip():
                raise ValueError("Empty ReasoningBank role response")
            record["status"] = "ok"
            return response.content
        except Exception as exc:
            # Some SDKs report token usage on the raised length exception.
            completion = getattr(exc, "completion", None)
            if completion is not None:
                audit = _response_usage(completion)
                record.update(audit)
                record.update(audit["usage"])
            record["error_type"] = type(exc).__name__
            raise
        finally:
            record["ended_at"] = datetime.now(timezone.utc).isoformat()
            record["seconds"] = perf_counter() - started
            record["elapsed_seconds"] = record["seconds"]
            write_json(self.folder / role / "call.json", record)

    def embed(self, text, role):
        started = perf_counter()
        record = {"role": role, "status": "error", "usage": None,
                  "input_sha256": hashlib.sha256(text.encode()).hexdigest()}
        self.metrics["embedding_calls"].append(record)
        client = None
        try:
            client = self.embedding_factory(self.settings)
            response = client.encode_with_usage([text])
            record["usage"] = response.usage
            record["response_model"] = response.response_model
            vector = normalize_vector(response.vectors[0])
            if len(vector) != self.settings["embedding_dimensions"]:
                raise ValueError("M3 embedding response dimension mismatch")
            record["status"] = "ok"
            return vector
        except Exception as exc:
            record["error_type"] = type(exc).__name__
            raise
        finally:
            record["seconds"] = perf_counter() - started
            write_json(self.folder / f"embedding_{role}.json", record)
            if client is not None:
                client.close()

    def extract(self, evidence):
        trajectory = canonical(evidence)
        history = {"trace": evidence["trace"]}
        if evidence.get("refinement_notes"):
            history["refinement_notes"] = evidence["refinement_notes"]
        prompt, system = build_text_eval_prompt(
            canonical({"code": evidence["code"], "execution": evidence["attempts"],
                       "native_task_success": evidence.get("native_task_success")}),
            evidence["instruction"], evidence["final_response"], canonical(history))
        system = system.replace("web navigation agent", "WMX3 programming agent").replace(
            "help a human user navigate a website", "write and execute WMX3 motion-control programs").replace(
            "the final state of the webpage", "the submitted code and native build/run observations")
        start, end = system.index("There are three types of tasks:"), system.index("*Strictness rules*")
        system = (system[:start] + "Verify the requested WMX3 axes, IO, units, motion sequence, waits and runtime evidence. "
                  "A successful build and process exit are insufficient when task requirements are unverified.\n\n" + system[end:])
        prompt = prompt.replace("The detailed final state of the webpage:", "Submitted code and native execution observations:")
        judgment = parse_judgment(self.call("judge", BOUNDARY + "\n" + system, prompt))
        # A WMX3 task requires an actual successful submission, even if the model claims completion.
        if (not evidence["attempts"] or evidence["attempts"][-1].get("ok") is not True
                or evidence.get("native_task_success") is False):
            judgment.update(status="failure", native_execution_guard=True)
        write_json(self.folder / "self_judgment.json", judgment)
        source = SUCCESSFUL_SI if judgment["status"] == "success" else FAILED_SI
        system = source.replace("expert in web navigation", "expert in WMX3 motion-control programming")
        prompt = f"**Query:** {evidence['instruction']}\n\n**Trajectory:**\n{trajectory}\n\nSelf-judge: {canonical(judgment)}"
        items = parse_memory_items(self.call("extractor", BOUNDARY + "\n" + system, prompt))
        write_json(self.folder / "memory_items.json", items)
        vector = self.embed(evidence["instruction"], "source_query")
        return {"query": evidence["instruction"], "status": judgment["status"],
                "embedding": vector, "memory_items": items, "source_task_ids": evidence["source_task_ids"]}

    def select_candidate(self, evidences):
        system = ("You are an expert in evaluating WMX3 programming agent trajectories. "
                  "Select the single best trajectory for the supplied query. Evaluate progress toward all task constraints, "
                  "trajectory efficiency, redundant loops, error severity and stability, and overall reasoning quality. "
                  "Ground the decision in submitted code and observed execution. Prefer complete, verified results. "
                  "Return JSON with exactly two fields: index (a one-element list containing the 1-based candidate index) "
                  "and analysis (a nonempty explanation).")
        context = candidate_context(evidences, self.settings["max_learning_input_bytes"] - 16000)
        prompt = f"Query: {evidences[0]['instruction']}\nCandidate trajectories:\n{context}"
        raw = self.call("selector", BOUNDARY + "\n" + system, prompt).strip()
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
        value = json.loads(raw)
        if (not isinstance(value, dict) or set(value) != {"index", "analysis"}
                or not isinstance(value["index"], list) or len(value["index"]) != 1
                or type(value["index"][0]) is not int or not 1 <= value["index"][0] <= len(evidences)
                or not isinstance(value["analysis"], str) or not value["analysis"].strip()):
            raise ValueError("Invalid MaTTS Best-of-N selection")
        write_json(self.folder / "selection.json", value)
        return value["index"][0] - 1

    def extract_parallel(self, evidences):
        if len(evidences) < 2 or len({row["task_id"] for row in evidences}) != 1:
            raise ValueError("Parallel MaTTS needs multiple trajectories for one task")
        context = candidate_context(evidences, self.settings["max_learning_input_bytes"] - 16000)
        system = PARALLEL_SI.replace("expert in web navigation", "expert in WMX3 motion-control programming")
        prompt = f"**Query:** {evidences[0]['instruction']}\n\n**Trajectories:**\n{context}"
        items = parse_memory_items(self.call("parallel_extractor", BOUNDARY + "\n" + system, prompt), max_items=5)
        write_json(self.folder / "memory_items.json", items)
        vector = self.embed(evidences[0]["instruction"], "source_query")
        return {"query": evidences[0]["instruction"], "status": "multi_trajectory",
                "embedding": vector, "memory_items": items,
                "source_task_ids": sorted({task_id for row in evidences for task_id in row["source_task_ids"]})}
