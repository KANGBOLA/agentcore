"""File operations tool: read, write, list."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from tools.base import Tool


class FileOps(Tool):
    name = "file_ops"
    description = "File operations: read, write, or list files. Use action='read', 'write', or 'list'."
    parameters = {
        "action": {
            "type": "string",
            "description": "One of: 'read', 'write', 'list'",
            "required": True,
        },
        "path": {
            "type": "string",
            "description": "File or directory path",
            "required": True,
        },
        "content": {
            "type": "string",
            "description": "Content to write (only for action='write')",
            "required": False,
        },
    }

    def execute(self, action: str = "", path: str = "", content: str = "", **kwargs: Any) -> str:
        try:
            p = Path(path)

            if action == "read":
                if not p.exists():
                    return f"File not found: {path}"
                text = p.read_text(encoding="utf-8")
                if len(text) > 10000:
                    text = text[:10000] + "\n... (truncated)"
                return text

            elif action == "write":
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")
                return f"Written {len(content)} chars to {path}"

            elif action == "list":
                if not p.exists():
                    return f"Directory not found: {path}"
                if p.is_file():
                    return f"{p.name} ({p.stat().st_size} bytes)"
                items = sorted(p.iterdir())
                lines = []
                for item in items[:50]:
                    prefix = "[DIR] " if item.is_dir() else "      "
                    lines.append(f"{prefix}{item.name}")
                result = "\n".join(lines)
                if len(items) > 50:
                    result += f"\n... and {len(items) - 50} more"
                return result

            else:
                return f"Unknown action: {action}. Use 'read', 'write', or 'list'."

        except Exception as e:
            return f"File operation error: {e}"


TOOL = FileOps()
