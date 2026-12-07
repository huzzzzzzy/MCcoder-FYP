"""Resolve provider settings and build credential-safe runtime connections."""
from __future__ import annotations
from contextlib import contextmanager
from copy import deepcopy
from dataclasses import dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import re
from typing import Any
from urllib.parse import urlsplit

from .llm_registry import (
    BUILTIN_MODEL_PROVIDERS, COMPAT_APIS, COMPAT_ROUTE, CONFIG_ENV,
    DEFAULT_COMPAT_API, DEFAULT_ENV_PATH, DEEPSEEK_MODELS,
    PROJECT_ROOT, RESPONSES_COMPAT_FIELDS, _COMPAT_BOOLS, _EFFORTS,
    _ENV_NAME, _PROVIDER_NAME,
    _THINKING_FORMATS,
)


def load_environment(env_path: str | Path | None) -> None:
    if env_path is None:
        return
    path = Path(env_path).expanduser().resolve()
    if not path.is_file():
        return

    from dotenv import load_dotenv

    load_dotenv(dotenv_path=path, override=False)


def _canonical(value: Any) -> str:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    )


def _config_path() -> Path | None:
    """Return an optional external provider-config override.

    The normal configuration is the ``BUILTIN_MODEL_PROVIDERS`` mapping in
    llm_registry. A schema-v1 JSON file is only needed for a run-scoped custom
    route supplied through ``MCCODER_MODEL_CONFIG``/``--model-config``.
    """
    load_environment(DEFAULT_ENV_PATH)
    configured = os.getenv(CONFIG_ENV, "").strip()
    if not configured:
        return None
    path = Path(configured).expanduser()
    return path if path.is_absolute() else PROJECT_ROOT / path


def _validate_provider_profiles(providers: Any) -> dict[str, dict[str, Any]]:
    if not isinstance(providers, dict) or not providers:
        raise ValueError("Model config must contain a nonempty providers object")
    allowed = {
        "adapter",
        "api",
        "api_key_env",
        "base_url_env",
        "base_url",
        "default_model",
        "models",
        "context_window_tokens",
        "max_output_tokens",
        "reasoning",
        "reasoning_efforts",
        "compat",
        "model_overrides",
    }
    for name, profile in providers.items():
        if not _PROVIDER_NAME.fullmatch(name) or not isinstance(profile, dict):
            raise ValueError(
                "Provider names must be lowercase letters, digits and hyphens"
            )
        unsupported = set(profile) - allowed
        if unsupported:
            raise ValueError(
                f"Unsupported settings for provider {name}: "
                f"{sorted(unsupported)}; store keys in environment variables"
            )
        if profile.get("adapter") not in {"deepseek", "openai-compatible"}:
            raise ValueError(f"Unsupported model adapter for {name}")
        api = profile.get("api", DEFAULT_COMPAT_API)
        if not isinstance(api, str) or api not in COMPAT_APIS:
            raise ValueError("api must be openai-completions or openai-responses")
        if profile["adapter"] == "deepseek" and name != "deepseek":
            raise ValueError("Native DeepSeek adapter must use provider name deepseek")
        for field in ("api_key_env", "base_url_env"):
            value = profile.get(field)
            if not isinstance(value, str) or not _ENV_NAME.fullmatch(value):
                raise ValueError(
                    f"{name}.{field} must name an environment variable"
                )
        models = profile.get("models", [])
        if not isinstance(models, list) or any(
            not isinstance(item, str) or not item.strip() for item in models
        ):
            raise ValueError(f"{name}.models must be an array of nonempty model IDs")
        if not isinstance(profile.get("model_overrides", {}), dict):
            raise ValueError(f"{name}.model_overrides must be an object")
    return providers


def load_providers() -> dict[str, dict[str, Any]]:
    """Load the shared built-in providers or one explicit JSON override."""
    path = _config_path()
    if path is None:
        return _validate_provider_profiles(deepcopy(BUILTIN_MODEL_PROVIDERS))
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Model config must have schema_version=1")
    return _validate_provider_profiles(data.get("providers"))


def normalize_provider(provider: str | None) -> str:
    """Validate a provider against the active model configuration."""
    name = str(provider or "deepseek").strip().lower()
    name = {
        "official": "deepseek",
        "official-deepseek": "deepseek",
        "deepseek-official": "deepseek",
        "compatible": "openai-compatible",
    }.get(name, name)
    if name not in load_providers():
        raise ValueError(
            f"Unsupported model provider {name!r}; configure it in "
            "experiment.shared.userlib.llm_registry.BUILTIN_MODEL_PROVIDERS or --model-config"
        )
    return name


def model_name(value: str | None, provider: str = "deepseek") -> str:
    name = normalize_provider(provider)
    profile = load_providers()[name]
    model = value if value is not None else profile.get("default_model")
    if not isinstance(model, str) or not model.strip():
        raise ValueError(
            f"Provider {name} requires --model-name or a default_model"
        )
    model = model.strip()
    if len(model) > 256 or any(ord(char) < 32 or ord(char) == 127 for char in model):
        raise ValueError("Invalid model ID")
    if profile["adapter"] == "deepseek":
        model = model.lower()
        native_models = profile.get("models") or DEEPSEEK_MODELS
        if model not in native_models:
            raise ValueError(
                "Native DeepSeek supports only " + ", ".join(native_models)
            )
    allowed = profile.get("models", [])
    if allowed and model not in allowed:
        raise ValueError(f"Model {model!r} is not configured for provider {name}")
    return model


def configured_models(provider: str) -> list[str]:
    name = normalize_provider(provider)
    models = load_providers()[name].get("models", [])
    if not models:
        raise ValueError(
            f"Provider {name} has no models list; specify --model-name explicitly"
        )
    return [model_name(item, name) for item in models]


def output_label(model: str, provider: str = "deepseek") -> str:
    """Return a provider-separated, path-safe output directory label."""
    provider = normalize_provider(provider)
    if provider == "deepseek" and model.lower() in DEEPSEEK_MODELS:
        return model.lower()
    slug = re.sub(r"[^A-Za-z0-9_-]", "_", model).strip("_")[:80] or "model"
    suffix = hashlib.sha256(model.encode()).hexdigest()[:10]
    return f"{provider}--{slug}-{suffix}"


def _positive(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{label} must be a positive integer")
    return value


def _endpoint(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(
            f"Set {label} to the service base URL "
            "(through /v1, without /chat/completions or /responses)"
        )
    url = value.strip().rstrip("/")
    parsed = urlsplit(url)
    if (
        parsed.scheme not in {"https", "http"}
        or not parsed.hostname
        or parsed.username
        or parsed.password
        or parsed.query
        or parsed.fragment
        or any(char.isspace() for char in url)
    ):
        raise ValueError(
            "Model base URL must be HTTP(S), without embedded credentials, "
            "query or fragment"
        )
    if parsed.path.endswith(("/chat/completions", "/responses")):
        raise ValueError("Use the model base URL without /chat/completions or /responses")
    return url


@dataclass(frozen=True)
class ModelConnection:
    provider: str
    model: str
    adapter: str
    base_url: str
    api_key_env: str
    context_window_tokens: int
    max_output_tokens: int
    reasoning: str
    reasoning_efforts: Any
    compat: dict[str, Any]
    api: str = DEFAULT_COMPAT_API

    @property
    def runtime_provider(self) -> str:
        return "deepseek-official" if self.adapter == "deepseek" else COMPAT_ROUTE

    def public_record(self) -> dict[str, Any]:
        return {
            "provider": self.provider,
            "model": self.model,
            "adapter": self.adapter,
            "api": self.api,
            "base_url": self.base_url,
            "api_key_env": self.api_key_env,
            "runtime_provider": self.runtime_provider,
            "context_window_tokens": self.context_window_tokens,
            "max_output_tokens": self.max_output_tokens,
            "reasoning": self.reasoning,
            "reasoning_efforts": deepcopy(self.reasoning_efforts),
            "compat": deepcopy(self.compat),
        }

    def api_key(self) -> str:
        key = os.getenv(self.api_key_env, "").strip()
        if not key:
            raise ValueError(
                f"{self.api_key_env} is missing or empty for provider {self.provider}"
            )
        return key

    def environment(self, timeout_seconds: float) -> dict[str, str]:
        if not math.isfinite(timeout_seconds) or timeout_seconds <= 0:
            raise ValueError("Model timeout must be positive and finite")
        key = self.api_key()
        if self.adapter == "deepseek":
            return {
                "DEEPSEEK_API_KEY": key,
                "DEEPSEEK_BASE_URL": self.base_url,
                "MCCODER_REASONING_EFFORT": self.reasoning,
                "MCCODER_THINKING": (
                    "disabled" if self.reasoning == "off" else "enabled"
                ),
            }
        profile = {
            "apiKeyEnv": "MCCODER_MODEL_API_KEY",
            "api": self.api,
            "baseURL": self.base_url,
            "models": [
                {
                    "id": self.model,
                    "contextWindow": self.context_window_tokens,
                    "maxTokens": self.max_output_tokens,
                    "input": ["text"],
                    "reasoningEfforts": self.reasoning_efforts,
                }
            ],
            "compat": self.compat,
            "reasoning": self.reasoning,
            "transport": "sse",
            "timeoutMs": int(timeout_seconds * 1000),
            "streamIdleTimeoutMs": int(timeout_seconds * 1000),
            "retryPolicy": {"mode": "normal", "maxRetries": 2},
        }
        return {
            "MCCODER_MODEL_API_KEY": key,
            "MCCODER_COMPAT_PROVIDERS": _canonical({COMPAT_ROUTE: profile}),
        }


def resolve_connection(
    provider: str,
    model: str,
    *,
    context_window_tokens: int = 64000,
    max_output_tokens: int = 16384,
) -> ModelConnection:
    provider = normalize_provider(provider)
    model = model_name(model, provider)
    profile = deepcopy(load_providers()[provider])
    overrides = profile.get("model_overrides", {}).get(model, {})
    allowed = {
        "api",
        "context_window_tokens",
        "max_output_tokens",
        "reasoning",
        "reasoning_efforts",
        "compat",
    }
    if not isinstance(overrides, dict) or set(overrides) - allowed:
        raise ValueError("Unsupported model override settings")
    provider_api = profile.get("api", DEFAULT_COMPAT_API)
    api = overrides.get("api", provider_api)
    if not isinstance(api, str) or api not in COMPAT_APIS:
        raise ValueError("api must be openai-completions or openai-responses")
    if profile["adapter"] == "deepseek" and api != DEFAULT_COMPAT_API:
        raise ValueError("Native DeepSeek does not support a compatible API override")
    # Switching protocols starts a new compatibility profile. Chat-only
    # switches (e.g. maxTokensField) must not reach the Responses adapter.
    merged_compat = (
        deepcopy(profile.get("compat", {})) if api == provider_api else {}
    )
    if "compat" in overrides:
        if not isinstance(merged_compat, dict) or not isinstance(
            overrides["compat"], dict
        ):
            raise ValueError("compat must be an object")
        merged_compat.update(overrides["compat"])
    profile.update(overrides)
    profile["compat"] = merged_compat
    context = _positive(
        profile.get("context_window_tokens", context_window_tokens),
        "context_window_tokens",
    )
    output = _positive(
        profile.get("max_output_tokens", max_output_tokens),
        "max_output_tokens",
    )
    if output >= context:
        raise ValueError("max_output_tokens must be smaller than context_window_tokens")
    effort = profile.get(
        "reasoning", "high" if profile["adapter"] == "deepseek" else "off"
    )
    efforts = profile.get("reasoning_efforts", False)
    if effort not in _EFFORTS:
        raise ValueError("Unsupported reasoning level")
    if efforts is not False:
        if not isinstance(efforts, dict) or not efforts or set(efforts) - _EFFORTS:
            raise ValueError("Invalid reasoning_efforts mapping")
        for name, value in efforts.items():
            if not (isinstance(value, str) and value) and not (
                name == "off" and value is None
            ):
                raise ValueError(
                    "reasoning_efforts values must be nonempty strings; "
                    "off may be null"
                )
    if (
        profile["adapter"] != "deepseek"
        and effort != "off"
        and (efforts is False or effort not in efforts)
    ):
        raise ValueError("Requested reasoning level is not declared in reasoning_efforts")
    if profile["adapter"] == "deepseek" and effort not in {
        "off",
        "low",
        "high",
        "max",
    }:
        raise ValueError("Native DeepSeek reasoning must be off, low, high or max")
    compat = profile.get("compat", {})
    if not isinstance(compat, dict):
        raise ValueError("compat must be an object")
    if profile["adapter"] == "deepseek" and (compat or efforts is not False):
        raise ValueError(
            "Native DeepSeek uses its own protocol; compat/reasoning_efforts "
            "apply to openai-compatible routes"
        )
    if api == "openai-responses" and set(compat) - RESPONSES_COMPAT_FIELDS:
        raise ValueError(
            "Responses compat supports only: "
            + ", ".join(sorted(RESPONSES_COMPAT_FIELDS))
        )
    if (
        profile["adapter"] != "deepseek"
        and isinstance(efforts, dict)
        and not any(level != "off" for level in efforts)
    ):
        raise ValueError(
            "reasoning_efforts must declare a thinking level beyond off, or be false"
        )
    for key, value in compat.items():
        if key in _COMPAT_BOOLS:
            if not isinstance(value, bool):
                raise ValueError(f"compat.{key} must be boolean")
        elif key == "thinkingFormat" and isinstance(value, str) and value in _THINKING_FORMATS:
            pass
        elif key == "maxTokensField" and isinstance(value, str) and value in {
            "max_tokens",
            "max_completion_tokens",
        }:
            pass
        else:
            raise ValueError(f"Unsupported compatibility option {key}")
    endpoint = os.getenv(profile["base_url_env"], "").strip() or profile.get(
        "base_url"
    )
    return ModelConnection(
        provider,
        model,
        profile["adapter"],
        _endpoint(endpoint, profile["base_url_env"]),
        profile["api_key_env"],
        context,
        output,
        effort,
        efforts,
        compat,
        api=api,
    )


@contextmanager
def use_config(path: str | Path | None):
    """Temporarily select a schema-v1 provider JSON override."""
    if path is None:
        yield
        return
    previous = os.environ.get(CONFIG_ENV)
    os.environ[CONFIG_ENV] = str(Path(path).expanduser().resolve())
    try:
        yield
    finally:
        if previous is None:
            os.environ.pop(CONFIG_ENV, None)
        else:
            os.environ[CONFIG_ENV] = previous


__all__ = [
    "ModelConnection", "load_environment", "load_providers", "normalize_provider",
    "model_name", "configured_models", "output_label", "resolve_connection", "use_config",
]
