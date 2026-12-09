#!/usr/bin/env python3
"""
core.py - Core Python SDK for 'browser-use' skill.

Provides clean programmatic Python functions returning structured dictionaries.
Exposes these capabilities:
1. run(url, intent, mode, actions, headless, screenshot_path) -> Auto/Tiered execution
2. search(query, max_results) -> Instant SERP web search (<300ms)
3. scrape(url, force_dynamic, headless) -> Firecrawl-grade clean Markdown extraction
4. crawl(url, max_depth, max_pages, output_dir) -> Firecrawl-grade recursive dynamic crawling
5. map(url) -> Domain sitemap and route discovery
"""

import sys
import asyncio
from typing import Dict, Any, List, Optional
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
sys.path.insert(0, str(SKILL_DIR))
sys.path.insert(0, str(SCRIPTS_DIR))

from scripts.router import classify_intent, EngineDecision
from scripts.playwright_engine import run_playwright_task
from scripts.browser_use_engine import run_browser_use_task
from scripts.search_engine import search_web
from scripts.scraper_engine import scrape_url
from scripts.crawler_engine import map_sitemap, crawl_site


def search(query: str, max_results: int = 10) -> Dict[str, Any]:
    """Execute instant web search returning ranked titles, links, and snippets."""
    return search_web(query=query, max_results=max_results)


def scrape(url: str, force_dynamic: bool = False, headless: bool = True) -> Dict[str, Any]:
    """Scrape web page into clean, noise-reduced Markdown (Firecrawl-style)."""
    return asyncio.run(scrape_url(url=url, force_dynamic=force_dynamic, headless=headless))


def crawl(
    url: str,
    max_depth: int = 2,
    max_pages: int = 10,
    output_dir: Optional[str] = None
) -> Dict[str, Any]:
    """Recursively crawl web pages into Markdown datasets using Crawl4AI."""
    return asyncio.run(crawl_site(start_url=url, max_depth=max_depth, max_pages=max_pages, output_dir=output_dir))


def map_routes(url: str) -> Dict[str, Any]:
    """Discover all routes and sitemap links for a domain."""
    return asyncio.run(map_sitemap(url=url))


async def run_browser_task_async(
    url: str,
    intent: str = "",
    mode: str = "auto",
    actions: Optional[List[Dict[str, Any]]] = None,
    headless: bool = True,
    screenshot_path: Optional[str] = None
) -> Dict[str, Any]:
    """Execute browser task asynchronously with smart engine selection."""
    decision = classify_intent(url=url, intent=intent, mode=mode)
    
    result = {
        "status": "success",
        "url": url,
        "intent": intent,
        "engine": decision.engine,
        "mode": decision.mode_name,
        "confidence": decision.confidence,
        "routing_reason": decision.reason,
        "token_profile": decision.token_cost_profile,
    }

    try:
        if decision.engine == "search":
            data = search_web(query=intent, max_results=10)
            result.update(data)
        elif decision.engine == "scraper":
            data = await scrape_url(url=url, headless=headless)
            result.update(data)
        elif decision.engine == "crawler":
            data = await crawl_site(start_url=url, max_depth=2, max_pages=10)
            result.update(data)
        elif decision.engine == "mapper":
            data = await map_sitemap(url=url)
            result.update(data)
        elif decision.engine == "playwright":
            data = await run_playwright_task(
                url=url,
                actions=actions,
                headless=headless,
                screenshot_path=screenshot_path
            )
            result.update(data)
        elif decision.engine == "browser_use":
            data = await run_browser_use_task(
                url=url,
                goal=intent,
                headless=headless,
                allow_model=mode == "agentic"
            )
            result.update(data)
        elif decision.engine == "stagehand":
            data = await run_playwright_task(
                url=url,
                actions=actions,
                headless=headless,
                screenshot_path=screenshot_path
            )
            result.update(data)
            result["engine"] = "stagehand-hybrid"
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)

    return result


def run(
    url: str,
    intent: str = "",
    mode: str = "auto",
    actions: Optional[List[Dict[str, Any]]] = None,
    headless: bool = True,
    screenshot_path: Optional[str] = None
) -> Dict[str, Any]:
    """Synchronous convenience wrapper for run_browser_task_async."""
    return asyncio.run(run_browser_task_async(
        url=url,
        intent=intent,
        mode=mode,
        actions=actions,
        headless=headless,
        screenshot_path=screenshot_path
    ))


if __name__ == "__main__":
    out = run("https://example.com", intent="inspect example domain")
    print(out)
