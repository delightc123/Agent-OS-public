#!/usr/bin/env python3
"""
cli.py - Unified Command Line Interface for 'browser-use' skill.

Supports 7 Specialized Execution Engines:
1. Playwright (Deterministic E2E, fast DOM manipulation, forms)
2. Browser-Use (Autonomous vision goal navigation, tagged bounding boxes)
4. Stagehand (Natural language act / extract / observe)
5. Search (Instant DuckDuckGo SERP queries in <300ms)
6. Scraper (Firecrawl-style single-page clean Markdown extraction via Trafilatura)
7. Crawler (Firecrawl-style recursive dynamic crawling via Crawl4AI)
8. Mapper (Fast domain sitemap / route discovery)
"""

import sys
import json
import argparse
import asyncio
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
sys.path.insert(0, str(SKILL_DIR))
sys.path.insert(0, str(SCRIPTS_DIR))

from scripts.router import classify_intent
from scripts.playwright_engine import run_playwright_task
from scripts.browser_use_engine import run_browser_use_task
from scripts.search_engine import search_web
from scripts.scraper_engine import scrape_url
from scripts.crawler_engine import map_sitemap, crawl_site


def parse_action(act_str: str) -> dict:
    parts = act_str.strip().split(maxsplit=2)
    verb = parts[0].lower()
    if verb == "click" and len(parts) > 1:
        return {"action": "click", "target": parts[1]}
    elif verb == "fill" and len(parts) > 2:
        return {"action": "fill", "target": parts[1], "value": parts[2].strip("\"'")}
    elif verb == "scroll":
        dir_val = parts[1] if len(parts) > 1 else "down"
        return {"action": "scroll", "direction": dir_val}
    elif verb == "screenshot":
        path_val = parts[1] if len(parts) > 1 else "screenshot.png"
        return {"action": "screenshot", "path": path_val}
    return {"action": "unknown", "raw": act_str}


async def main_async(args):
    # Detect Positional Subcommands
    command = getattr(args, "command", None)

    # 1. Search Subcommand
    if command == "search" or args.search:
        q = args.query if command == "search" else args.search
        res = search_web(query=q, max_results=args.limit or 10)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(res["markdown"])
        return

    # 2. Scrape Subcommand (Firecrawl single-page markdown)
    if command == "scrape" or args.mode == "scrape":
        target_url = args.target if command == "scrape" else args.url
        res = await scrape_url(url=target_url, force_dynamic=args.dynamic, headless=not args.headed)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"=== {res.get('title', 'Extracted Page')} ===")
            print(f"URL: {res.get('url')}")
            print(f"Engine: {res.get('engine')}\n")
            print("--- Clean Markdown Content ---")
            print(res.get("markdown", "")[:4000])
        return

    # 3. Crawl Subcommand (Firecrawl recursive crawl)
    if command == "crawl" or args.mode == "crawl":
        target_url = args.target if command == "crawl" else args.url
        res = await crawl_site(
            start_url=target_url,
            max_depth=args.depth or 2,
            max_pages=args.limit or 10,
            output_dir=args.output_dir
        )
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"=== Crawled {res['pages_crawled']} Pages from {res['start_url']} ===")
            for p in res["pages"]:
                print(f"  [{p['depth']}] {p['title']} ({p['url']}) - {p['content_length']} chars")
            if res.get("output_directory"):
                print(f"\n📂 Saved markdown files to: {res['output_directory']}")
        return

    # 4. Map Subcommand (Sitemap discovery)
    if command == "map" or args.mode == "map":
        target_url = args.target if command == "map" else args.url
        res = await map_sitemap(url=target_url)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"=== Domain Map: {res['domain']} ===")
            print(f"Sitemap Found: {res.get('sitemap_url') or 'None (extracted from root)'}")
            print(f"Total URLs Discovered: {res['total_urls']}\n")
            for u in res["urls"][:20]:
                print(f"  - {u}")
        return

    # 5. Full Browser Execution with Smart Auto-Detect Router
    url_target = getattr(args, "url", None)
    if not url_target:
        print("Error: Target URL required. Use --url <url> or pass a subcommand (search, scrape, crawl, map).", file=sys.stderr)
        sys.exit(1)

    decision = classify_intent(url=url_target, intent=args.intent, mode=args.mode)

    if not args.json:
        print(f"┌─ 🌐 Browser Use: Engine Selected ─────────────────────────┐")
        print(f"│ Target URL:  {url_target}")
        print(f"│ Task Intent: {args.intent}")
        print(f"│ Engine:      {decision.engine.upper()} (mode: {decision.mode_name})")
        print(f"│ Rationale:   {decision.reason}")
        print(f"│ Tokens:      {decision.token_cost_profile.upper()}")
        print(f"└──────────────────────────────────────────────────────────┘\n")

    parsed_actions = [parse_action(a) for a in (args.action or [])]
    result = {
        "status": "success",
        "url": url_target,
        "intent": args.intent,
        "mode": decision.mode_name,
        "engine": decision.engine,
        "routing_reason": decision.reason
    }

    try:
        if decision.engine == "search":
            data = search_web(query=args.intent, max_results=10)
            result.update(data)
        elif decision.engine == "scraper":
            data = await scrape_url(url=url_target, force_dynamic=args.dynamic, headless=not args.headed)
            result.update(data)
        elif decision.engine == "crawler":
            data = await crawl_site(start_url=url_target, max_depth=args.depth or 2, max_pages=args.limit or 10)
            result.update(data)
        elif decision.engine == "mapper":
            data = await map_sitemap(url=url_target)
            result.update(data)
        elif decision.engine == "playwright":
            data = await run_playwright_task(
                url=url_target,
                actions=parsed_actions,
                headless=not args.headed,
                screenshot_path=args.screenshot
            )
            result.update(data)
        elif decision.engine == "browser_use":
            data = await run_browser_use_task(
                url=url_target,
                goal=args.intent,
                headless=not args.headed,
                allow_model=args.mode == "agentic"
            )
            result.update(data)
        elif decision.engine == "stagehand":
            data = await run_playwright_task(
                url=url_target,
                actions=parsed_actions,
                headless=not args.headed,
                screenshot_path=args.screenshot
            )
            result.update(data)
            result["engine"] = "stagehand-hybrid"
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)

    # Output Formatting
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["status"] == "error":
            print(f"❌ Execution Error: {result['error']}", file=sys.stderr)
            sys.exit(1)

        print(f"=== Page Title: {result.get('title', 'N/A')} ===")
        print(f"=== Current URL: {result.get('url', url_target)} ===\n")

        if result.get("tree"):
            print("--- Pruned Accessibility Map (Token Optimized) ---")
            print(result["tree"])
            print("--------------------------------------------------\n")
        elif result.get("markdown"):
            print("--- Extracted Clean Markdown ---")
            print(result["markdown"][:2000])
            print("--------------------------------\n")

        if result.get("screenshot"):
            print(f"📸 Screenshot saved to: {result['screenshot']}")
        if result.get("actions_executed"):
            print(f"✅ Actions Executed: {len(result['actions_executed'])}")


def main():
    parser = argparse.ArgumentParser(description="Unified Browser Use CLI for AI Agents")
    subparsers = parser.add_subparsers(dest="command", help="Specialized subcommands")

    # Subcommand: search
    search_p = subparsers.add_parser("search", help="Instant web search without booting browser")
    search_p.add_argument("query", help="Search query string")
    search_p.add_argument("--limit", type=int, default=10, help="Number of results (default 10)")
    search_p.add_argument("--json", action="store_true", help="Output JSON")

    # Subcommand: scrape
    scrape_p = subparsers.add_parser("scrape", help="Firecrawl-style single-page clean Markdown extraction")
    scrape_p.add_argument("target", help="Target URL to scrape")
    scrape_p.add_argument("--dynamic", action="store_true", help="Force dynamic browser rendering")
    scrape_p.add_argument("--headed", action="store_true", help="Show browser window")
    scrape_p.add_argument("--json", action="store_true", help="Output JSON")

    # Subcommand: crawl
    crawl_p = subparsers.add_parser("crawl", help="Firecrawl-style recursive dynamic crawling")
    crawl_p.add_argument("target", help="Root URL to begin crawling")
    crawl_p.add_argument("--depth", type=int, default=2, help="Crawl depth (default 2)")
    crawl_p.add_argument("--limit", type=int, default=10, help="Max pages (default 10)")
    crawl_p.add_argument("--output-dir", help="Directory to save crawled markdown files")
    crawl_p.add_argument("--json", action="store_true", help="Output JSON")

    # Subcommand: map
    map_p = subparsers.add_parser("map", help="Domain sitemap & route discovery")
    map_p.add_argument("target", help="Target domain or sitemap URL")
    map_p.add_argument("--json", action="store_true", help="Output JSON")

    # Root flags (for direct automation)
    parser.add_argument("--url", help="Target URL for browser automation")
    parser.add_argument("--intent", default="", help="Natural language goal or task intent")
    parser.add_argument("--search", help="Alternative flag for instant web search")
    parser.add_argument("--mode", default="auto", choices=["auto", "e2e", "agentic", "hybrid", "search", "scrape", "crawl", "map"],
                        help="Engine mode (default: auto)")
    parser.add_argument("--headed", action="store_true", help="Launch visible browser window")
    parser.add_argument("--dynamic", action="store_true", help="Force dynamic browser rendering for scrape")
    parser.add_argument("--screenshot", default=None, help="Save screenshot to file path")
    parser.add_argument("--action", action="append", help="Batch action: 'click e1', 'fill e2 text'")
    parser.add_argument("--depth", type=int, default=2, help="Crawl depth")
    parser.add_argument("--limit", type=int, default=10, help="Max items / results")
    parser.add_argument("--output-dir", help="Output directory for crawl results")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")

    args = parser.parse_args()
    asyncio.run(main_async(args))


if __name__ == "__main__":
    main()
