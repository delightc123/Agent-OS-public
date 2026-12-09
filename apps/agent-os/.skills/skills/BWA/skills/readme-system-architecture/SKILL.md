---
name: readme-system-architecture
description: "Architect, scaffold, audit, curate, and maintain progressive-disclosure README documentation systems (root README.md and flat .readme directory). Use when: user asks to organize, structure, or clean up project documentation; modularizing monolithic README files exceeding 200–300 lines; harvesting loose root markdown files (CONTRIBUTING.md, FAQ.md, CHANGELOG.md, GETTING_STARTED.md) into /.readme/; setting up onboarding runbooks, CLI command references, or developer architecture guides; or preventing root directory documentation clutter."
---

# Readme System Architecture

Architects, scaffolds, audits, curates, and maintains high-precision, progressive-disclosure documentation systems using a lean root `README.md` index and a flat `/.readme/` directory.

## Overview

This skill eliminates **monolithic documentation bloat and root directory clutter**. In growing and open-source codebases, documentation frequently falls into two extremes: either a 2,500-line monolithic `README.md` that overwhelms developers and saturates AI context windows, or a scattered mess of 10+ loose markdown files dumped directly into the repository root (`CONTRIBUTING.md`, `FAQ.md`, `CHANGELOG.md`, `GETTING_STARTED.md`, `MAINTENANCE.md`).

This skill establishes the **Readme System Architecture** as the public-facing fourth pillar alongside `agent-system-architecture` (`AGENTS.md`), `memory-system-architecture` (`memory.md`), and `design-system-architecture` (`design.md`):

1. **Root `README.md` (< 150–200 lines)**: Serves as the executive showcase, value proposition hero, 30-second quickstart, and Documentation Directory router.
2. **Flat `/.readme/` Directory (Root Level)**: Holds cohesive domain documentation files named with lowercase kebab-case (`getting-started.readme.md`, `architecture.readme.md`, `commands.readme.md`, `contributing.readme.md`, `maintenance.readme.md`, `troubleshooting.readme.md`, `changelog.readme.md`).
3. **On-Demand Modularity**: Sizing strictly matches project complexity. Lean single-purpose repositories remain single standalone files; modular breakout into `/.readme/` triggers only when complexity or line count justifies it (> 200–300 lines).
4. **Anti-Micro-File Standard**: Prevents thousands of scattered 5-line files by enforcing cohesive, substantive domain clusters (100–500 lines).
5. **No Nested Archive Subfolders**: All documentation remains directly discoverable in a single flat directory without tree traversal overhead.

---

## When to Use This Skill

- **Refactoring Monolithic READMEs**: When an existing `README.md` exceeds 200–300 lines and needs to be partitioned into clean domain runbooks.
- **Harvesting Root Clutter**: When a project has accumulated loose root documentation files (`CONTRIBUTING.md`, `FAQ.md`, `CHANGELOG.md`, `GETTING_STARTED.md`, `MAINTENANCE.md`) and needs them consolidated into a clean `/.readme/` folder.
- **Scaffolding Greenfield Projects**: When establishing an executive-grade README and documentation structure for a new repository or monorepo.
- **Creating Developer Runbooks**: When documenting complex environment variables, database seeding flows, or large script/CLI command references.
- **Open-Source & Multi-Contributor Onboarding**: When setting up professional contribution guidelines, PR checklists, and release changelogs.

---

## Core Architecture Principles

1. **Progressive Disclosure**: The root `README.md` must remain lean (< 150–200 lines). It provides immediate value (what the project is, why it matters, how to run it in 30 seconds) and delegates deep operational details to `/.readme/`.
2. **On-Demand Modularity (No Premature Over-Engineering)**:
   - **Tier 1 (< 150–200 lines)**: Keep as a single standalone `README.md`. Do NOT create `/.readme/`.
   - **Tier 2 (200–400 lines)**: Breakout only the heavy sections (e.g. `getting-started.readme.md`, `commands.readme.md`).
   - **Tier 3 (> 400 lines or Monorepos/OSS)**: Full enterprise `/.readme/` suite.
3. **Flat Directory, Zero Archive Subfolders**: Never create `.readme/archive/` or nested subdirectories. Documentation evolves via in-place updates.
4. **Anti-Micro-File Standard**: Prohibit 10-line files for isolated steps. Consolidate related steps into cohesive 100–500 line domain clusters.
5. **Executable Accuracy**: All command examples must be copy-pasteable and exact. Never write pseudo-code in runbooks.
6. **Strict Separation of Concerns**:
   - `README.md` + `/.readme/` = Developer & Contributor Documentation.
   - `AGENTS.md` + `.rules/` = AI Agent Governance & Behavioral Rules.
   - `memory.md` + `.memory/` = Internal Architectural Decisions & Why.
   - `design.md` + `.design/` = UI/UX Design Tokens & Component Recipes.
7. **Zero YAML Frontmatter in READMEs**: `README.md` and `.readme/*.readme.md` files MUST NOT begin with YAML frontmatter (`--- ... ---`). GitHub and package registries (npm, PyPI) render YAML frontmatter as a visible metadata table at the top of the page. Always start README files directly with the centered H1 hero block.
8. **Centered Hero Header & Registry-Safe Logo**: Always center the project name in `README.md` (`<h1 align="center">...</h1>`) along with a centered one-line summary (`<p align="center">`) and badges. When a project logo exists, place `<img src="..." width="40" height="40" align="absmiddle" alt="..."> &nbsp;` before the centered project name; for npm/PyPI package READMEs in private GitHub repos, use the project's public HTTPS brand asset URL so the logo renders on both GitHub and package registries.
9. **Substantive Project Detail**: Every project/package README must concisely cover what the project does, core capabilities, prerequisites/requirements, install & quickstart commands, key CLI/runtime commands, and workflow/architecture overview.

---

## Step-by-Step Workflow

### Step 1: Assess Documentation Scope & Sizing Tier
- Inspect the existing `README.md` (if any) and count lines.
- Scan the repository root for loose documentation files (`CONTRIBUTING.md`, `CHANGELOG.md`, `FAQ.md`, `GETTING_STARTED.md`, `MAINTENANCE.md`).
- Select the sizing tier from [`references/on-demand-modularity-thresholds.md`](references/on-demand-modularity-thresholds.md):
  - If content is small (< 150 lines), format as a standalone Tier 1 `README.md`.
  - If content exceeds 200–300 lines or has loose root files, proceed to modular breakout (Tier 2/3).

### Step 2: Harvest Loose Files or Dismantle Monolith
- **If Harvesting**: Move loose root markdown files into `/.readme/[domain].readme.md` per [`references/readme-lifecycle-and-harvesting.md`](references/readme-lifecycle-and-harvesting.md).
- **If Dismantling Monolith**: Extract deep sections into cohesive domain clusters:
  - Setup, env vars, database seeds → `.readme/getting-started.readme.md`
  - High-level topology, service boundaries → `.readme/architecture.readme.md`
  - Script lists, CLI flags, test runners → `.readme/commands.readme.md`
  - Git flow, Conventional Commits, PR rules → `.readme/contributing.readme.md`
  - Deployment runbooks, backups, secret rotation → `.readme/maintenance.readme.md`
  - FAQ, port collisions, OS quirks → `.readme/troubleshooting.readme.md`
  - Version releases, migration guides → `.readme/changelog.readme.md`

### Step 3: Scaffold or Refactor Root `README.md`
Construct the lean root `README.md` (< 150 lines):
1. **Hero & Badges**: Clean project identity, one-line elevator pitch, and status badges.
2. **Overview & Features**: 2–3 sentences of context and 3–5 bullet points of key features.
3. **30-Second Quickstart**: Clone, install, env, run (under 10 lines of commands).
4. **High-Level Architecture**: Visual Mermaid or ASCII topology diagram.
5. **Documentation Directory**: Structured table linking goals to `.readme/*.readme.md` guides.
6. **License & Maintainers**: Authoritative summary block.

### Step 4: Configure Monorepo Pointers (If Applicable)
For multi-app workspaces, create lightweight subproject READMEs (`apps/<app>/README.md` < 100 lines) linking back to root `.readme/` guides for shared standards.

### Step 5: Verify Links & Root Hygiene
- Verify all relative markdown links (`.readme/getting-started.readme.md`) resolve correctly.
- Clean up duplicate or obsolete loose root files.
- Confirm root directory is pristine and uncluttered.

---

## Reference Map

| File | When to Read |
| :--- | :--- |
| `references/flat-readme-architecture.md` | Designing the root `README.md`, understanding progressive disclosure for documentation, and eliminating root clutter. |
| `references/domain-readme-clusters.md` | Full domain taxonomy, anti-micro-file standards, and constructing the Documentation Directory table. |
| `references/on-demand-modularity-thresholds.md` | Evaluating sizing tiers (Tier 1 standalone vs Tier 2 breakout vs Tier 3 suite) and preventing premature over-engineering. |
| `references/readme-lifecycle-and-harvesting.md` | Step-by-step procedures for harvesting loose root markdown files and dismantling 2,000-line monolithic READMEs. |
| `references/readme-index-template.md` | Production-ready drop-in templates for root `README.md`, domain documentation files, and monorepo subproject pointers. |

---

## Starter Templates Map

| Template | Path | Use For |
| :--- | :--- | :--- |
| **Root README.md** | `assets/templates/root-readme.template.md` | Drop-in scaffold for project root `README.md` (< 150 lines) |
| **Domain Documentation File** | `assets/templates/domain-readme.template.md` | Drop-in scaffold for any `.readme/<domain>.readme.md` file |
| **Monorepo Pointer** | `assets/templates/app-pointer.template.md` | Drop-in scaffold for subproject `apps/<app>/README.md` |

---

## Examples & Scenarios

| Scenario | Recommended Action |
| :--- | :--- |
| Repository has a 1,800-line `README.md` with massive setup and troubleshooting sections | Follow `references/readme-lifecycle-and-harvesting.md` to split into `.readme/getting-started.readme.md` and `.readme/troubleshooting.readme.md`, leaving root `README.md` under 150 lines. |
| Repository root is polluted with `FAQ.md`, `CONTRIBUTING.md`, and `CHANGELOG.md` | Run Harvesting Mode: move files to `.readme/*.readme.md`, link them in root `README.md` Documentation Directory, and delete loose root files. |
| Developer wants a 10-line `prerequisites.readme.md` | Prohibit micro-file; merge prerequisites into `.readme/getting-started.readme.md`. |
| Project is a simple 50-line utility library | Use Tier 1 standalone `README.md`. Do NOT create `/.readme/`. |
| Open-source contributors need clear PR guidelines | Author `.readme/contributing.readme.md` with Conventional Commits, branch naming rules, and test verification commands. |

---

## Best Practices & Common Pitfalls

- ✅ **DO keep root `README.md` under 150–200 lines**: It is an executive showcase and entry point, not a dumping ground for every command and env var.
- ✅ **DO use the 30-Second Quickstart pattern**: Enable a developer to clone, install, and run in 3 copy-pasteable commands.
- ✅ **DO consolidate loose root markdown files into `/.readme/`**: Maintain pristine root directory hygiene.
- ✅ **DO match modularity to actual project complexity**: Never create empty placeholder files just to fill a folder.
- ❌ **DON'T create nested archive subfolders**: Keep `/.readme/` completely flat for instant navigation and clean relative links.
- ❌ **DON'T duplicate internal memory or agent rules**: `README.md` is for human developers; internal agent invariants belong in `AGENTS.md` and decisions in `memory.md`.
- ❌ **DON'T add YAML frontmatter (`--- ... ---`)**: Never add metadata frontmatter to `README.md` or `.readme/*.readme.md`; GitHub and npm render it as a raw table above the heading.
- ❌ **DON'T write pseudo-code**: Ensure all terminal commands, flags, and environment variables are exact and tested.
