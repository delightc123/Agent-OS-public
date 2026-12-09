# Engine Routing Guide

> **Core Philosophy**: No single browser automation engine fits every task. Each engine in the `browser-use` suite addresses a specific trade-off between **execution latency**, **token cost**, **layout resilience**, and **bot evasion**.

---

## 1. Engine Comparison Overview (8 Specialized Engines)

| Engine | Primary Strength | Weakness | Token Overhead | Default Trigger Scenarios |
| :--- | :--- | :--- | :--- | :--- |
| **Search** (`ddgs`) | Instant SERP query (<300ms) | No browser DOM execution | **Ultra-Low** | Informational queries, finding links across the web |
| **Scraper** (`trafilatura`) | Clean article Markdown in <50ms | Single-page only | **Ultra-Low** | Reading blogs, articles, and documentation pages |
| **Crawler** (`crawl4ai`) | Recursive multi-page dynamic crawl | Slower than static fetch | **Medium** | Documentation crawling, full-site knowledge extraction |
| **Mapper** (`sitemap`) | Instant domain URL discovery | Metadata only | **Ultra-Low** | Exploring site structure, finding all indexed routes |
| **Playwright** | Microsecond DOM execution, forms | Brittle to dynamic layout shifts | **Zero** (Pure DOM) | Local dev apps (`localhost`), CI/CD tests, form filling |
| **Stagehand** | Natural language `act()`, `extract()` | Requires LLM for intent | **Low to Medium** | Structured data extraction, resilient selectors |
| **Browser-Use** | Vision-grounded autonomous navigation | Token-heavy | **High** (Multimodal) | Open-ended exploration, visual UX audits |

---

## 2. Smart Auto-Detect Routing Rules

When invoking the CLI with `--mode=auto`, the router classifies tasks based on three heuristics:

### Rule 1: Search Queries -> `Search`
- **Pattern**: Queries starting with `search `, `find articles `, `google `, `look up `, or when no URL is provided.
- **Action**: Queries search backends directly in <300ms.

### Rule 2: Single-Page Text Extraction -> `Scraper`
- **Pattern**: Intents mentioning `scrape article`, `clean markdown`, `read post`, `extract text`.
- **Action**: Runs Trafilatura to output clean Markdown without header/footer noise.

### Rule 3: Recursive Site / Docs Scraping -> `Crawler`
- **Pattern**: Intents mentioning `crawl`, `crawl docs`, `recursively scrape`, `scrape all subpages`.
- **Action**: Launches Crawl4AI to walk internal links and convert pages into Markdown datasets.

### Rule 4: Domain Route Discovery -> `Mapper`
- **Pattern**: URLs ending in `.xml` or intents mentioning `map`, `sitemap`, `list all urls`.
- **Action**: Parses `sitemap.xml` and `robots.txt` in seconds.

### Rule 5: Localhost & Development Servers -> `Playwright`
- **Pattern**: `localhost:*`, `127.0.0.1:*`, `0.0.0.0:*`, `*.local`, `file://*`
- **Action**: Playwright deterministic DOM assertions with zero token cost.

### Rule 7: Structured Extraction & Semantic Interaction -> `Stagehand`
- **Pattern**: Intents mentioning `extract schema`, `extract json`, `pull table`, `observe options`.
- **Action**: Stagehand direct schema extraction.

### Rule 8: Visual UX Audits & Open-Ended Goals -> `Browser-Use`
- **Pattern**: Intents mentioning `explore`, `browse around`, `look around`, `visual audit`, `ux audit`.
- **Action**: Browser-Use visual coordinate bounding boxes (`[1]`, `[2]`).
