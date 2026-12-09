# Metadata & Frontmatter Specification

Standardized YAML frontmatter for technical documentation. Enables zero-latency grep discovery, automated agent indexing, and clean cross-document linking across single repos and monorepos.

---

## 1. Core Frontmatter Schema

Every internal engineering document authored using this standard (specs, ADRs, audits, research notes, plans, `.memory/`, `.rules/`) MUST begin with a structured YAML frontmatter block at the very top of the file (lines 1 to N, delimited by `---`).

> [!IMPORTANT]
> **README Exemption**: Do **NOT** add YAML frontmatter to `README.md` or `.readme/*.readme.md` files. GitHub, npmjs.com, and PyPI render top-of-file YAML frontmatter as a visible table at the top of the page. Always start README files directly with the H1 title or hero section.

```yaml
---
title: "Document Title"
description: "Concise 1-2 sentence executive summary of what this document covers and why it exists."
date: "YYYY-MM-DD"
last_updated: "YYYY-MM-DD"
author: "Author Name or Agent Identity"
category: "research" # Allowed: research | spec | adr | audit | guide | meeting | post-mortem
status: "approved" # Allowed: draft | in-review | approved | deprecated
tags:
  - "domain"
  - "feature"
  - "technology"
target_audience: "backend-engineers" # Optional: engineers | architects | leadership | public
related_documents: # Optional: relative links to dependent or related docs
  - "path/to/spec.md"
  - "path/to/adr.md"
---
```

---

## 2. Field Definitions & Invariants

| Field | Type | Required? | Rules & Constraints |
| :--- | :--- | :---: | :--- |
| `title` | `string` | **Mandatory** | Clear, noun-first or system-first title. Max 80 characters. |
| `description` | `string` | **Mandatory** | 1–2 sentences high-signal summary. Never generic ("Notes on stuff"). |
| `date` | `string (ISO)` | **Mandatory** | Creation date in `YYYY-MM-DD` format. |
| `last_updated` | `string (ISO)` | **Mandatory** | Date of most recent revision in `YYYY-MM-DD` format. |
| `author` | `string` | **Mandatory** | Name of engineer or agent persona (e.g. `Sully (Lead Systems Architect)`). |
| `category` | `enum` | **Mandatory** | One of: `research`, `spec`, `adr`, `audit`, `guide`, `meeting`, `post-mortem`. |
| `status` | `enum` | **Mandatory** | One of: `draft`, `in-review`, `approved`, `deprecated`. |
| `tags` | `string[]` | **Mandatory** | 3–6 lowercase hyphenated keywords. Essential for subagent search. |
| `target_audience`| `string` | *Optional* | Intended reader: `engineers`, `frontend`, `leadership`, `devops`. |
| `related_documents`| `string[]`| *Optional* | Array of relative markdown links to upstream or downstream specs. |

---

## 3. Standard Category Taxonomy

Use only these standard categories to ensure deterministic filtering across the codebase:

- `research`: Exploratory research, library benchmarks, competitive analysis, proofs of concept.
- `spec`: Technical design documents (RFCs), API contracts, system architecture proposals.
- `adr`: Architecture Decision Records documenting a specific choice, tradeoffs, and rationale.
- `audit`: Codebase reviews, security gap analyses, performance profiling reports.
- `guide`: Operational playbooks, runbooks, onboarding walkthroughs, setup guides.
- `meeting`: Structured meeting notes, design syncs, stakeholder alignments.
- `post-mortem`: Incident analysis, root cause investigations, remediation action items.

---

## 4. Agent Retrieval & Grep Recipes

Standardized frontmatter allows subagents and tools (`grep_search`, shell scripts) to discover, group, and query documentation in milliseconds without opening or reading every file.

### Finding All Documents by Topic Tag
```bash
# Grep for documents tagged with 'supabase'
grep_search Query="tags:.*supabase" SearchPath="docs/"
```

### Finding All Architecture Decision Records (ADRs)
```bash
# Filter specifically for ADR category
grep_search Query="category:.*adr" SearchPath="docs/"
```

### Finding Approved Production Specs
```bash
# Locate specifications that are officially approved
grep_search Query="status:.*approved" SearchPath="docs/specs/"
```

### Finding Recent Work in a Year/Month
```bash
# Find documents updated in September 2026
grep_search Query="last_updated:.*2026-09" SearchPath="docs/"
```

---

## 5. Anti-Patterns to Avoid

- ❌ **Unstructured Comments**: Putting metadata in arbitrary HTML comments (`<!-- author: Sully -->`). Always use YAML frontmatter so YAML parsers, SSGs (Astro, Next.js, VitePress), and search tools can parse it natively.
- ❌ **Vague Descriptions**: Writing `description: "Work on auth"`. Write `description: "OAuth 2.0 PKCE migration and token refresh flow for React Native and Web clients."`
- ❌ **Too Many Tags**: Adding 20 tags. Keep it between 3 and 6 precise, domain-relevant tags.
- ❌ **Inconsistent Dates**: Mixing `09/23/2026` or `23rd Sept`. Strictly enforce `YYYY-MM-DD`.
