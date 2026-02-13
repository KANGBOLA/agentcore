"""Provider factory — lazy-loads only the requested provider."""

from __future__ import annotations

from core.config import LLMConfig
from llm.base import LLMProvider


def create_provider(config: LLMConfig) -> LLMProvider:
    """Create an LLM provider instance from config."""
    kwargs = {
        "model": config.model,
        "temperature": config.temperature,
        "max_tokens": config.max_tokens,
    }

    if config.provider == "claude":
        from llm.claude import ClaudeProvider
        return ClaudeProvider(**kwargs)
    elif config.provider == "openai":
        from llm.openai_llm import OpenAIProvider
        return OpenAIProvider(**kwargs)
    elif config.provider == "ollama":
        from llm.ollama_llm import OllamaProvider
        return OllamaProvider(**kwargs)
    else:
        raise ValueError(f"Unknown LLM provider: {config.provider}")
