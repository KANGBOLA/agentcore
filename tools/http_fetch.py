"""HTTP URL content fetcher tool."""

from __future__ import annotations

import re
from typing import Any

from tools.base import Tool


class HttpFetch(Tool):
    name = "http_fetch"
    description = "Fetch content from a URL. Returns the text content (HTML tags stripped for readability)."
    parameters = {
        "url": {
            "type": "string",
            "description": "The URL to fetch",
            "required": True,
        },
        "max_length": {
            "type": "integer",
            "description": "Maximum characters to return (default 5000)",
            "required": False,
        },
    }

    def execute(self, url: str = "", max_length: int = 5000, **kwargs: Any) -> str:
        import httpx

        try:
            resp = httpx.get(
                url,
                headers={"User-Agent": "Mozilla/5.0 (AgentCore/1.0)"},
                timeout=15,
                follow_redirects=True,
            )
            resp.raise_for_status()

            content_type = resp.headers.get("content-type", "")
            if "text/html" in content_type:
                text = self._strip_html(resp.text)
            else:
                text = resp.text

            if len(text) > max_length:
                text = text[:max_length] + "\n... (truncated)"
            return text

        except Exception as e:
            return f"Fetch error: {e}"

    @staticmethod
    def _strip_html(html: str) -> str:
        """Remove HTML tags and collapse whitespace."""
        # Remove script/style blocks
        text = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.DOTALL | re.IGNORECASE)
        # Remove tags
        text = re.sub(r"<[^>]+>", " ", text)
        # Collapse whitespace
        text = re.sub(r"\s+", " ", text).strip()
        return text


TOOL = HttpFetch()
