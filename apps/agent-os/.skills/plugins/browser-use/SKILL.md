---
name: browser-use
description: Test web interfaces, inspect accessible page elements, run deterministic browser interactions, search the web, extract pages to Markdown, crawl related pages, and map sitemaps. Use for local app verification and permitted navigation or extraction.
---

# Browser Use

Run the CLI from your Agent OS workspace. It uses Playwright for deterministic checks, DDGS for web search, Trafilatura for article extraction, and Crawl4AI for bounded crawls. The optional agentic mode can use a configured model provider for a user-authorized browser task.

## Setup

Install Python 3.12 or newer and make `uv` available on your PATH. The shell launcher prepares its own Python environment and Chromium browser cache. For a manual setup, install `requirements.txt` in a virtual environment, run `python -m playwright install chromium`, and invoke `cli.py` with that environment's Python.

```sh
.skills/plugins/browser-use/bin/browser-use --url http://localhost:3000 --mode e2e
.skills/plugins/browser-use/bin/browser-use search "Next.js App Router documentation" --limit 5
.skills/plugins/browser-use/bin/browser-use scrape https://example.org
.skills/plugins/browser-use/bin/browser-use crawl https://example.org --depth 1 --limit 5
.skills/plugins/browser-use/bin/browser-use map https://example.org
```

For interactions, inspect the page first and pass the relevant selector or element reference to `--action`. Use `--screenshot` to capture the final page and `--json` when consuming the result in another script.

## Guides

| File | Use |
| --- | --- |
| [Engine routing](references/engine-routing-guide.md) | Choose the appropriate browser or extraction mode. |
| [Web intelligence](references/web-intelligence-guide.md) | Search, scrape, crawl, and map websites. |
| [Token efficiency](references/token-efficiency-guide.md) | Work with compact page snapshots and actions. |
| [Environment setup](references/self-healing-doctor-guide.md) | Understand automatic dependency preparation and troubleshooting. |
| [Form test](examples/e2e-form-submit.md) | Execute a local form test. |
| [Visual audit](examples/visual-ui-ux-audit.md) | Review a web page or product flow. |
