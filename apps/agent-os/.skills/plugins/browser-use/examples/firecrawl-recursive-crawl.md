# Example: Firecrawl-Grade Recursive Crawl & Sitemap Mapping

## Scenario
An agent needs to crawl an entire open-source documentation website or product catalog to create a comprehensive knowledge base in Markdown.

---

## 1. Step 1: Discover All Pages on Domain (Sitemap Mapping)

```bash
.skills/plugins/browser-use/bin/browser-use \
  map "https://crawlee.dev"
```

### Output:
```text
=== Domain Map: crawlee.dev ===
Sitemap Found: https://crawlee.dev/sitemap.xml
Total URLs Discovered: 3878

  - https://crawlee.dev/
  - https://crawlee.dev/docs/quick-start
  - https://crawlee.dev/docs/guides/configuration
  - https://crawlee.dev/blog
```

---

## 2. Step 2: Recursively Crawl Documentation into Markdown Files

```bash
.skills/plugins/browser-use/bin/browser-use \
  crawl "https://crawlee.dev/docs/quick-start" \
  --depth 2 \
  --limit 5 \
  --output-dir "/tmp/crawlee_docs"
```

### Output:
```text
=== Crawled 5 Pages from https://crawlee.dev/docs/quick-start ===
  [0] Quick Start | Crawlee (https://crawlee.dev/docs/quick-start) - 3410 chars
  [1] Setting Up | Crawlee (https://crawlee.dev/docs/guides/setup) - 4120 chars
  [2] Configuration | Crawlee (https://crawlee.dev/docs/guides/config) - 2980 chars

📂 Saved markdown files to: /tmp/crawlee_docs
```

Each page is saved as a clean `.md` file with headers, code snippets, and stripped navigation clutter.
