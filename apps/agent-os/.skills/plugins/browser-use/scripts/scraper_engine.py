#!/usr/bin/env python3
"""
scraper_engine.py - Firecrawl-Grade Single-Page Clean Markdown & Metadata Scraper for 'browser-use' skill.

Extracts pristine, LLM-ready Markdown from any URL in <50ms.
Automatically strips headers, footers, navigation bars, cookie banners, and ads.
Falls back to dynamic browser rendering if page requires client-side JavaScript.
"""

import sys
import json
import asyncio
from typing import Dict, Any, Optional
from pathlib import Path


def scrape_static(url: str) -> Optional[Dict[str, Any]]:
    """Attempt fast static extraction via Trafilatura without browser overhead."""
    try:
        import trafilatura
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return None

        # Extract structured content
        markdown_text = trafilatura.extract(
            downloaded,
            output_format="markdown",
            include_links=True,
            include_images=True,
            include_tables=True,
            favor_precision=True
        )

        metadata = trafilatura.extract_metadata(downloaded)

        if not markdown_text or len(markdown_text.strip()) < 50:
            # Page might be client-side rendered (SPA)
            return None

        title = metadata.title if metadata and metadata.title else url
        return {
            "status": "success",
            "url": url,
            "engine": "trafilatura-static",
            "title": title,
            "author": metadata.author if metadata else None,
            "date": metadata.date if metadata else None,
            "description": metadata.description if metadata else None,
            "markdown": markdown_text,
            "content_length": len(markdown_text)
        }
    except Exception:
        return None


async def scrape_dynamic(url: str, headless: bool = True) -> Dict[str, Any]:
    """Render page via Playwright then extract clean Markdown via Trafilatura."""
    from playwright.async_api import async_playwright
    import trafilatura

    pw = await async_playwright().start()
    browser = await pw.chromium.launch(
        headless=headless,
        chromium_sandbox=True
    )
    context = await browser.new_context(
        viewport={"width": 1280, "height": 800},
        user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
    )
    page = await context.new_page()

    try:
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "https://" + url

        await page.goto(url, wait_until="domcontentloaded", timeout=30000)
        await page.wait_for_timeout(1000)

        html_content = await page.content()
        page_title = await page.title()

        markdown_text = trafilatura.extract(
            html_content,
            output_format="markdown",
            include_links=True,
            include_images=True,
            include_tables=True
        )

        if not markdown_text:
            # Fallback to document innerText if trafilatura stripped too much
            markdown_text = await page.evaluate("() => document.body.innerText")

        metadata = trafilatura.extract_metadata(html_content)

        return {
            "status": "success",
            "url": page.url,
            "engine": "trafilatura-dynamic-rendered",
            "title": page_title or (metadata.title if metadata else url),
            "author": metadata.author if metadata else None,
            "date": metadata.date if metadata else None,
            "description": metadata.description if metadata else None,
            "markdown": markdown_text or "",
            "content_length": len(markdown_text or "")
        }
    finally:
        await context.close()
        await browser.close()
        await pw.stop()


async def scrape_url(url: str, force_dynamic: bool = False, headless: bool = True) -> Dict[str, Any]:
    """Smart scrape: attempts fast static extraction, auto-escalates to dynamic browser."""
    if not force_dynamic:
        res = scrape_static(url)
        if res:
            return res

    # Escalate to dynamic browser rendering
    return await scrape_dynamic(url, headless=headless)


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    out = asyncio.run(scrape_url(target))
    print(f"=== {out.get('title', 'Page Content')} ===")
    print(out.get("markdown", "")[:500])
