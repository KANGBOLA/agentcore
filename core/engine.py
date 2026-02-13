"""Agent loop: prompt → LLM → tool execution → response."""

from __future__ import annotations

from typing import Any

from core.config import BotConfig
from core.memory import Memory
from llm.router import create_provider
from tools.base import ToolRegistry


class AgentEngine:
    def __init__(self, config: BotConfig):
        self.config = config
        self.provider = create_provider(config.llm)
        self.memory = Memory(
            bot_name=config.name,
            max_messages=config.memory.max_messages,
            persist=config.memory.persist,
        )
        self.registry = ToolRegistry()
        for tool_name in config.tools:
            self.registry.load(tool_name)

    def chat(self, user_input: str) -> str:
        """Run one turn of the agent loop and return the final text response."""
        self.memory.add("user", user_input)

        tool_schemas = self.registry.get_schemas(self.config.llm.provider)
        max_iterations = 10

        for _ in range(max_iterations):
            response = self.provider.complete(
                messages=self.memory.get_messages(),
                system=self.config.system_prompt,
                tools=tool_schemas if tool_schemas else None,
            )

            if not response.tool_calls:
                if response.content:
                    self.memory.add("assistant", response.content)
                return response.content or ""

            # Handle tool calls based on provider type
            if self.config.llm.provider == "claude":
                result = self._handle_claude_tools(response)
            else:
                result = self._handle_openai_tools(response)

            if result is not None:
                return result

        return "Maximum tool iterations reached."

    def _handle_claude_tools(self, response: Any) -> str | None:
        """Handle Anthropic-style tool calls. Returns final text or None to continue."""
        # Build assistant message with all content blocks
        assistant_content = []
        if response.content:
            assistant_content.append({"type": "text", "text": response.content})
        for tc in response.tool_calls:
            assistant_content.append({
                "type": "tool_use",
                "id": tc["id"],
                "name": tc["name"],
                "input": tc["arguments"],
            })
        self.memory.add("assistant", assistant_content)

        # Execute tools and build tool_result blocks
        tool_results = []
        for tc in response.tool_calls:
            output = self._execute_tool(tc["name"], tc["arguments"])
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": tc["id"],
                "content": output,
            })
        self.memory.add("user", tool_results)
        return None

    def _handle_openai_tools(self, response: Any) -> str | None:
        """Handle OpenAI-style tool calls. Returns final text or None to continue."""
        # Add assistant message with tool_calls metadata
        assistant_msg: dict[str, Any] = {"role": "assistant", "content": response.content or ""}
        assistant_msg["tool_calls"] = [
            {
                "id": tc["id"],
                "type": "function",
                "function": {
                    "name": tc["name"],
                    "arguments": __import__("json").dumps(tc["arguments"]),
                },
            }
            for tc in response.tool_calls
        ]
        self.memory.add_raw(assistant_msg)

        # Execute each tool and add result
        for tc in response.tool_calls:
            output = self._execute_tool(tc["name"], tc["arguments"])
            self.memory.add_raw({
                "role": "tool",
                "tool_call_id": tc["id"],
                "content": output,
            })
        return None

    def _execute_tool(self, name: str, arguments: dict) -> str:
        """Execute a tool by name and return its string output."""
        try:
            tool = self.registry.get(name)
            if tool is None:
                return f"Error: Tool '{name}' not found."
            return tool.execute(**arguments)
        except Exception as e:
            return f"Error executing {name}: {e}"

    def reset_memory(self) -> None:
        """Clear conversation history."""
        self.memory.clear()
