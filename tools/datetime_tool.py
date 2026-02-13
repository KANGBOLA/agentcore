"""Current date/time tool."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from tools.base import Tool


class DateTimeTool(Tool):
    name = "datetime"
    description = "Get the current date and time. Optionally specify a timezone offset from UTC."
    parameters = {
        "utc_offset": {
            "type": "number",
            "description": "UTC offset in hours (e.g. 9 for KST, -5 for EST). Defaults to 0 (UTC).",
            "required": False,
        }
    }

    def execute(self, utc_offset: float = 0, **kwargs: Any) -> str:
        from datetime import timedelta

        tz = timezone(timedelta(hours=utc_offset))
        now = datetime.now(tz)
        return now.strftime(f"%Y-%m-%d %H:%M:%S (UTC{utc_offset:+g})")


TOOL = DateTimeTool()
