---
title: "Flat README Architecture & Root Index Standard"
description: "Core architectural specification for unified, flat progressive-disclosure documentation systems using root README.md and .readme/ directory."
date: "2026-10-05"
last_updated: "2026-10-05"
author: "Lead Systems Architect & Documentation Orchestrator"
category: "spec"
status: "approved"
tags: ["readme-system", "architecture", "progressive-disclosure", "documentation", "onboarding"]
---

# Flat README Architecture & Root Index Standard

> **Core Invariant**: Every repository has **one authoritative root `README.md` index (< 150–200 lines)** acting as the executive showcase, quickstart, and system router. When project complexity warrants modularization, deep operational details are housed in a **flat `/.readme/` directory** containing cohesive, lowercase domain files (`[domain].readme.md`). There are **zero nested archive subfolders**.

---

## 1. The Monolithic vs. Cluttered Root Dilemma

Software repositories typically fall into one of two documentation traps:
- **The Monolithic 2,500-Line README**: Cramming prerequisites, environment variables, full system architecture, 50 CLI commands, testing runbooks, contributing guidelines, and changelogs into a single file. This causes cognitive overload for developers, burns LLM context windows, and creates frequent merge conflicts.
- **Root Clutter Syndrome**: Dumping a dozen loose markdown files directly into the repository root (`CONTRIBUTING.md`, `CHANGELOG.md`, `FAQ.md`, `GETTING_STARTED.md`, `MAINTENANCE.md`, `TROUBLESHOOTING.md`, `COMMANDS.md`). This clutters project navigation and makes the root directory uncurated.

```mermaid
flowchart TD
    subgraph AntiPatterns [Documentation Anti-Patterns]
        A1[Monolithic 2,500-line README.md<br/>Context bloat, merge conflicts, hard to navigate]
        A2[Scattered Root Markdown Clutter<br/>15+ loose .md files polluting repository root]
    end

    subgraph ProgressiveDisclosure [Progressive Disclosure Architecture]
        B[Root README.md < 150 lines<br/>Hero Pitch, Badges, 30s Quickstart, Documentation Reference Map]
        B --> C1[/.readme/getting-started.readme.md]
        B --> C2[/.readme/architecture.readme.md]
        B --> C3[/.readme/commands.readme.md]
        B --> C4[/.readme/contributing.readme.md]
        B --> C5[/.readme/maintenance.readme.md]
        B --> C6[/.readme/troubleshooting.readme.md]
    end
```

---

## 2. The Progressive Disclosure Documentation Model

The `readme-system-architecture` resolves this tension through **Progressive Disclosure**:

1. **Root `README.md` (< 150–200 lines)**:
   - **Executive Hero & Badges**: Clean project identity, value proposition, build/release badges.
   - **30-Second Quickstart**: The minimum commands needed to clone, install, and run the project locally.
   - **High-Level System Topology**: A single visual diagram (Mermaid/ASCII) summarizing the stack and boundaries.
   - **Documentation Reference Map**: A structured markdown table routing human developers and AI agents directly to domain files in `/.readme/` based on their immediate goal.
   - **License & Maintainers**: Authoritative summary block.

2. **Flat `/.readme/` Directory**:
   - Contains cohesive domain documentation files named with lowercase kebab-case: `[domain].readme.md`.
   - Never split into nested subdirectories (`.readme/archive/` or `.readme/guides/macos/` are prohibited).
   - Each file encapsulates an entire operational domain (100–500 lines) with complete code snippets, parameter tables, and troubleshooting steps.

```
/ (Workspace Root)
├── README.md                          <-- Executive Showcase, 30s Quickstart & Doc Map (< 150 lines)
└── .readme/                           <-- Flat Directory (Zero nested subfolders)
    ├── getting-started.readme.md      <-- Prerequisites, .env setup, DB seeds, verification
    ├── architecture.readme.md         <-- System topology, data flow, component boundaries (for humans)
    ├── commands.readme.md             <-- Comprehensive CLI, pnpm scripts, Docker & DB flags
    ├── contributing.readme.md         <-- Git workflow, Conventional Commits, PR requirements
    ├── maintenance.readme.md          <-- Runbooks, deployment pipelines, secret rotation, backups
    ├── troubleshooting.readme.md      <-- FAQ, error codes, OS quirks (Windows vs Linux)
    └── changelog.readme.md            <-- Version releases, breaking changes, migration notes
```

---

## 3. Monorepos & Multi-App Workspaces

In a monorepo containing multiple customer-facing applications and shared packages (`apps/web`, `apps/dashboard`, `packages/ui`):

### Root Level:
The workspace root maintains the master `README.md` and `/.readme/` directory covering workspace-wide orchestration, Turbo pipelines, shared package management, and global contributing workflows.

### Subproject Level:
Each subproject (`apps/<app>/README.md`) maintains a lean, focused `< 100-line` README:
- Explains the specific application purpose and local port/env configuration.
- Routes shared concerns (e.g. contributing rules, monorepo scripts) back to the root `../../.readme/` via relative links.

```markdown
# Apps/Dashboard — Investor Control Tower

> Scoped application within the [Monorepo](../../README.md).

## Quickstart
`pnpm --filter @repo/dashboard dev`

## Shared Standards
- Contributing: [Root Contributing Guide](../../.readme/contributing.readme.md)
- Global Commands: [Workspace Script Reference](../../.readme/commands.readme.md)
```

---

## 4. Elimination of Nested Archive Subfolders

> [!IMPORTANT]
> **Never create `.readme/archive/` or deep nested subdirectories.**

### Why Flat Directory Structure is Mandatory:
1. **Direct Discoverability**: Both human developers navigating on GitHub/GitLab and AI agents scanning via tools can locate any document in a single glance.
2. **Predictable URL / Path Scheme**: Clean, flat paths (`.readme/commands.readme.md`) prevent broken relative markdown links when files are renamed or referenced from subprojects.
3. **Living Documentation Discipline**: Documentation evolves via in-place updates. Deprecated procedures belong in git commit history, not as dead archive markdown cluttering the project.

---

## 5. Architectural Synergy: How README Differs from Memory, Agents, and Design

To prevent conceptual confusion, the four repository systems have strict domain boundaries:

| System | Primary File & Directory | Primary Audience | Core Purpose |
| :--- | :--- | :--- | :--- |
| **Governance** | `AGENTS.md` + `.rules/` | AI Agents & Orchestrators | Enforces behavioral invariants, non-negotiable coding rules, tool execution boundaries. |
| **Memory** | `memory.md` + `.memory/` | AI Agents & Lead Architects | Logs chronological decisions, why choices were made, rejected alternatives, active system state. |
| **Design** | `design.md` + `.design/` | Frontend Engineers & UI Agents | Locks down visual tokens, atomic component recipes, motion curves, responsive viewports. |
| **README** | `README.md` + `/.readme/` | Human Developers & Contributors | Public project presentation, developer onboarding, CLI runbooks, contributing standards. |
