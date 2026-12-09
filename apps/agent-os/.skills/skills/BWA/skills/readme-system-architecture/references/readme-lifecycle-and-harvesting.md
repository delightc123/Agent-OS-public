---
title: "README Lifecycle, Harvesting & Refactoring Procedures"
description: "Procedures for scaffolding greenfield documentation, harvesting legacy loose root markdown files into /.readme/, and dismantling monolithic READMEs."
date: "2026-10-05"
last_updated: "2026-10-05"
author: "Lead Systems Architect & Documentation Orchestrator"
category: "spec"
status: "approved"
tags: ["readme-system", "harvesting", "refactoring", "monolith-splitting", "maintenance"]
---

# README Lifecycle, Harvesting & Refactoring Procedures

> **Core Objective**: Transform bloated monoliths or messy root directories into an organized, progressive-disclosure documentation system with zero loss of valuable onboarding or operational knowledge.

---

## 1. Harvesting Loose Root Markdown Files

Many existing repositories suffer from "root clutter," where various contributors added individual markdown files directly to the project root over time:
- `CONTRIBUTING.md`
- `CHANGELOG.md`
- `FAQ.md`
- `GETTING_STARTED.md`
- `MAINTENANCE.md`
- `TROUBLESHOOTING.md`

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer / Prompt
    participant Root as Repository Root
    participant ReadmeDir as Flat /.readme/
    participant Index as Root README.md

    Dev->>Root: 1. Scan for loose documentation markdown files
    Root-->>Dev: Found CONTRIBUTING.md, FAQ.md, GETTING_STARTED.md
    Dev->>ReadmeDir: 2. Move & standardize to /.readme/[domain].readme.md
    Dev->>Index: 3. Populate Documentation Reference Map in root README.md
    Dev->>Root: 4. Remove loose root files (pristine root hygiene)
    Dev->>Dev: 5. Verify relative markdown links
```

### Harvesting Checklist:
1. **Inventory**: Detect all root `.md` files that are documentation-focused (excluding platform governance like `AGENTS.md`, `memory.md`, or `design.md`).
2. **Standardize Naming**:
   - `GETTING_STARTED.md` → `.readme/getting-started.readme.md`
   - `CONTRIBUTING.md` → `.readme/contributing.readme.md`
   - `FAQ.md` → `.readme/troubleshooting.readme.md` (or `.readme/faq.readme.md`)
   - `MAINTENANCE.md` → `.readme/maintenance.readme.md`
   - `CHANGELOG.md` → `.readme/changelog.readme.md`
3. **Format Normalization**: Exclude YAML frontmatter (rendered visibly as a table on GitHub), ensure a single H1, and format code blocks.
4. **Update Root Index**: Add entries to the **Documentation Directory** table in root `README.md`.
5. **Pristine Root Cleanup**: Remove the loose root files after verifying content is safely migrated.

> [!NOTE]
> **GitHub Native Support**: For open-source repos where GitHub specifically looks for `CONTRIBUTING.md` or `SECURITY.md`, you may place a 2-line pointer in `.github/CONTRIBUTING.md` pointing to `../.readme/contributing.readme.md`. This maintains GitHub UI badges while keeping the repository root pristine.

---

## 2. Dismantling a Monolithic README (> 500 Lines)

When an existing project has a massive, single-file `README.md`:

### Phase 1: Section Extraction
1. **Extract Environment & Setup**: Cut all deep prerequisites, `.env` explanations, and database seed steps into `.readme/getting-started.readme.md`.
2. **Extract Script Cheat-Sheets**: Cut tables of scripts, CLI commands, and flags into `.readme/commands.readme.md`.
3. **Extract System Design**: Cut extensive architecture prose, module graphs, and data flows into `.readme/architecture.readme.md`.
4. **Extract Contribution Rules**: Cut PR templates, branch rules, and commit styles into `.readme/contributing.readme.md`.
5. **Extract FAQs & Common Errors**: Cut troubleshooting tips into `.readme/troubleshooting.readme.md`.

### Phase 2: Refactor Root `README.md`
Rebuild the root `README.md` to strictly stay under **150–200 lines**:
- **Hero / Title / One-Liner Value Prop**
- **Badges** (CI, License, Version)
- **Features List** (Bullet points, high-level)
- **30-Second Quickstart** (Clone, install, dev)
- **Documentation Reference Map** (Linking to `.readme/*.readme.md`)
- **License & Contact**

### Phase 3: Link Verification
Verify all relative markdown links using local file checks to ensure zero broken links.

---

## 3. In-Place Maintenance & Atomic Updates

When a new command, environment variable, or operational procedure is added to the project:
1. **Target the Specific Domain File**: Edit `.readme/commands.readme.md` or `.readme/getting-started.readme.md` directly.
2. **Protect Root `README.md`**: Do **NOT** append long technical paragraphs to root `README.md`. The root index must remain clean and concise.
3. **Keep Code Examples Executable**: Never write pseudo-code. Include exact copy-pasteable terminal commands.
