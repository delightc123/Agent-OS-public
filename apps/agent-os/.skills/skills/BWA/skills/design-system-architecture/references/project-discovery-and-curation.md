---
title: "Project Discovery & Design System Curation Workflow"
description: "Step-by-step automated discovery procedure for inspecting existing codebases, harvesting legacy markdown context, asking user alignment questions, and curating root design.md and /.design/."
date: "2026-10-03"
last_updated: "2026-10-03"
author: "Lead Systems Architect & Design Orchestrator"
category: "spec"
status: "approved"
tags: ["design-system", "discovery", "curation", "harvesting", "scaffolding"]
---

# Project Discovery & Design System Curation Workflow

> **Core Objective**: When initializing or scaffolding a design system inside an existing codebase (e.g. a SaaS workspace), the agent must **never guess or invent arbitrary tokens**. Instead, it follows a 5-stage automated discovery and curation pipeline to build a 100% faithful, locked-down design system.

```mermaid
flowchart TD
    A[Trigger: Initialize / Curate Design System] --> B[Phase 1: Codebase Surface & Route Discovery]
    B --> C[Phase 2: Legacy Design & Markdown Harvesting]
    C --> D[Phase 3: CSS, Tailwind & Component Extraction]
    D --> E[Phase 4: Interactive User Alignment via ask_question]
    E --> F[Phase 5: Progressive Curation of design.md & /.design/]
    F --> G[Phase 6: Verification & Baseline Lock]
```

---

## Phase 1: Codebase Surface & Route Discovery

The agent systematically discovers the visual scope of the project:
1. **Detect Framework & Project Structure**:
   - Single app vs. Monorepo (`apps/marketing`, `apps/dashboard`, `apps/admin`).
   - App Router (`src/app/` or `app/`) vs. Pages Router (`src/pages/`).
2. **Catalog All Views & Surfaces**:
   - List all `page.tsx` / `page.jsx` routes to identify distinct surfaces:
     - Public marketing / landing pages
     - Authentication / onboarding flows
     - High-density application dashboards
     - Modals, side-drawers, and settings sheets
3. **Determine Topology**:
   - Does this project need a dual-surface split (`landing.design.md` vs. `dashboard.design.md`), or a unified domain-first architecture?

---

## Phase 2: Legacy Design & Markdown Harvesting

Scan the entire repository for pre-existing design guidelines, notes, and context files:
1. **Search Context & Documentation Directories**:
   - `.context/*design*.md`, `.context/*UI*.md`
   - `docs/design*.md`, `myFiles/*`
   - `README.md`, `CLAUDE.md`, `AGENTS.md`
2. **Extract Explicit Design Intent**:
   - Aesthetic keywords (e.g. "Bleeding-Edge 2026 Institutional FinTech", "Dark Ambient Glassmorphism").
   - Brand color codes, gradient stops, and dynamics.
   - Forbidden patterns and component rules (e.g. "Never use Liquid Metal Button inside modals").
   - Responsive overlay guidelines (e.g. "Use Vaul bottom drawers on mobile").

---

## Phase 3: CSS, Tailwind & Component Extraction

Audit the actual production styling code to extract reality:
1. **CSS Variables & Global Styles**:
   - Read `globals.css`, `app.css`, or style roots.
   - Extract `:root` and `.dark` variables (`--background`, `--foreground`, `--brand-*`, `--glass-*`).
   - Check WebKit autofill overrides and custom animation keyframes.
2. **Tailwind Configuration**:
   - Inspect `tailwind.config.ts` or `tailwind.config.js` for custom color palettes, box-shadows, animations, and container breakpoints.
3. **Component Inventory**:
   - Inspect component folders (`src/components/ui/`, `src/components/rareui/`, etc.).
   - Classify components according to Brad Frost's Atomic Design (Atoms, Molecules, Organisms).
   - Identify signature atoms (e.g. `GlassCard`, `Neumorphism3DButton`, `GlassCTA`).

---

## Phase 4: Interactive User Alignment (`ask_question`)

Before authoring files, prompt the user with interactive questions to align on core ambiguities:

```json
{
  "questions": [
    {
      "question": "What is the primary aesthetic tone and canvas mode for this project's design system?",
      "options": [
        "(Recommended) Permanently Dark pure black (#000000) with glassmorphism and ambient glow",
        "Dual Mode (Light/Dark toggle) with neutral zinc surfaces",
        "Minimalist High-Contrast Light Mode with bold accents"
      ]
    },
    {
      "question": "How should the design system files be structured in /.design/?",
      "options": [
        "(Recommended) Dual-Surface Hybrid: shared tokens + landing.design.md and dashboard.design.md",
        "Domain-First: tokens, typography, components, motion, layout, forms-and-states",
        "Monorepo App-Scoped: shared core + app-<name>.design.md per package"
      ]
    }
  ]
}
```

---

## Phase 5: Progressive Curation & Scaffolding

With verified facts, legacy context, and user alignment confirmed:
1. **Generate Root `design.md` (< 150 lines)**:
   - Declare Aesthetic Identity and Status.
   - Declare Universal Design Invariants (pure black, forced dark mode, atomic hierarchy).
   - Snapshot active visual tokens.
   - Construct the **Design Reference Map** routing to domain files.
2. **Populate Flat `/.design/` Directory**:
   - Write cohesive domain files (`tokens.design.md`, `components.design.md`, `motion.design.md`, `layout.design.md`, etc.).
   - Embed exact, working TSX recipes with explicit context boundaries (allowed vs. forbidden contexts).
3. **Bind into `AGENTS.md`**:
   - Verify project root `AGENTS.md` declares the Universal Design System Lock and links to `design.md`.

---

## Phase 6: Baseline Verification

Run a final check:
- [ ] Are all legacy design notes fully captured in `/.design/` with zero loss of rules?
- [ ] Is root `design.md` lean, concise, and under 150 lines?
- [ ] Are all file names lowercase kebab-case (`.design.md`)?
- [ ] Are all component recipes copy-pasteable with clear allowed/forbidden contexts?
- [ ] Present the curated design system summary to the user for final sign-off.
