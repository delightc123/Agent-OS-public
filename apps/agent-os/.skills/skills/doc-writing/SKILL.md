---
name: doc-writing
description: "Author high-end, structured, and richly formatted technical documents across Markdown (.md), PDF, Word (.docx), and plain text (.txt). Use when: user asks to create, format, or organize a .md file; documenting research, technical specs, RFCs, architecture decisions (ADRs), audits, post-mortems, or user guides; generating files with standardized YAML metadata frontmatter for easy agent searchability; embedding visual representations (Mermaid ERD, flowcharts, sequence diagrams, state machines, ASCII box art); applying Notion-tier formatting (callout alerts, accordions, KPI stat cards, task boards); or ensuring documents maintain executive-grade polish without unstructured prose."
---

# Doc Writing

Author executive-tier, beautifully structured, and richly formatted technical documents across Markdown (`.md`), PDF, Word (`.docx`), and plain text (`.txt`).

## Overview

This skill establishes a strict engineering standard for all documentation. It eliminates unstructured walls of text, unsearchable notes, and broken diagrams. Every document authored under this skill follows:
1. **Agent-Discoverable Frontmatter**: Standardized YAML headers enabling instant subagent queries and `grep` indexing.
2. **100% Native Visual Representations**: Rich diagrams (Mermaid ERDs, flowcharts, sequences, state machines, C4 diagrams, ASCII box art) that render without external dependencies.
3. **Notion-Tier Polish**: Contextual GFM alerts (`[!NOTE]`, `[!WARNING]`), collapsible sections (`<details>`), KPI metric cards, and micro-typography.
4. **Archetype Blueprints**: Scaffolding for Research Notes, RFC Specs, ADRs, and Audits.

---

## When to Use This Skill

- **Creating Any `.md` Document**: Whenever instructed to note down research, plan an initiative, write an RFC, document an API, or log an architecture decision.
- **Formatting Existing Documentation**: When upgrading legacy, unstructured markdown files into executive-grade artifacts.
- **Exporting to Multi-Format Docs**: When preparing technical documents for export to PDF, DOCX, or clean plain text (`.txt`).
- **Standardizing Metadata**: When adding searchable tags, categories, and author metadata across monorepo documentation.

---

## Core Invariants

1. **Mandatory YAML Frontmatter (Excludes READMEs)**: Every internal `.md` document (plans, specs, ADRs, audits, research notes, `.memory/`, `.rules/`) MUST begin with lines 1–N containing valid YAML frontmatter (`title`, `description`, `date`, `category`, `status`, `tags`, `author`). **NEVER add YAML frontmatter to `README.md` or `.readme/*.readme.md` files**—GitHub and package registries (npm/PyPI) render YAML frontmatter as a visible metadata table at the top of the page. For READMEs, follow `readme-system-architecture` instead.
2. **Mandatory Visual for >50 Lines**: Any document exceeding 50 lines MUST include at least one visual representation (Mermaid diagram, architecture topology, ERD, or comparison table).
3. **Zero Unrenderable Toolkits**: Never embed raw Excalidraw JSON, PlantUML, or Graphviz DOT. Only use 100% native renderable formats (Mermaid, ASCII box art, GFM tables).
4. **Single H1 Rule**: Exactly one `H1` (`# Title`) per document, matching the frontmatter title.
5. **High Information Density**: No conversational fluff ("In this article we will discuss..."). Lead immediately with an Executive Summary or Hero TL;DR.

---

## Step-by-Step Authoring Workflow

### Step 1: Select the Document Archetype
Identify the document type from `references/document-archetypes.md`:
- `research`: Exploratory research, benchmarks, library evaluations.
- `spec`: Technical specifications, RFCs, data contracts, system designs.
- `adr`: Architecture Decision Records capturing permanent architectural choices.
- `audit`: Security assessments, codebase reviews, gap analyses.
- `guide`: Operational runbooks, setup walkthroughs, developer guides.

*Tip: Copy a starter scaffold from `assets/templates/` to jumpstart creation.*

### Step 2: Add Standard YAML Frontmatter
Inject the standardized metadata block. Keep tags concise (3–6 lowercase keywords):

```yaml
---
title: "Document Title"
description: "High-signal 1-2 sentence summary of what this document covers."
date: "YYYY-MM-DD"
last_updated: "YYYY-MM-DD"
author: "Author or Agent Name"
category: "spec" # research | spec | adr | audit | guide | meeting | post-mortem
status: "draft"  # draft | in-review | approved | deprecated
tags: ["domain", "feature", "technology"]
---
```

### Step 3: Embed Visual Representations
Select the optimal visual representation from `references/visual-representations-guide.md`:
- **Database / Entities**: Use ````mermaid erDiagram ````
- **Pipelines / Microservices**: Use ````mermaid flowchart TD ```` or `LR`
- **API Handshakes / Auth**: Use ````mermaid sequenceDiagram ```` with `autonumber`
- **Lifecycles / Transitions**: Use ````mermaid stateDiagram-v2 ````
- **CLI / Directory Trees**: Use Unicode box art (`project/ ├── src/`)
- **Comparison / Prioritization**: Use aligned GFM Tables or `quadrantChart`

### Step 4: Apply Notion-Tier Formatting
Enrich the document with elements from `references/notion-formatting-toolkit.md`:
- **Breadcrumbs**: Place navigation links at the top (`Platform / Domain / Doc`).
- **Executive Summary**: Highlight the core verdict in a lead blockquote.
- **Contextual Alerts**: Use `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, or `> [!CAUTION]`.
- **Accordions**: Tuck large code blocks or raw JSON schemas inside `<details><summary>`.
- **KPI Stat Cards**: Format key metrics into an aligned multi-column table.
- **Checklists**: Track rollout and verification using `- [x]` and `- [ ]`.

### Step 5: Adapt for Target Format (If Applicable)
If compiling beyond `.md` (PDF, DOCX, TXT), follow `references/multi-format-guidelines.md`:
- **For PDF**: Add `<div style="page-break-after: always;"></div>` before major headers.
- **For DOCX**: Ensure tables do not exceed 6 columns.
- **For TXT**: Swap Mermaid code blocks for Unicode / ASCII Box Art.

---

## Reference Map

| Resource File | When to Read |
| :--- | :--- |
| `references/metadata-and-frontmatter.md` | Setting up YAML schemas, taxonomy rules, and subagent grep recipes. |
| `references/visual-representations-guide.md` | Full syntax for all 12 Mermaid diagram types, ASCII box art, math, and exclusion rules. |
| `references/notion-formatting-toolkit.md` | GFM alerts, collapsible accordions, KPI cards, micro-typography, and checklists. |
| `references/document-archetypes.md` | Structural anatomy and section blueprints for Research, Specs, ADRs, and Audits. |
| `references/multi-format-guidelines.md` | Compiling or exporting master markdown to PDF, Word (.docx), and plain text (.txt). |

---

## Starter Templates Map

| Template | Path | Use For |
| :--- | :--- | :--- |
| **Research Note** | `assets/templates/research-note.template.md` | Tech evaluations, performance benchmarks, deep dives |
| **Technical Spec (RFC)** | `assets/templates/technical-spec.template.md` | Feature specs, system architectures, data flows |
| **Architecture Decision**| `assets/templates/architecture-decision.template.md` | Permanent architectural decisions and tradeoff logs |
| **Audit Report** | `assets/templates/audit-report.template.md` | Security reviews, code audits, compliance signoffs |
| **Project README** | `assets/templates/readme.template.md` | Executive project overviews, topology diagrams, quickstarts |
| **API Reference** | `assets/templates/api-reference.template.md` | REST & GraphQL endpoints, params, response payloads |
| **AI llms.txt Index** | `assets/templates/llms-txt.template.md` | Agent-friendly repository maps for crawlers and RAG |

---

## Cross-Skill Synergy & Binary Tools

`doc-writing` acts as the master authority for document design, metadata, formatting, and markdown compilation. When low-level binary manipulation is required, delegate to the specialized utility skills:
- **Binary PDF Surgery (Forms, Text/Table Extraction)**: Use a PDF editing skill when available
- **Binary Word Surgery (Raw OOXML XML Hacking)**: Use a Word document editing skill when available

---


## Common Anti-Patterns to Avoid

- ❌ **No Frontmatter in Internal Docs**: Starting internal specs, ADRs, audits, or research notes directly with prose without metadata headers.
- ❌ **Frontmatter in READMEs**: Placing YAML frontmatter (`--- ... ---`) in `README.md` or `.readme/*.readme.md` files; GitHub and package registries render it as a raw table. Start READMEs directly with the H1 title or hero block.
- ❌ **Unrenderable Tools**: Using raw Excalidraw JSON or PlantUML. Always use Mermaid or ASCII.
- ❌ **Generic Introductory Filler**: "In today's fast-moving software landscape..." Start with executive facts.
- ❌ **Walls of Unbroken Text**: Writing 100 lines of prose with zero tables, callouts, or diagrams.
- ❌ **Multiple H1 Tags**: Using `# Header` multiple times in one file. Only one `H1` allowed per document.
