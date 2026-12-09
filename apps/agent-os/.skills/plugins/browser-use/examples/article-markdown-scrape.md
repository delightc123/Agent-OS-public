# Example: Lightning Article & Documentation Scraping

## Scenario
An agent needs to extract the complete contents of a blog post, article, or documentation page in clean Markdown without copying HTML boilerplate, navigation bars, or ads.

---

## 1. Execution Command

```bash
.skills/plugins/browser-use/bin/browser-use \
  scrape "https://example.com/blog/scaling-postgres"
```

### Output:
```text
=== Scaling Postgres: Read Replicas & Connection Pooling ===
URL: https://example.com/blog/scaling-postgres
Engine: trafilatura-static

--- Clean Markdown Content ---
When scaling a relational database like PostgreSQL, connection pooling and read replicas form the primary defense against connection saturation...

### Connection Pooling with PgBouncer
PgBouncer maintains a pool of open database connections...
```

Execution takes **<50ms** with zero browser boot time. If client-side JavaScript rendering is required, add `--dynamic`.
