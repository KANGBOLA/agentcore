"""YAML config loader with Pydantic validation."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import yaml
from pydantic import BaseModel, Field

BOTS_DIR = Path(__file__).resolve().parent.parent / "bots"


class LLMConfig(BaseModel):
    provider: str = "claude"
    model: str = "claude-sonnet-4-5-20250929"
    temperature: float = 0.3
    max_tokens: int = 4096


class MemoryConfig(BaseModel):
    max_messages: int = 30
    persist: bool = True


class BotConfig(BaseModel):
    name: str
    system_prompt: str = "You are a helpful AI assistant."
    llm: LLMConfig = Field(default_factory=LLMConfig)
    tools: list[str] = Field(default_factory=list)
    memory: MemoryConfig = Field(default_factory=MemoryConfig)


def load_bot(name: str) -> BotConfig:
    """Load a bot configuration from YAML file."""
    path = BOTS_DIR / f"{name}.yaml"
    if not path.exists():
        raise FileNotFoundError(f"Bot config not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return BotConfig(**data)


def list_bots() -> list[str]:
    """Return names of all available bot configs."""
    if not BOTS_DIR.exists():
        return []
    return sorted(p.stem for p in BOTS_DIR.glob("*.yaml"))
