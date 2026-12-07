"""M4-owned independent judgment from task, final code and execution evidence."""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from time import perf_counter
from typing import Any, Callable
from experiment.shared.userlib.llm_calls import _response_usage

from .evidence import RunEvidence, canonical, write_json
from .evidence_reader import EvidenceReader, tool_schemas

ROOT = Path(__file__).resolve().parents[4]


def load_settings(path: Path = ROOT / "review_config.json") -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or value.get("schema_version") != 2:
        raise ValueError("Invalid verifier config schema")
    for key in ("max_model_calls", "max_output_tokens", "max_prompt_bytes",
                "max_tool_result_bytes", "max_source_bytes"):
        if type(value.get(key)) is not int or value[key] < 1:
            raise ValueError(f"Invalid verifier limit: {key}")
    if type(value.get("automatic_semantic_repair")) is not bool:
        raise ValueError("automatic_semantic_repair must be a boolean")
    return value


def production_client(model: str, provider: str, settings: dict[str, Any], schemas=None):
    from experiment.shared.userlib.llm_api import build_provider_llm
    client = build_provider_llm(model, provider=provider, max_retries=0, timeout=900.0)
    from langchain_deepseek import ChatDeepSeek
    if isinstance(client, ChatDeepSeek):
        from .model_client import DeepSeekReviewClient
        return DeepSeekReviewClient(client, max_tokens=settings["max_output_tokens"], schemas=schemas)
    if schemas:
        client = client.bind_tools(schemas)
    return client.bind(max_tokens=settings["max_output_tokens"])


def validate_verdict(value: Any):
    """Check a readable result, without substituting host acceptance rules."""
    if isinstance(value, str):
        content = value.strip()
        fenced = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", content, flags=re.DOTALL | re.IGNORECASE)
        value = json.loads(fenced.group(1) if fenced else content)
    if not isinstance(value, dict):
        raise ValueError("Review must return a JSON object")
    status = value.get("verdict")
    aliases = {"通过": "pass", "不通过": "fail", "证据不足": "inconclusive"}
    if isinstance(status, str):
        status = aliases.get(status.strip(), status.strip().lower())
    if status not in ("pass", "fail", "inconclusive"):
        raise ValueError("Review needs a pass/fail/inconclusive verdict")
    reason = value.get("reason")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("Review needs an explanation")
    canonical(value)
    result = deepcopy(value)
    result.update(verdict=status, reason=reason.strip(), verdict_source="independent_model")
    result.setdefault("checks", [])
    result.setdefault("limitations", [])
    return result


def _message_payload(message):
    result = {"type": message.type, "content": message.content}
    for key in ("tool_calls", "tool_call_id"):
        value = getattr(message, key, None)
        if value:
            result[key] = value
    reasoning = getattr(message, "additional_kwargs", {}).get("reasoning_content")
    if isinstance(reasoning, str):
        result["reasoning_content"] = reasoning
    metadata = getattr(message, "response_metadata", None)
    if isinstance(metadata, dict):
        for key in ("finish_reason", "model_name", "system_fingerprint"):
            if key in metadata:
                result[key] = metadata[key]
    return result


class SemanticVerifier:
    def __init__(self, *, model: str, provider: str, settings=None,
                 client_factory: Callable = production_client, prompt_path: Path | None = None):
        self.model, self.provider = model, provider
        self.settings = settings or load_settings()
        self.client_factory = client_factory
        self.prompt_path = prompt_path or ROOT / "prompts/reviewer.txt"
        self.calls: list[dict[str, Any]] = []

    def _request(self, messages, role="review", schemas=None):
        request = {"role": role, "provider": self.provider, "model": self.model,
                   "max_output_tokens": self.settings["max_output_tokens"],
                   "messages": [_message_payload(m) for m in messages]}
        if schemas:
            request["tools"] = schemas
        return request

    def _invoke(self, client, messages, output, role="review", schemas=None):
        if len(self.calls) >= self.settings["max_model_calls"]:
            raise ValueError("Verifier model-call budget exhausted")
        request = self._request(messages, role, schemas)
        if len(canonical(request).encode()) > self.settings["max_prompt_bytes"]:
            raise ValueError("Verifier context byte budget exceeded")
        call_id = len(self.calls) + 1
        folder = output / "calls" / f"{call_id:02d}_{role}"
        write_json(folder / "request.json", request)
        record = {"call": call_id, "role": role, "status": "error",
                  "started_at": datetime.now(timezone.utc).isoformat(), **_response_usage(None)}
        record.update(record["usage"])
        self.calls.append(record)
        started = perf_counter()
        try:
            response = client.invoke(messages)
            audit = _response_usage(response)
            record.update(audit)
            record.update(audit["usage"])
            write_json(folder / "response.json", {**_message_payload(response), **audit,
                       "usage": audit["usage_metadata"] or {}, "normalized_usage": audit["usage"]})
            record["status"] = "ok"
            return response
        except Exception as exc:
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
            write_json(folder / "usage.json", record)

    def _prepare(self, evidence, reader, prompt):
        from langchain_core.messages import HumanMessage, SystemMessage
        initial = reader.inline_all(self.settings["max_prompt_bytes"])
        def build():
            control = {"remaining_model_calls_including_this": self.settings["max_model_calls"],
                       "instruction": "Return your assessment directly when ready; reading tools are only for oversized material."}
            return [SystemMessage(content=prompt), HumanMessage(content=canonical({
                "task": evidence.task, "execution": evidence.execution,
                "catalog": reader.catalog(), "initial_evidence": initial, "review_control": control}))]
        messages = build()
        if initial["complete"] and len(canonical(self._request(messages)).encode()) > self.settings["max_prompt_bytes"]:
            reader.records = {"E0000": reader.records["E0000"]}
            initial = {"complete": False, "records": [],
                       "reason": "Full formatted request exceeds context budget; original text remains available through read_text."}
            messages = build()
        return messages, initial

    def review(self, evidence: RunEvidence, output_dir: Path, *, call_api: bool = True):
        from langchain_core.messages import HumanMessage, ToolMessage
        output = Path(output_dir)
        output.mkdir(parents=True, exist_ok=False)
        self.calls = []
        evidence.snapshot(output)
        write_json(output / "settings.json", self.settings)
        reader = EvidenceReader(evidence, self.settings)
        prompt = self.prompt_path.read_text(encoding="utf-8")
        messages, initial = self._prepare(evidence, reader, prompt)
        write_json(output / "initial_evidence.json", initial)
        write_json(output / "catalog.json", reader.catalog())
        write_json(output / "evidence_reads.json", list(reader.records.values()))
        write_json(output / "protocol.json", {"schema_version": 2, "mode": "direct_independent_review",
            "prompts": {"reviewer": prompt}, "tools": [] if initial["complete"] else tool_schemas(),
            "model": self.model, "provider": self.provider, "host_semantic_rules": False})
        if not call_api:
            preview = {"status": "prepared_no_model", "workflow_status": "prepared",
                       "task_id": evidence.task["TaskId"], "model_calls": 0, "semantic_verdict": None,
                       "complete_initial_evidence": initial["complete"],
                       "message": "Inputs prepared only; no task acceptance has been assigned."}
            write_json(output / "preview.json", preview)
            return preview
        verdict = None
        try:
            execution = evidence.execution
            if execution["status"] in {"failed", "not_submitted"}:
                verdict = {"verdict": "fail" if execution["status"] == "failed" else "inconclusive",
                           "reason": "已记录编译运行未完成，或没有提交源码；此状态不判断故障根因。",
                           "checks": [], "verdict_source": "execution_gate", "limitations": []}
            else:
                if not initial["complete"] and self.settings["max_model_calls"] == 1:
                    raise ValueError("Complete evidence exceeds the one-call input budget; increase the review budget explicitly")
                schemas = [] if initial["complete"] else tool_schemas()
                while len(self.calls) < self.settings["max_model_calls"] and verdict is None:
                    remaining = self.settings["max_model_calls"] - len(self.calls)
                    active_schemas = schemas[-1:] if remaining == 1 else schemas
                    if self.calls:
                        messages.append(HumanMessage(content=canonical({"review_control": {
                            "remaining_model_calls_including_this": remaining,
                            "instruction": "Give your assessment now with any material uncertainty explained."
                            if remaining == 1 else "Continue using the evidence and return your assessment when ready."}})))
                    client = self.client_factory(self.model, self.provider, self.settings, active_schemas or None)
                    response = self._invoke(client, messages, output, schemas=active_schemas)
                    messages.append(response)
                    calls = getattr(response, "tool_calls", []) or []
                    if not calls:
                        verdict = validate_verdict(response.content)
                        break
                    if len({c["id"] for c in calls}) != len(calls):
                        raise ValueError("Duplicate tool call IDs")
                    allowed = {schema["function"]["name"] for schema in active_schemas}
                    for call in calls:
                        name, args = call["name"], call["args"]
                        try:
                            if name not in allowed:
                                raise ValueError("Tool is not available in this review step")
                            if name == "submit_verdict":
                                candidate = validate_verdict(args)
                                if verdict is not None:
                                    raise ValueError("A verdict has already been submitted")
                                verdict = candidate
                                result = {"accepted": True, "verdict": verdict["verdict"]}
                            else:
                                result = reader.call(name, args)
                        except (ValueError, TypeError, KeyError) as exc:
                            result = {"error": str(exc), "accepted": False}
                        messages.append(ToolMessage(content=canonical(result), tool_call_id=call["id"]))
                        with (output / "tool_events.jsonl").open("a", encoding="utf-8") as stream:
                            stream.write(canonical({"call": len(self.calls), "tool": name,
                                                    "arguments": args, "result": result}) + "\n")
                    write_json(output / "evidence_reads.json", list(reader.records.values()))
                if verdict is None:
                    raise ValueError("No valid verdict within reviewer budget")
        except Exception as exc:
            verdict = {"verdict": "inconclusive", "verdict_source": "review_error",
                       "reason": "验收流程未完成，没有正式模型判断。", "error_type": type(exc).__name__,
                       "checks": [], "limitations": ["检查调用、输出及输入预算记录。"]}
        model_submitted = verdict["verdict_source"] == "independent_model"
        verdict.update(workflow_status="completed" if model_submitted else
                       "execution_gated" if verdict["verdict_source"] == "execution_gate" else "incomplete",
                       model_verdict_submitted=model_submitted,
                       checks_source="model" if model_submitted else "host_fallback",
                       schema_version=2, task_id=evidence.task["TaskId"],
                       source_directory=str(evidence.source_dir), model=self.model, provider=self.provider,
                       original_score_changed=False, calls=self.calls,
                       reported_total_tokens=sum(c["total_tokens"] or 0 for c in self.calls),
                       usage_missing_calls=sum(c["total_tokens"] is None for c in self.calls),
                       scope="根据任务与已提供材料作出的模型验收意见。")
        write_json(output / "evidence_reads.json", list(reader.records.values()))
        write_json(output / "semantic_verdict.json", verdict)
        return verdict
