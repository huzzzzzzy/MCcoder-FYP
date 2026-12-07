"""Preserve DeepSeek reasoning when continuing native tool conversations."""
from __future__ import annotations


class DeepSeekReviewClient:
    """Use the configured SDK client, retaining reasoning_content on tool turns.

    The installed LangChain serializer drops this DeepSeek-specific field from
    outgoing assistant messages. The provider requires it in thinking mode.
    """

    def __init__(self, model, *, max_tokens, schemas=None):
        self.model = model
        self.max_tokens = max_tokens
        self.schemas = schemas

    def invoke(self, messages):
        kwargs = {"max_tokens": self.max_tokens}
        if self.schemas:
            kwargs["tools"] = self.schemas
        payload = self.model._get_request_payload(messages, **kwargs)
        if len(payload["messages"]) != len(messages):
            raise ValueError("Unexpected DeepSeek message conversion")
        for original, outgoing in zip(messages, payload["messages"]):
            if getattr(original, "type", None) == "ai":
                reasoning = original.additional_kwargs.get("reasoning_content")
                if isinstance(reasoning, str):
                    outgoing["reasoning_content"] = reasoning
        response = self.model.client.create(**payload)
        result = self.model._create_chat_result(response)
        generation = result.generations[0]
        for key in ("model_name", "system_fingerprint", "id", "token_usage"):
            if key in (result.llm_output or {}):
                generation.message.response_metadata[key] = result.llm_output[key]
        generation.message.response_metadata.update(generation.generation_info or {})
        return generation.message
