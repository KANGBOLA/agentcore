"""Conversation memory with optional JSON file persistence."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

HISTORY_DIR = Path(__file__).resolve().parent.parent / "history"


class Memory:
    def __init__(self, bot_name: str, max_messages: int = 30, persist: bool = True):
        self.bot_name = bot_name
        self.max_messages = max_messages
        self.persist = persist
        self.messages: list[dict[str, Any]] = []
        self._history_file = HISTORY_DIR / f"{bot_name}.json"
        if self.persist:
            self._load()

    def add(self, role: str, content: Any, **extra: Any) -> None:
        """Add a message to memory."""
        msg: dict[str, Any] = {"role": role, "content": content}
        msg.update(extra)
        self.messages.append(msg)
        self._trim()
        if self.persist:
            self._save()

    def add_raw(self, message: dict[str, Any]) -> None:
        """Add a pre-formatted message dict."""
        self.messages.append(message)
        self._trim()
        if self.persist:
            self._save()

    def get_messages(self) -> list[dict[str, Any]]:
        """Return all messages."""
        return list(self.messages)

    def clear(self) -> None:
        """Clear conversation history."""
        self.messages.clear()
        if self.persist:
            self._save()

    def _trim(self) -> None:
        """Remove oldest messages when exceeding max, preserving pairs."""
        while len(self.messages) > self.max_messages:
            self.messages.pop(0)

    def _save(self) -> None:
        HISTORY_DIR.mkdir(parents=True, exist_ok=True)
        with open(self._history_file, "w", encoding="utf-8") as f:
            json.dump(self.messages, f, ensure_ascii=False, indent=2)

    def _load(self) -> None:
        if self._history_file.exists():
            try:
                with open(self._history_file, "r", encoding="utf-8") as f:
                    self.messages = json.load(f)
            except (json.JSONDecodeError, ValueError):
                self.messages = []
