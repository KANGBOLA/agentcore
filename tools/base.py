"""Tool abstract base class and ToolRegistry."""

from __future__ import annotations

import importlib
from abc import ABC, abstractmethod
from typing import Any


class Tool(ABC):
    name: str = ""
    description: str = ""
    parameters: dict[str, Any] = {}

    @abstractmethod
    def execute(self, **kwargs: Any) -> str:
        """Execute the tool and return a string result."""
        ...

    def to_anthropic_schema(self) -> dict:
        """Convert to Anthropic tool format."""
        # Clean properties by removing 'required' field from each parameter
        properties = {}
        for k, v in self.parameters.items():
            properties[k] = {pk: pv for pk, pv in v.items() if pk != "required"}

        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": properties,
                "required": [
                    k for k, v in self.parameters.items() if v.get("required", False)
                ],
            },
        }

    def to_openai_schema(self) -> dict:
        """Convert to OpenAI function-calling format."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": {
                        k: {pk: pv for pk, pv in v.items() if pk != "required"}
                        for k, v in self.parameters.items()
                    },
                    "required": [
                        k for k, v in self.parameters.items() if v.get("required", False)
                    ],
                },
            },
        }


# Mapping of tool name → module path
TOOL_MODULES = {
    "web_search": "tools.web_search",
    "calculator": "tools.calculator",
    "file_ops": "tools.file_ops",
    "code_runner": "tools.code_runner",
    "http_fetch": "tools.http_fetch",
    "datetime": "tools.datetime_tool",
}


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def load(self, name: str) -> None:
        """Lazy-load a tool by name."""
        if name in self._tools:
            return
        module_path = TOOL_MODULES.get(name)
        if not module_path:
            raise ValueError(f"Unknown tool: {name}")
        module = importlib.import_module(module_path)
        tool: Tool = module.TOOL
        self._tools[name] = tool

    def get(self, name: str) -> Tool | None:
        return self._tools.get(name)

    def get_schemas(self, provider: str) -> list[dict]:
        """Return tool schemas in the provider's format."""
        schemas = []
        for tool in self._tools.values():
            if provider == "claude":
                schemas.append(tool.to_anthropic_schema())
            else:
                schemas.append(tool.to_openai_schema())
        return schemas
