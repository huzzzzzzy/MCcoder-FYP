"""Build LLM clients and string chains using the shared model configuration."""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
from pathlib import Path
from typing import Any, Mapping

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from . import llm_calls, llm_connection, llm_registry


def source_files() -> dict[str, Path]:
    """All own-code dependencies that an experiment must fingerprint."""
    return {
        "model_adapter": Path(__file__),
        "model_registry": Path(llm_registry.__file__),
        "model_connection": Path(llm_connection.__file__),
        "model_calls": Path(llm_calls.__file__),
    }


def build_provider_llm(
    model_name: str,
    *,
    provider: str | None = None,
    default_provider: str = llm_registry.LLM_PROVIDER_DEEPSEEK,
    temperature: float | None = None,
    timeout: float | None = None,
    max_retries: int | None = None,
    name: str | None = None,
    env_path: str | Path | None = llm_registry.DEFAULT_ENV_PATH,
):
    """Build a client; explicit provider takes precedence over the environment."""
    llm_connection.load_environment(env_path)
    selected_provider = llm_connection.normalize_provider(
        provider if provider is not None else
        os.getenv(llm_registry.LLM_PROVIDER_ENV_VAR, default_provider)
    )
    connection = llm_connection.resolve_connection(selected_provider, model_name)
    resolved_timeout = float(
        timeout if timeout is not None else
        os.getenv("MCCODER_LLM_TIMEOUT", str(llm_registry.DEFAULT_LLM_TIMEOUT))
    )
    if not math.isfinite(resolved_timeout) or resolved_timeout <= 0:
        raise ValueError("MCCODER_LLM_TIMEOUT must be a positive finite number")
    if max_retries is not None and (type(max_retries) is not int or max_retries < 0):
        raise ValueError("max_retries must be a nonnegative integer")
    kwargs: dict[str, Any] = {
        "model": connection.model,
        "api_key": connection.api_key(),
        "base_url": connection.base_url,
        "timeout": resolved_timeout,
    }
    if temperature is not None:
        kwargs["temperature"] = temperature
    if max_retries is not None:
        kwargs["max_retries"] = max_retries
    if name is not None:
        kwargs["name"] = name

    if connection.adapter == "deepseek":
        import httpx
        from langchain_deepseek import ChatDeepSeek

        kwargs["http_client"] = httpx.Client(trust_env=False)
        return ChatDeepSeek(**kwargs)

    from langchain_openai import ChatOpenAI

    kwargs["use_responses_api"] = connection.api == "openai-responses"
    if connection.api == "openai-responses" and connection.reasoning_efforts is not False:
        effort = connection.reasoning_efforts.get(connection.reasoning)
        if effort is not None:
            kwargs["reasoning"] = {"effort": effort}
    return ChatOpenAI(**kwargs)


@dataclass(frozen=True)
class LLMApiChain:
    prompt: Any
    llm: Any
    parser: Any
    template: str
    chain: Any

    def render_prompt(self, inputs: Mapping[str, Any]) -> str:
        prompt_value = self.prompt.invoke(dict(inputs))
        if hasattr(prompt_value, "to_string"):
            return prompt_value.to_string()
        return str(prompt_value)

    def invoke(self, inputs: Mapping[str, Any]) -> str:
        return self.chain.invoke(dict(inputs))

    def invoke_with_response(self, inputs: Mapping[str, Any]) -> tuple[str, Any]:
        """Keep the provider message for auditing before parsing it into text."""
        response = (self.prompt | self.llm).invoke(dict(inputs))
        return self.parser.invoke(response), response


def build_str_chain(prompt_template: str, llm: Any) -> LLMApiChain:
    """Create the prompt -> LLM -> string parser chain used by M1."""
    prompt = PromptTemplate.from_template(prompt_template)
    parser = StrOutputParser()
    return LLMApiChain(
        prompt=prompt,
        llm=llm,
        parser=parser,
        template=prompt_template,
        chain=prompt | llm | parser,
    )


__all__ = ["build_provider_llm", "build_str_chain", "source_files"]

