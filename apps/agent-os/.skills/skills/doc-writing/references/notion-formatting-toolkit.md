# Notion-Tier Rich Formatting Toolkit

A curated toolkit of rich, executive-grade formatting techniques that give Markdown documents the visual polish of high-end Notion workspaces, Stripe technical documentation, and Apple engineering whitepapers.

---

## 1. Contextual Callout Alerts (GFM Alerts)

Never use boring generic blockquotes for critical warnings. Use standard GitHub-Flavored Markdown alerts.

### Supported Alert Types:

```markdown
> [!NOTE]
> Explains background context, operational nuances, or architectural history.

> [!TIP]
> Pro-tips, performance optimizations, shortcuts, and developer workflow boosts.

> [!IMPORTANT]
> Non-negotiable requirements, design invariants, and mandatory protocols.

> [!WARNING]
> Breaking changes, footguns, performance traps, and deprecation notices.

> [!CAUTION]
> High-risk actions, irreversible state mutations, and financial or security hazards.
```

### Formatting Rules for Alerts:
- Keep alerts focused (1–3 sentences).
- Never nest alerts inside other alerts.
- Place alerts immediately after the section header or right before the dangerous action.

---

## 2. Accordions & Collapsible Sections (`<details>`)

Use `<details><summary>` to collapse large payloads, verbose logs, stack traces, and reference schemas. This prevents token context clutter and keeps pages readable.

### Standard Collapsible Block:

```html
<details>
<summary><b>🔍 View Full Ledger Journal Schema (JSON)</b></summary>

```json
{
  "journal_id": "jrn_992182",
  "posted_at": "2026-09-23T18:00:00Z",
  "entries": [
    { "account": "investor_wallet", "delta_cents": -500000 },
    { "account": "fund_trader_allocation", "delta_cents": 500000 }
  ]
}
```

</details>
```

### Collapsible Trace / Debug Logs:

```html
<details>
<summary><b>⚠️ View Vitest Security Failure Trace (3 test cases)</b></summary>

```text
FAIL apps/admin/test/rls-bypass.test.ts
  ✕ RLS blocks anonymous read on trader_limits (4ms)
  ✕ Service role rejects unencrypted token dispatch (2ms)
```

</details>
```

---

## 3. Executive KPI & Metric Stat Cards

Notion-style dashboard metric cards rendered natively using aligned Markdown tables.

```markdown
| Total Capital Monitored | Active Traders | Current Platform Drawdown | System Health |
| :---: | :---: | :---: | :---: |
| **$14.8M** | **42** | **-1.4%** 🟢 | **99.99%** 🟢 |
| *+12% vs last month* | *3 pending onboard* | *Max threshold: -5.0%* | *Zero incidents in 90d* |
```

Renders as:

| Total Capital Monitored | Active Traders | Current Platform Drawdown | System Health |
| :---: | :---: | :---: | :---: |
| **$14.8M** | **42** | **-1.4%** 🟢 | **99.99%** 🟢 |
| *+12% vs last month* | *3 pending onboard* | *Max threshold: -5.0%* | *Zero incidents in 90d* |

---

## 4. Breadcrumbs & Table of Contents (TOC)

### Top-of-Page Breadcrumbs
Place at the top of the file right after the frontmatter:

```markdown
`Platform` / `Financial Core` / `Ledger Engine` / **`RFC-042: Journal Immutability`**
```

### Anchor-Linked Table of Contents
For documents exceeding 100 lines:

```markdown
## Table of Contents
- [1. Executive Summary](#1-executive-summary)
- [2. System Topology & ERD](#2-system-topology--erd)
- [3. Financial Ledger Invariants](#3-financial-ledger-invariants)
- [4. Rollout & Migration Plan](#4-rollout--migration-plan)
- [5. Verification & Audit Results](#5-verification--audit-results)
```

---

## 5. Checklists & Task Boards

Use GFM Task Lists for phase checklists, security audits, and implementation tracking.

```markdown
### Verification Checklist
- [x] Schema migration applied to local Supabase instance
- [x] Row Level Security (RLS) policies verified with non-admin JWT
- [ ] Concurrency stress test executed (1,000 req/sec)
- [ ] Telegram alert webhook integrated and tested
```

---

## 6. Micro-Typography & Inline Highlights

Enhance technical precision with inline HTML tags:

| Style | Syntax | Output Example | Best For |
| :--- | :--- | :--- | :--- |
| **Highlight** | `<mark>token</mark>` | <mark style="background:#fef08a; padding: 2px 4px; border-radius: 3px;">CRITICAL_KEY</mark> | Drawing immediate focus to critical constants |
| **Keyboard** | `<kbd>Ctrl</kbd> + <kbd>C</kbd>` | <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd> | Command shortcuts, IDE keybindings |
| **Strikethrough** | `~~deprecatedMethod()~~` | ~~`getUserBalance()`~~ ➔ `getAccountBalance()` | Deprecations, migrations |
| **Subscript** | `CO<sub>2</sub>` | CO<sub>2</sub>, H<sub>2</sub>O | Formulas, chemicals |
| **Superscript** | `O(N<sup>2</sup>)` | O(N<sup>2</sup>), 2<sup>64</sup> | Computational complexity, exponents |

---

## 7. Visual Progress Meters & Status Bars

Portable text-based progress bars for migration statuses, sprint progress, and task completion:

```markdown
### Migration Phase Completion
- **Database Schema**: `[██████████]` 100% (Completed)
- **RLS Policy Audit**: `[████████░░]` 80% (In Review)
- **Frontend Integration**: `[████░░░░░░]` 40% (In Progress)
- **Load Testing**: `[░░░░░░░░░░]` 0% (Queued)
```

---

## 8. Notion-Style Icon Headers

Prefix section headers with thematic emojis to build an intuitive, scannable reading rhythm:

```markdown
# 🚀 Example High-Frequency Ledger Architecture
## 🎯 Core Objectives & Business Drivers
## 🏛️ System Topology & Data Flow
## 🛡️ Security Boundaries & RLS Policies
## 📊 Quantitative Benchmarks & Stress Tests
## ⚠️ Failure Modes & Rollback Strategies
## 🏁 Verification & Production Signoff
```

---

## 9. Side-by-Side Comparisons ("Before vs After")

Use 2-column comparison tables to make architectural refactors immediately evident.

```markdown
| ❌ Legacy Approach (Monolithic `memory.md`) | ✅ Modern Architecture (Progressive `.memory/`) |
| :--- | :--- |
| Single 2,300+ line file causing agent attention drift | Root `memory.md` < 50 lines as master index |
| Unstructured append-only log without categories | 6 dedicated domain logs (`database`, `financial`, etc.) |
| Every task burns 15,000 context tokens on past history | Agent loads only domain-relevant decisions on demand |
| Hard to search and prune stale decisions | Zero data loss, high searchability via grep |
```

---

## 10. Figures & Captions

Embed diagrams with formal captions using HTML `<figure>` and `<figcaption>`:

```html
<figure align="center">
  <img src="./assets/architecture-topology.svg" alt="Architecture Diagram" width="80%" />
  <figcaption><i>Figure 1: High-throughput event-driven ledger topology across Supabase and Redis.</i></figcaption>
</figure>
```

---

## 11. Footnotes & Citations

Cite standards, RFCs, research papers, and audit reports without breaking prose flow:

```markdown
The ledger enforces ACID guarantees using PostgreSQL serializable snapshot isolation[^1] to prevent double-spending anomalies under high concurrency[^2].

[^1]: PostgreSQL Documentation: Chapter 13. Concurrency Control (Serializable Isolation).
[^2]: Martin Kleppmann, *Designing Data-Intensive Applications*, Chapter 7 (Transactions).
```
