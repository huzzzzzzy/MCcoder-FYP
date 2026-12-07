"""Built-in model routing and protocol constants; no credentials or requests."""
from pathlib import Path
import re
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DEFAULT_ENV_PATH = PROJECT_ROOT / ".env"

DEFAULT_LLM_TIMEOUT = 300.0

_DEEPSEEK_BASE_URL = "https://api.deepseek.com"

LLM_PROVIDER_ENV_VAR = "MCEVAL_LLM_PROVIDER"

LLM_PROVIDER_DEEPSEEK = "deepseek"

CONFIG_ENV = "MCCODER_MODEL_CONFIG"

COMPAT_ROUTE = "mccoder-compatible"

DEFAULT_COMPAT_API = "openai-completions"

COMPAT_APIS = frozenset({DEFAULT_COMPAT_API, "openai-responses"})

RESPONSES_COMPAT_FIELDS = frozenset({
    "supportsDeveloperRole", "supportsStrictMode", "supportsLongCacheRetention",
})

DEFAULT_DEEPSEEK_MODEL = "deepseek-v4.1-flash"
DEEPSEEK_MODELS = (DEFAULT_DEEPSEEK_MODEL, "deepseek-v4-flash", "deepseek-v4-pro")

BUILTIN_MODEL_PROVIDERS: dict[str, dict[str, Any]] = {
    "deepseek": {
        "adapter": "deepseek",
        "api_key_env": "DEEPSEEK_API_KEY",
        "base_url_env": "DEEPSEEK_BASE_URL",
        "base_url": _DEEPSEEK_BASE_URL,
        "default_model": DEFAULT_DEEPSEEK_MODEL,
        "models": list(DEEPSEEK_MODELS),
    },
    "openai-compatible": {
        "adapter": "openai-compatible",
        "api_key_env": "COMPAT_API_KEY",
        "base_url_env": "COMPAT_BASE_URL",
        "models": [],
        "reasoning": "off",
        "reasoning_efforts": False,
        "model_overrides": {
            "gpt-6-luna": {
                "api": "openai-responses",
                "reasoning": "medium",
                "reasoning_efforts": {
                    "off": "none", "low": "low", "medium": "medium",
                    "high": "high", "xhigh": "xhigh", "max": "max",
                },
                "compat": {
                    "supportsDeveloperRole": False,
                    "supportsStrictMode": False,
                },
            },
            "gpt-5.6-terra": {
                "reasoning_efforts": {"off": "none", "high": "high"},
                "compat": {
                    "supportsReasoningEffort": True,
                    "maxTokensField": "max_completion_tokens",
                },
            }
        },
        "compat": {
            "supportsStore": False,
            "supportsDeveloperRole": False,
            "supportsStrictMode": False,
            "supportsReasoningEffort": False,
            "maxTokensField": "max_tokens",
        },
    },
}

_ENV_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")

_PROVIDER_NAME = re.compile(r"^[a-z][a-z0-9-]{0,63}$")

_COMPAT_BOOLS = {
    "supportsStore",
    "supportsDeveloperRole",
    "supportsReasoningEffort",
    "supportsUsageInStreaming",
    "requiresToolResultName",
    "requiresAssistantAfterToolResult",
    "requiresThinkingAsText",
    "requiresReasoningContentOnAssistantMessages",
    "supportsStrictMode",
    "supportsLongCacheRetention",
}

_THINKING_FORMATS = {
    "openai",
    "deepseek",
    "chat-template",
    "openrouter",
    "together",
    "zai",
    "string-thinking",
    "ant-ling",
}

_EFFORTS = {"off", "minimal", "low", "medium", "high", "xhigh", "max"}
