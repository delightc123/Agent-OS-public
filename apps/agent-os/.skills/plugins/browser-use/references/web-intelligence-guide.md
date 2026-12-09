# Web Intelligence & Research Guide (Search, Scrape, Crawl, Map)

> **Core Metric**: Web research shouldn't force heavy browser rendering for simple informational queries or static article extraction. This guide details the 4 specialized research engines that turn `browser-use` into a complete, Firecrawl-grade intelligence suite.

---

## 1. Engine Capabilities Overview

| Command / Mode | Technology | Speed | Best For | Output Format |
| :--- | :--- | :--- | :--- | :--- |
| **`search <query>`** | `ddgs` (DuckDuckGo SERP) | **<300ms** | Instant web queries, finding relevant links | Top 10 ranked links + snippets (Markdown / JSON) |
| **`scrape <url>`** | `trafilatura` (+ Playwright fallback) | **<50ms** | Single-page article extraction, docs, blog posts | Noise-free clean Markdown & page metadata |
| **`crawl <url>`** | `crawl4ai` + Playwright | **~1-3s** / page | Recursive documentation & full site scraping | Structured Markdown datasets per page |
| **`map <url>`** | Sitemap / Robots Parser | **<2s** | Discovering all routes and indexed pages on a domain | Array of all internal URLs (up to thousands) |

---

## 2. Command Reference

### A. Instant Web Search
Queries search backends directly without booting a browser instance:
```bash
browser-use search "latest Supabase auth patterns" --limit 5
```
Or machine-readable JSON:
```bash
browser-use search "Claude Sonnet release" --json
```

### B. Firecrawl-Grade Clean Scraping (`scrape`)
Strips headers, footers, navigation bars, cookie banners, and ads, returning pure LLM-ready Markdown:
```bash
browser-use scrape "https://example.com/blog/my-post"
```
If a page requires client-side JavaScript execution (Next.js/React SPA), pass `--dynamic`:
```bash
browser-use scrape "https://spa-app.com" --dynamic
```

### C. Firecrawl-Grade Recursive Crawling (`crawl`)
Walks internal domain links up to a depth limit, converting each page to Markdown:
```bash
browser-use crawl "https://docs.example.com" --depth 2 --limit 15 --output-dir "/tmp/docs_dataset"
```

### D. Sitemap & Route Discovery (`map`)
Extracts all URLs from `sitemap.xml` or `robots.txt`:
```bash
browser-use map "https://crawlee.dev"
```

---

## 3. Decision Heuristic for Agents

```mermaid
flowchart TD
    Task["Agent Intent"] --> Decision{"What does the task need?"}
    Decision -->|Find information / URLs across the web| S["🔍 search: browser-use search '<query>'"]
    Decision -->|Extract clean text from a single article/page| SC["📄 scrape: browser-use scrape '<url>'"]
    Decision -->|Crawl an entire docs tree or multiple subpages| CR["🕸️ crawl: browser-use crawl '<url>' --depth 2"]
    Decision -->|Find all page routes on a domain| M["🗺️ map: browser-use map '<domain>'"]
    Decision -->|Fill forms, click buttons, or test UI| I["🎭 interact: browser-use --url '<url>' --action '...'"]
```
