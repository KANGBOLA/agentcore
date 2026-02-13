"""Ollama local LLM provider."""

from __future__ import annotations

import json
from typing import Any

from llm.base import LLMProvider, LLMResponse


class OllamaProvider(LLMProvider):
    def __init__(self, model: str, temperature: float, max_tokens: int):
        import ollama

        self.client = ollama.Client()
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

    def complete(
        self,
        messages: list[dict[str, Any]],
        system: str = "",
        tools: list[dict] | None = None,
    ) -> LLMResponse:
        full_messages = []
        if system:
            full_messages.append({"role": "system", "content": system})
        full_messages.extend(messages)

        kwargs: dict[str, Any] = {
            "model": self.model,
            "messages": full_messages,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_tokens,
            },
        }
        if tools:
            kwargs["tools"] = tools

        response = self.client.chat(**kwargs)
        message = response.get("message", response)

        # Handle different response structures
        content = message.get("content", "")
        tool_calls: list[dict[str, Any]] = []

        raw_tool_calls = message.get("tool_calls", [])
        for i, tc in enumerate(raw_tool_calls):
            func = tc.get("function", {})
            args = func.get("arguments", {})
            if isinstance(args, str):
                args = json.loads(args)
            tool_calls.append({
                "id": f"ollama_{i}",
                "name": func.get("name", ""),
                "arguments": args,
            })

        return LLMResponse(
            content=content if content else None,
            tool_calls=tool_calls,
            raw=response,
        )
