#!/usr/bin/env python3
"""
crawler_engine.py - Firecrawl-Grade Recursive Crawler & Sitemap Mapper for 'browser-use' skill.

Built on Crawl4AI + Playwright:
- Recursively crawls entire documentation sites or web apps with depth limits
- Discovers and parses sitemaps (/sitemap.xml) in seconds
- Converts every crawled page into clean, noise-reduced Markdown
"""

import os
import sys
import json
import asyncio
import urllib.parse
from typing import Dict, Any, List, Set, Optional
from pathlib import Path

os.environ["CRAWL4AI_NO_CLOUD_NOTICE"] = "1"


async def map_sitemap(url: str) -> Dict[str, Any]:
    """Discover all URLs on a domain via sitemap.xml or robots.txt."""
    import urllib.request
    import xml.etree.ElementTree as ET

    parsed = urllib.parse.urlparse(url)
    base_url = f"{parsed.scheme}://{parsed.netloc}"
    sitemap_candidates = [
        f"{base_url}/sitemap.xml",
        f"{base_url}/sitemap_index.xml",
        f"{base_url}/sitemap-index.xml",
        f"{base_url}/robots.txt"
    ]

    discovered_urls: Set[str] = set()
    found_sitemap = None

    for candidate in sitemap_candidates:
        try:
            req = urllib.request.Request(
                candidate,
                headers={"User-Agent": "Mozilla/5.0 (compatible; AgentOS-Crawler/1.0)"}
            )
            with urllib.request.urlopen(req, timeout=8) as response:
                content = response.read().decode("utf-8", errors="ignore")
                
                if "xml" in candidate or "<urlset" in content or "<sitemapindex" in content:
                    found_sitemap = candidate
                    try:
                        root = ET.fromstring(content)
                        for elem in root.iter():
                            if elem.tag.endswith("loc") and elem.text:
                                loc = elem.text.strip()
                                if loc.endswith(".xml"):
                                    # Nested sitemap
                                    continue
                                discovered_urls.add(loc)
                    except Exception:
                        pass
                    if discovered_urls:
                        break
                elif "robots.txt" in candidate:
                    for line in content.splitlines():
                        if line.lower().startswith("sitemap:"):
                            parts = line.split(":", 1)
                            if len(parts) > 1:
                                sm = parts[1].strip()
                                # Recursive check can be added
                                pass
        except Exception:
            continue

    url_list = sorted(list(discovered_urls))
    return {
        "status": "success",
        "domain": parsed.netloc,
        "base_url": base_url,
        "sitemap_url": found_sitemap,
        "total_urls": len(url_list),
        "urls": url_list[:100]  # First 100 for token efficiency
    }


async def crawl_site(
    start_url: str,
    max_depth: int = 2,
    max_pages: int = 10,
    output_dir: Optional[str] = None
) -> Dict[str, Any]:
    """Recursively crawl web pages using Crawl4AI into clean Markdown datasets."""
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig, CacheMode

    if not start_url.startswith("http://") and not start_url.startswith("https://"):
        start_url = "https://" + start_url

    parsed_start = urllib.parse.urlparse(start_url)
    start_domain = parsed_start.netloc

    config = CrawlerRunConfig(
        cache_mode=CacheMode.BYPASS,
        word_count_threshold=10,
        exclude_external_links=True
    )

    visited_pages: List[Dict[str, Any]] = []
    queue: List[tuple[str, int]] = [(start_url, 0)]
    seen_urls: Set[str] = {start_url}

    out_path = Path(output_dir).resolve() if output_dir else None
    if out_path:
        out_path.mkdir(parents=True, exist_ok=True)

    async with AsyncWebCrawler() as crawler:
        while queue and len(visited_pages) < max_pages:
            current_url, depth = queue.pop(0)
            
            try:
                res = await crawler.arun(url=current_url, config=config)
                if not res.success:
                    continue

                page_title = res.metadata.get("title", current_url) if res.metadata else current_url
                clean_markdown = res.markdown or ""

                page_data = {
                    "url": current_url,
                    "depth": depth,
                    "title": page_title,
                    "content_length": len(clean_markdown),
                    "markdown_preview": clean_markdown[:400]
                }

                # Save to file if output_dir provided
                if out_path:
                    slug = urllib.parse.urlparse(current_url).path.strip("/").replace("/", "_") or "index"
                    file_name = f"{len(visited_pages) + 1:02d}_{slug[:50]}.md"
                    target_file = out_path / file_name
                    target_file.write_text(f"# {page_title}\n\nSource: {current_url}\n\n{clean_markdown}", encoding="utf-8")
                    page_data["saved_to"] = str(target_file)

                visited_pages.append(page_data)

                # Queue internal links if within depth limit
                if depth < max_depth:
                    internal_links = res.links.get("internal", []) if hasattr(res, "links") and res.links else []
                    for link_obj in internal_links:
                        link_url = link_obj.get("href") if isinstance(link_obj, dict) else str(link_obj)
                        if link_url:
                            # Normalize
                            full_link = urllib.parse.urljoin(current_url, link_url).split("#")[0]
                            parsed_link = urllib.parse.urlparse(full_link)
                            if parsed_link.netloc == start_domain and full_link not in seen_urls:
                                seen_urls.add(full_link)
                                queue.append((full_link, depth + 1))
                                if len(queue) + len(visited_pages) >= max_pages * 2:
                                    break
            except Exception:
                continue

    return {
        "status": "success",
        "start_url": start_url,
        "pages_crawled": len(visited_pages),
        "max_depth": max_depth,
        "output_directory": str(out_path) if out_path else None,
        "pages": visited_pages
    }


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    mode_arg = sys.argv[2] if len(sys.argv) > 2 else "map"
    
    if mode_arg == "map":
        out = asyncio.run(map_sitemap(target))
        print(f"Domain: {out['domain']} (Found {out['total_urls']} URLs in sitemap)")
        for u in out['urls'][:10]:
            print(f"  - {u}")
    else:
        out = asyncio.run(crawl_site(target, max_pages=3))
        print(f"Crawled {out['pages_crawled']} pages from {out['start_url']}")
