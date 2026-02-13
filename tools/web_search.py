"""DuckDuckGo web search tool (no API key required)."""

from __future__ import annotations

from typing import Any

from tools.base import Tool


class WebSearch(Tool):
    name = "web_search"
    description = "Search the web using DuckDuckGo. Returns top results with titles, URLs, and snippets."
    parameters = {
        "query": {
            "type": "string",
            "description": "Search query string",
            "required": True,
        },
        "max_results": {
            "type": "integer",
            "description": "Maximum number of results to return (default 5)",
            "required": False,
        },
    }

    def execute(self, query: str = "", max_results: int = 5, **kwargs: Any) -> str:
        import httpx

        try:
            # Use DuckDuckGo HTML search
            resp = httpx.get(
                "https://html.duckduckgo.com/html/",
                params={"q": query},
                headers={"User-Agent": "Mozilla/5.0 (AgentCore/1.0)"},
                timeout=10,
                follow_redirects=True,
            )
            resp.raise_for_status()

            # Simple HTML parsing for results
            results = self._parse_results(resp.text, max_results)
            if not results:
                return "No results found."

            output = []
            for i, r in enumerate(results, 1):
                output.append(f"{i}. {r['title']}\n   {r['url']}\n   {r['snippet']}")
            return "\n\n".join(output)

        except Exception as e:
            return f"Search error: {e}"

    @staticmethod
    def _parse_results(html: str, max_results: int) -> list[dict]:
        """Minimal HTML parsing for DuckDuckGo results."""
        import re

        results = []
        # Find result blocks
        blocks = re.findall(
            r'<a rel="nofollow" class="result__a" href="([^"]*)"[^>]*>(.*?)</a>.*?'
            r'<a class="result__snippet"[^>]*>(.*?)</a>',
            html, re.DOTALL,
        )
        for url, title, snippet in blocks[:max_results]:
            # Clean HTML tags
            title = re.sub(r"<[^>]+>", "", title).strip()
            snippet = re.sub(r"<[^>]+>", "", snippet).strip()
            if title and url:
                results.append({"title": title, "url": url, "snippet": snippet})
        return results


TOOL = WebSearch()
