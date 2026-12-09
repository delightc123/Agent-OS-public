#!/usr/bin/env python3
"""
router.py - Smart Auto-Detect & Engine Intent Classifier for browser-use skill.

Evaluates:
1. Explicit mode overrides (--mode=e2e|agentic|hybrid|search|scrape|crawl|map)
2. Target URL patterns (localhost, internal ports and sitemap.xml)
3. Natural language task intent keywords (search, scrape, crawl, test, explore)
"""

import re
from dataclasses import dataclass
from typing import Literal

EngineType = Literal["playwright", "browser_use", "stagehand", "search", "scraper", "crawler", "mapper"]


@dataclass
class EngineDecision:
    engine: EngineType
    mode_name: str
    confidence: float
    reason: str
    token_cost_profile: str  # "zero", "ultra-low", "low", "medium", "high"


SEARCH_KEYWORDS = [
    "search", "find articles", "google", "query web", "web search", "look up",
    "who is", "what is", "latest news", "find docs", "search for"
]

CRAWL_KEYWORDS = [
    "crawl", "recursively crawl", "crawl docs", "scrape all subpages",
    "crawl entire site", "full site crawl", "download documentation", "index site"
]

MAP_KEYWORDS = [
    "map", "sitemap", "discover pages", "list all urls", "all urls on domain",
    "sitemap.xml", "get all links"
]

SCRAPE_KEYWORDS = [
    "scrape article", "convert to markdown", "clean markdown", "get markdown",
    "read article", "extract text from", "trafilatura", "article text"
]

EXPLORATORY_KEYWORDS = [
    "explore", "browse around", "look around", "ux audit", "visual audit",
    "find cheapest", "search and compare", "navigate freely", "first-time user",
    "evaluate flow", "journey", "autonomous"
]

HYBRID_EXTRACT_KEYWORDS = [
    "extract schema", "extract json", "pull table", "extract data",
    "observe elements", "observe options", "extract structured", "natural language act"
]

E2E_DETERMINISTIC_KEYWORDS = [
    "test", "e2e", "regression", "fill form", "submit", "assert", "verify button",
    "check status", "login with", "sign in with", "fill input", "click submit"
]


def classify_intent(url: str, intent: str, mode: str = "auto") -> EngineDecision:
    mode_lower = (mode or "auto").strip().lower()
    intent_lower = (intent or "").strip().lower()
    url_lower = (url or "").strip().lower()

    # 1. Explicit Overrides
    if mode_lower in ["search", "ddgs"]:
        return EngineDecision(
            engine="search",
            mode_name="search",
            confidence=1.0,
            reason="Explicit --mode=search flag provided.",
            token_cost_profile="ultra-low",
        )
    if mode_lower in ["scrape", "markdown", "trafilatura"]:
        return EngineDecision(
            engine="scraper",
            mode_name="scrape",
            confidence=1.0,
            reason="Explicit --mode=scrape flag provided.",
            token_cost_profile="ultra-low",
        )
    if mode_lower in ["crawl", "crawl4ai"]:
        return EngineDecision(
            engine="crawler",
            mode_name="crawl",
            confidence=1.0,
            reason="Explicit --mode=crawl flag provided.",
            token_cost_profile="medium",
        )
    if mode_lower in ["map", "sitemap"]:
        return EngineDecision(
            engine="mapper",
            mode_name="map",
            confidence=1.0,
            reason="Explicit --mode=map flag provided.",
            token_cost_profile="ultra-low",
        )
    if mode_lower in ["e2e", "playwright"]:
        return EngineDecision(
            engine="playwright",
            mode_name="e2e",
            confidence=1.0,
            reason="Explicit --mode=e2e flag provided.",
            token_cost_profile="zero",
        )
    if mode_lower in ["agentic", "vision", "browser_use", "browser-use"]:
        return EngineDecision(
            engine="browser_use",
            mode_name="agentic",
            confidence=1.0,
            reason="Explicit --mode=agentic flag provided.",
            token_cost_profile="high",
        )
    if mode_lower in ["hybrid", "stagehand"]:
        return EngineDecision(
            engine="stagehand",
            mode_name="hybrid",
            confidence=1.0,
            reason="Explicit --mode=hybrid flag provided.",
            token_cost_profile="medium",
        )

    # 2. Smart Auto-Detect: Pure Web Search (No URL or intent is a search query)
    if not url or any(intent_lower.startswith(prefix) for prefix in ["search ", "find articles ", "google ", "look up "]):
        if any(kw in intent_lower for kw in SEARCH_KEYWORDS):
            return EngineDecision(
                engine="search",
                mode_name="search",
                confidence=0.95,
                reason="Task is an informational search query. DDGS provides instant ranked links and snippets in <300ms without booting a browser.",
                token_cost_profile="ultra-low",
            )

    # 3. Smart Auto-Detect: Sitemap / Mapping
    if url_lower.endswith(".xml") or any(kw in intent_lower for kw in MAP_KEYWORDS):
        return EngineDecision(
            engine="mapper",
            mode_name="map",
            confidence=0.95,
            reason="Task requires discovering site URLs or sitemap. Mapper extracts all routes in seconds.",
            token_cost_profile="ultra-low",
        )

    # 4. Smart Auto-Detect: Recursive Crawling
    if any(kw in intent_lower for kw in CRAWL_KEYWORDS):
        return EngineDecision(
            engine="crawler",
            mode_name="crawl",
            confidence=0.93,
            reason="Task requires recursive multi-page crawling. Crawl4AI extracts clean Markdown across internal links with depth control.",
            token_cost_profile="medium",
        )

    # 5. Smart Auto-Detect: Clean Article / Text Scraping
    if any(kw in intent_lower for kw in SCRAPE_KEYWORDS):
        return EngineDecision(
            engine="scraper",
            mode_name="scrape",
            confidence=0.92,
            reason="Task requires converting a web page to clean Markdown. Trafilatura extracts core text in <50ms, stripping navigation and ads.",
            token_cost_profile="ultra-low",
        )

    # 6. Smart Auto-Detect: Localhost / App Testing
    is_localhost = bool(re.search(r"://(localhost|127\.0\.0\.1|0\.0\.0\.0)(:\d+)?", url_lower)) or url_lower.startswith("file://")
    if is_localhost:
        return EngineDecision(
            engine="playwright",
            mode_name="e2e",
            confidence=0.95,
            reason=f"Target URL '{url}' is a local development app. Playwright handles deterministic tests.",
            token_cost_profile="zero",
        )

    # 8. Smart Auto-Detect: Hybrid Natural-Language Extraction
    if any(kw in intent_lower for kw in HYBRID_EXTRACT_KEYWORDS):
        return EngineDecision(
            engine="stagehand",
            mode_name="hybrid",
            confidence=0.88,
            reason="Intent involves structured data extraction or semantic DOM observation. Stagehand acts directly into schemas without vision token overhead.",
            token_cost_profile="medium",
        )

    # 9. Smart Auto-Detect: Exploratory / Vision UI Goals
    if any(kw in intent_lower for kw in EXPLORATORY_KEYWORDS):
        return EngineDecision(
            engine="browser_use",
            mode_name="agentic",
            confidence=0.85,
            reason="Task requires autonomous exploration or visual UX journey evaluation. Browser-Use provides vision bounding-box coordination.",
            token_cost_profile="high",
        )

    # 10. Default Fallback: Playwright
    return EngineDecision(
        engine="playwright",
        mode_name="e2e",
        confidence=0.75,
        reason="Defaulting to Playwright for zero token overhead and microsecond deterministic execution. Can escalate to Browser-Use on selector failure.",
        token_cost_profile="zero",
    )


if __name__ == "__main__":
    import sys
    test_url = sys.argv[1] if len(sys.argv) > 1 else ""
    test_intent = sys.argv[2] if len(sys.argv) > 2 else "search latest nextjs features"
    test_mode = sys.argv[3] if len(sys.argv) > 3 else "auto"

    dec = classify_intent(test_url, test_intent, test_mode)
    print(f"Engine: {dec.engine} (mode: {dec.mode_name}, confidence: {dec.confidence})")
    print(f"Reason: {dec.reason}")
    print(f"Profile: Tokens={dec.token_cost_profile}")
