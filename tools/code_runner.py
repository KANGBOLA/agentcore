"""Python code execution tool (subprocess sandbox)."""

from __future__ import annotations

import subprocess
import sys
from typing import Any

from tools.base import Tool


class CodeRunner(Tool):
    name = "code_runner"
    description = "Execute Python code in a subprocess and return the output. Has a 30-second timeout."
    parameters = {
        "code": {
            "type": "string",
            "description": "Python code to execute",
            "required": True,
        },
    }

    def execute(self, code: str = "", **kwargs: Any) -> str:
        try:
            result = subprocess.run(
                [sys.executable, "-c", code],
                capture_output=True,
                text=True,
                timeout=30,
                cwd=None,
            )
            output = ""
            if result.stdout:
                output += result.stdout
            if result.stderr:
                output += ("\n" if output else "") + f"[stderr] {result.stderr}"
            if result.returncode != 0 and not result.stderr:
                output += f"\n[exit code: {result.returncode}]"
            return output.strip() or "(no output)"

        except subprocess.TimeoutExpired:
            return "Error: Code execution timed out (30s limit)."
        except Exception as e:
            return f"Execution error: {e}"


TOOL = CodeRunner()
