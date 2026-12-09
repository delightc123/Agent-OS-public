---
title: "On-Demand Modularity & Documentation Sizing Thresholds"
description: "Guidelines and decision criteria for determining when to keep a single standalone README vs when to trigger modular breakout into /.readme/."
date: "2026-10-05"
last_updated: "2026-10-05"
author: "Lead Systems Architect & Documentation Orchestrator"
category: "spec"
status: "approved"
tags: ["readme-system", "modularity", "sizing-thresholds", "anti-bloat", "pragmatism"]
---

# On-Demand Modularity & Documentation Sizing Thresholds

> **Core Principle**: Do **not** create a `/.readme/` directory or generate modular files blindly. Sizing must strictly match the project's actual operational complexity. Small or focused projects should remain lean single files; complex or open-source projects modularize on-demand.

---

## 1. Documentation Sizing Tiers

```mermaid
flowchart TD
    A[Evaluate Documentation Scope] --> B{Total Line Count & Complexity?}
    
    B -->|"< 150-200 lines<br/>Simple single app / script"| C["Tier 1: Standalone README.md<br/>• Single root file only<br/>• NO /.readme/ directory created<br/>• Zero unnecessary file overhead"]
    
    B -->|"200-400 lines<br/>Multiple scripts, env vars, runbooks"| D["Tier 2: Targeted Modular Breakout<br/>• Root README.md index (< 150 lines)<br/>• 2-4 selective files in /.readme/<br/>• e.g. getting-started + commands + troubleshooting"]
    
    B -->|"> 400 lines or Monorepo / OSS<br/>Complex contributors, multi-package"| E["Tier 3: Full Enterprise / OSS Suite<br/>• Root README.md showcase (< 150 lines)<br/>• Full /.readme/ domain taxonomy<br/>• Subproject app pointers"]
```

---

## 2. Tier Breakdown & Decision Matrix

### Tier 1: Lean Standalone Project (< 150–200 Lines)
- **When to Use**: Utilities, microservices, small CLI tools, internal libraries, single-purpose starter repos.
- **File Structure**:
  ```
  / (Workspace Root)
  └── README.md   <-- Standalone file containing Hero, Quickstart, Usage, and License.
  ```
- **Rule**: Do **NOT** create a `/.readme/` directory. Forcing a 30-line project into 5 modular markdown files is an anti-pattern that creates unnecessary cognitive friction.

---

### Tier 2: Targeted Modular Breakout (200–400 Lines)
- **When to Use**: Growing fullstack web apps, SaaS platforms, products with extensive environment variables, custom databases, or multiple operational scripts.
- **Breakout Trigger**: When any individual section (e.g. environment variable walkthrough or troubleshooting list) exceeds 50 lines and begins pushing the root `README.md` past 200 lines.
- **File Structure**:
  ```
  / (Workspace Root)
  ├── README.md                          <-- Root Index (< 150 lines) + Reference Map
  └── .readme/                           <-- Selective breakout only
      ├── getting-started.readme.md      <-- Deep env vars, Docker & DB seed walkthrough
      ├── commands.readme.md             <-- Complete script cheat-sheet
      └── troubleshooting.readme.md      <-- Common setup gotchas and FAQ
  ```
- **Rule**: Only scaffold the files that contain **real, substantial operational content**. Never create empty or 5-line placeholder files just to fill the taxonomy.

---

### Tier 3: Full Enterprise / Open-Source Suite (> 400 Lines or Monorepos)
- **When to Use**: Public open-source repositories, multi-package monorepos (Turborepo/Nx), enterprise platforms with distributed engineering teams.
- **File Structure**:
  ```
  / (Workspace Root)
  ├── README.md                          <-- Executive Showcase, Hero, Quickstart & Map
  └── .readme/                           <-- Comprehensive domain suite
      ├── getting-started.readme.md
      ├── architecture.readme.md
      ├── commands.readme.md
      ├── contributing.readme.md
      ├── maintenance.readme.md
      ├── troubleshooting.readme.md
      ├── changelog.readme.md
      └── security.readme.md
  ```
- **Rule**: Subprojects (`apps/<app>/README.md`) maintain minimal local READMEs that link back to root `.readme/` guides for shared standards.

---

## 3. Decision Checklist for Scaffolding

Before generating files with `readme-system-architecture`, the agent evaluates:

1. **Does the project already have extensive setup instructions, scripts, or FAQs?**
   - If yes: Calculate total lines. If > 200 lines, trigger Tier 2 or Tier 3 breakout.
   - If no: Draft a concise, high-impact Tier 1 standalone `README.md`.
2. **Does the project have loose markdown files polluting the root?**
   - If `CONTRIBUTING.md`, `FAQ.md`, or `CHANGELOG.md` already exist at root, trigger **Harvesting Mode** (see `references/readme-lifecycle-and-harvesting.md`) to consolidate them into `/.readme/`.
3. **Are you about to write a 10-line file?**
   - If a topic only has 10 lines of instructions, merge it into an adjacent domain cluster (e.g. merge prerequisites into `getting-started.readme.md`, or merge FAQ into `troubleshooting.readme.md`).
