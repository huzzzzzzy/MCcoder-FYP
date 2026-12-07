"""Invoke prepared clients and retain text, tool calls and audit logs."""
from __future__ import annotations
from datetime import datetime, timezone
import json
from pathlib import Path
from time import perf_counter
from typing import Any, Mapping, Sequence

def call_llm_api(
    runnable: Any,
    inputs: Mapping[str, Any],
    *,
    log_path: str | Path | None = None,
    call_name: str | None = None,
    metadata: Mapping[str, Any] | None = None,
) -> str:
    """Invoke a prepared LLM runnable and return text output."""
    inputs_dict = dict(inputs)
    started_at = datetime.now(timezone.utc).isoformat()
    started = perf_counter()
    rendered_prompt = _render_prompt(runnable, inputs_dict)
    log_metadata = dict(metadata or {})
    call_identity = {
        key: log_metadata[key]
        for key in ("call_sequence", "call_type")
        if key in log_metadata
    }
    log_context = {
        "llm": _llm_info(runnable),
        "template": getattr(runnable, "template", None),
        "inputs": inputs_dict,
        "rendered_prompt": rendered_prompt,
    }

    try:
        invoke_with_response = getattr(runnable, "invoke_with_response", None)
        if callable(invoke_with_response):
            output, response = invoke_with_response(inputs_dict)
        else:
            output = runnable.invoke(inputs_dict)
            response = output
    except Exception as exc:
        _write_llm_call_json(
            log_path,
            {
                **call_identity,
                "call_name": call_name,
                "started_at": started_at,
                "ended_at": datetime.now(timezone.utc).isoformat(),
                "elapsed_seconds": perf_counter() - started,
                "metadata": {**log_metadata, "status": "error"},
                **log_context,
                **_response_usage(getattr(exc, "completion", None)),
                "error_type": type(exc).__name__,
                "error": str(exc),
            },
        )
        raise

    _write_llm_call_json(
        log_path,
        {
            **call_identity,
            "call_name": call_name,
            "started_at": started_at,
            "ended_at": datetime.now(timezone.utc).isoformat(),
            "elapsed_seconds": perf_counter() - started,
            "metadata": {**log_metadata, "status": "ok"},
            **log_context,
            **_response_usage(response),
            "output": output,
        },
    )
    return output


def _response_usage(response: Any) -> dict[str, Any]:
    """Retain reported usage and derive cache misses when both inputs are known."""
    def mapping(value: Any) -> dict[str, Any]:
        if hasattr(value, "model_dump"):
            value = value.model_dump()
        return dict(value) if isinstance(value, Mapping) else {}

    usage_metadata = mapping(getattr(response, "usage_metadata", None))
    response_metadata = mapping(getattr(response, "response_metadata", None))
    provider_usage = (
        mapping(response_metadata.get("token_usage"))
        or mapping(response_metadata.get("usage"))
        or mapping(getattr(response, "usage", None))
    )

    def counter(*values: Any) -> int | None:
        return next((value for value in values if type(value) is int and value >= 0), None)

    input_details = mapping(usage_metadata.get("input_token_details"))
    output_details = mapping(usage_metadata.get("output_token_details"))
    prompt_details = mapping(provider_usage.get("prompt_tokens_details"))
    completion_details = mapping(provider_usage.get("completion_tokens_details"))
    usage = {
        "input_tokens": counter(usage_metadata.get("input_tokens"),
                                provider_usage.get("prompt_tokens"), provider_usage.get("input_tokens")),
        "output_tokens": counter(usage_metadata.get("output_tokens"),
                                 provider_usage.get("completion_tokens"), provider_usage.get("output_tokens")),
        "total_tokens": counter(usage_metadata.get("total_tokens"), provider_usage.get("total_tokens")),
        "cache_hit_tokens": counter(provider_usage.get("prompt_cache_hit_tokens"),
                                    prompt_details.get("cached_tokens"), input_details.get("cache_read")),
        "cache_miss_tokens": counter(provider_usage.get("prompt_cache_miss_tokens")),
        "reasoning_tokens": counter(completion_details.get("reasoning_tokens"), output_details.get("reasoning")),
    }
    cache_miss_source = "reported" if usage["cache_miss_tokens"] is not None else "missing"
    if cache_miss_source == "missing":
        input_tokens, cache_hit_tokens = usage["input_tokens"], usage["cache_hit_tokens"]
        if input_tokens is not None and cache_hit_tokens is not None and cache_hit_tokens <= input_tokens:
            usage["cache_miss_tokens"] = input_tokens - cache_hit_tokens
            cache_miss_source = "derived"
    # Detail counters are subsets of input/output, not additional billable tokens.
    required = [usage[key] for key in ("input_tokens", "output_tokens", "total_tokens")]
    usage_status = "reported" if all(value is not None for value in required) else (
        "partial" if any(value is not None for value in usage.values()) else "missing"
    )
    message_id = getattr(response, "id", None)
    response_id = response_metadata.get("id") or response_metadata.get("response_id")
    if not response_id and not (isinstance(message_id, str) and message_id.startswith("lc_run--")):
        response_id = message_id
    return {
        "usage": usage,
        "usage_status": usage_status,
        "cache_miss_tokens_source": cache_miss_source,
        "usage_metadata": usage_metadata or None,
        "provider_usage": provider_usage or None,
        "finish_reason": response_metadata.get("finish_reason") or getattr(response, "finish_reason", None),
        "response_model": response_metadata.get("model_name") or response_metadata.get("model") or getattr(response, "model", None),
        "response_id": response_id,
        "message_id": message_id,
    }


def _serialize_langchain_message(message: Any) -> dict[str, Any]:
    """Return one LangChain message without discarding native tool-call data."""
    if hasattr(message, "model_dump"):
        payload = dict(message.model_dump())
    else:
        payload = {
            "content": getattr(message, "content", str(message)),
            "additional_kwargs": getattr(message, "additional_kwargs", {}),
            "response_metadata": getattr(message, "response_metadata", {}),
        }
    payload.setdefault("type", getattr(message, "type", type(message).__name__))
    tool_calls = getattr(message, "tool_calls", None)
    if tool_calls is not None:
        payload["tool_calls"] = tool_calls
    invalid_tool_calls = getattr(message, "invalid_tool_calls", None)
    if invalid_tool_calls is not None:
        payload["invalid_tool_calls"] = invalid_tool_calls
    tool_call_id = getattr(message, "tool_call_id", None)
    if tool_call_id is not None:
        payload["tool_call_id"] = tool_call_id
    return payload


def call_tool_llm_api(
    runnable: Any,
    messages: Sequence[Any],
    *,
    tools: Sequence[Mapping[str, Any]],
    log_path: str | Path | None = None,
    call_name: str | None = None,
    metadata: Mapping[str, Any] | None = None,
) -> Any:
    """Invoke a native tool-bound chat model and preserve its ``AIMessage``."""
    message_list = list(messages)
    started_at = datetime.now(timezone.utc).isoformat()
    log_metadata = dict(metadata or {})
    call_identity = {
        key: log_metadata[key]
        for key in ("call_sequence", "call_type")
        if key in log_metadata
    }
    log_context = {
        "llm": _llm_info(runnable),
        "messages": [
            _serialize_langchain_message(message) for message in message_list
        ],
        "tools": [dict(tool) for tool in tools],
    }
    try:
        output = runnable.invoke(message_list)
    except Exception as exc:
        _write_llm_call_json(
            log_path,
            {
                **call_identity,
                "call_name": call_name,
                "started_at": started_at,
                "ended_at": datetime.now(timezone.utc).isoformat(),
                "metadata": {**log_metadata, "status": "error"},
                **log_context,
                "error_type": type(exc).__name__,
                "error": str(exc),
            },
        )
        raise
    _write_llm_call_json(
        log_path,
        {
            **call_identity,
            "call_name": call_name,
            "started_at": started_at,
            "ended_at": datetime.now(timezone.utc).isoformat(),
            "metadata": {**log_metadata, "status": "ok"},
            **log_context,
            "output": _serialize_langchain_message(output),
        },
    )
    return output


def _render_prompt(runnable: Any, inputs: Mapping[str, Any]) -> str | None:
    render_prompt = getattr(runnable, "render_prompt", None)
    if callable(render_prompt):
        return render_prompt(inputs)
    return None


def _llm_info(runnable: Any) -> dict[str, Any]:
    llm = getattr(runnable, "llm", None)
    if llm is None:
        llm = getattr(runnable, "bound", None)
    if llm is None:
        return {}

    return {
        "client_class": f"{type(llm).__module__}.{type(llm).__name__}",
        "model_name": _first_present_attr(llm, ("model_name", "model")),
        "base_url": _first_present_attr(
            llm,
            ("openai_api_base", "api_base", "base_url"),
        ),
        "temperature": _first_present_attr(llm, ("temperature",)),
        "timeout": _first_present_attr(llm, ("timeout", "request_timeout")),
    }


def _first_present_attr(obj: Any, names: tuple[str, ...]) -> Any:
    for name in names:
        if hasattr(obj, name):
            return getattr(obj, name)
    return None


def _write_llm_call_json(log_path: str | Path | None, payload: Mapping[str, Any]) -> None:
    if log_path is None:
        return

    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, default=str),
        encoding="utf-8",
    )

