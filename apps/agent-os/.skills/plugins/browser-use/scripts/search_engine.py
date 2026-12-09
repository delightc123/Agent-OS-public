#!/usr/bin/env python3
"""
search_engine.py - Instant Web Search Engine for 'browser-use' skill.

Provides ultra-fast SERP search queries without booting a browser instance.
Returns clean ranked results (title, URL, snippet) in <300ms.
"""

import sys
import json
import warnings
from typing import List, Dict, Any, Optional

warnings.filterwarnings("ignore", category=RuntimeWarning, module="duckduckgo_search")
warnings.filterwarnings("ignore", category=RuntimeWarning)


def search_web(
    query: str,
    max_results: int = 10,
    region: str = "wt-wt",
    timelimit: Optional[str] = None
) -> Dict[str, Any]:
    """Execute instant web search via DuckDuckGo without API keys."""
    try:
        try:
            from ddgs import DDGS
        except ImportError:
            from duckduckgo_search import DDGS

        results = []
        with DDGS() as ddgs:
            raw_results = ddgs.text(
                query,
                region=region,
                timelimit=timelimit,
                max_results=max_results
            )
            for idx, r in enumerate(raw_results, 1):
                results.append({
                    "rank": idx,
                    "title": r.get("title", ""),
                    "url": r.get("href", ""),
                    "snippet": r.get("body", "")
                })

        # Generate formatted Markdown summary
        md_lines = [f"### Web Search Results for: \"{query}\"\n"]
        for r in results:
            md_lines.append(f"{r['rank']}. **[{r['title']}]({r['url']})**")
            md_lines.append(f"   {r['snippet']}\n")

        return {
            "status": "success",
            "query": query,
            "count": len(results),
            "results": results,
            "markdown": "\n".join(md_lines)
        }
    except Exception as e:
        return {
            "status": "error",
            "query": query,
            "error": str(e),
            "results": [],
            "markdown": f"Failed to execute search: {e}"
        }


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Python 3.12 release notes"
    res = search_web(q, max_results=5)
    print(res["markdown"])
