---
title: "Flat Design System Architecture & Root Index Standard"
description: "Core architectural specification for unified, flat progressive-disclosure design systems using root design.md and .design/ directory."
date: "2026-10-02"
last_updated: "2026-10-02"
author: "Lead Systems Architect & Design Orchestrator"
category: "spec"
status: "approved"
tags: ["design-system", "architecture", "progressive-disclosure", "ui-ux", "monorepo"]
---

# Flat Design System Architecture & Root Index Standard

> **Core Invariant**: Every repository or monorepo has **one unified design system architecture** anchored at the workspace root. It consists of a lean **`design.md` root index (< 150–200 lines)** and a **flat `/.design/` directory** containing cohesive, lowercase domain design files (`[domain].design.md`). There are **zero nested archive subfolders**.

---

## 1. The Design Drift Problem in AI-Driven Workflows

When multiple autonomous agents or human engineers work across independent chat sessions, frontend interfaces inevitably diverge:
- **Visual Token Drift**: One agent uses `zinc-900`, another uses `slate-950`, and a third uses pure `#000000`.
- **Motion & Interaction Chaos**: One agent introduces Framer Motion springs, another writes GSAP timelines, and a third uses default CSS transitions with uncalibrated easing curves.
- **Component Fragmentation**: Buttons, cards, and modal dialogs are re-invented across different routes, duplicating DOM logic and violating Brad Frost's Atomic Design hierarchy.
- **Mobile Paradigm Breakage**: Agents carelessly render desktop-centric centered dialogs and dense grids on mobile screens instead of using bottom drawers (`vaul`) and responsive fallbacks.
- **Context Bloat vs. Hallucination**: Dumping an entire 1,500-line design manual into the agent's prompt causes context saturation and hallucinations; omitting it causes arbitrary "vibe-coding".

```mermaid
flowchart TD
    subgraph Without Architecture [Without Design System Architecture]
        A1[Agent Session 1] -->|Vibe Coding| B1[Zinc-900 + Tailwind Modals]
        A2[Agent Session 2] -->|Vibe Coding| B2[Slate-950 + Heavy Cards]
        A3[Agent Session 3] -->|Vibe Coding| B3[Framer Motion + Custom SVGs]
        B1 & B2 & B3 --> FAIL[Severe Visual & Behavioral Drift]
    end

    subgraph With Architecture [Unified Progressive Disclosure Standard]
        C[Agent Session N] --> D[Inspect Root design.md Router]
        D -->|Routes on Trigger| E[Load .design/tokens.design.md]
        D -->|Routes on Trigger| F[Load .design/components.design.md]
        D -->|Routes on Trigger| G[Load .design/motion.design.md]
        E & F & G --> PASS[100% Cohesive, Locked-Down UI/UX]
    end
```

---

## 2. The Progressive Disclosure Model

The design system architecture resolves this tension through **Progressive Disclosure**:

1. **Root `design.md` (< 150–200 lines)**:
   - The authoritative entry point and system router.
   - Declares the Core Aesthetic Philosophy (brand tone, emotional resonance, surface treatments).
   - Declares Universal Design Invariants (non-negotiable constraints like pure black backgrounds, mandatory dark mode, atomic hierarchy, neutral autofill consistency).
   - Provides an active visual tokens snapshot (colors, typography stacks, border radii, glass surfaces).
   - Contains the **Design Reference Map**: a structured table routing agents to deep `.design/*.design.md` domain files based on explicit task triggers.
   - Defines the atomic update and review protocol.

2. **Flat `/.design/` Directory**:
   - Contains cohesive domain design files named with lowercase kebab-case: `[domain].design.md`.
   - Never split into nested subdirectories (`.design/archive/` or `.design/tokens/dark/` are strictly forbidden).
   - Each file encapsulates an entire domain (100–500 lines) with complete CSS recipes, component contracts, motion curves, and dependency standards.

```
/ (Workspace Root)
├── design.md                          <-- Master Index, Aesthetic Philosophy & Reference Map
└── .design/                           <-- Flat Directory (Zero nested subfolders)
    ├── tokens.design.md               <-- Colors, gradients, glassmorphism, CSS variables
    ├── theme.design.md                <-- Mode invariants (perm dark), surface depth tiers, ambient lighting & fluid cycles
    ├── typography.design.md           <-- Font stacks, tracking, liquid metal, text hierarchy
    ├── components.design.md           <-- Atomic recipes (GlassCard, 3D buttons, empty states)
    ├── motion.design.md               <-- GSAP timelines, Framer Motion springs, tactile clicks
    ├── layout.design.md               <-- Responsive breakpoints, Vaul drawers vs dialogs
    ├── forms-and-states.design.md     <-- Neutral consistency, WebKit autofill overrides, skeletons
    ├── dependencies.design.md         <-- Lucide icon weights, external libraries, WebGL shaders
    ├── landing.design.md              <-- (Surface-specific) Marketing hero laser flows, CTAs
    └── dashboard.design.md            <-- (Surface-specific) KPI cards, data tables, modals
```

---

## 3. Monorepos & Multi-App Architectures

In a monorepo containing multiple customer-facing applications (e.g., `apps/marketing`, `apps/user-dashboard`, `apps/admin-portal`), the design system supports three flexible topologies:

### Topology A: Single App / Component Library
Single web app or shared design package. Uses cohesive domain-first files (`tokens.design.md`, `components.design.md`, `motion.design.md`, `layout.design.md`).

### Topology B: Dual-Surface SaaS (e.g. Example Pattern)
Projects featuring both high-conversion landing marketing and a data-dense SaaS dashboard. Shares foundational tokens and atomic components, while establishing dedicated surface files:
- `.design/landing.design.md` (Marketing, laser flows, 3D typography, GSAP ScrollTrigger)
- `.design/dashboard.design.md` (Data tables, KPI metrics, glass panels, Vaul drawers)

### Topology C: Full Monorepo Multi-App Strategy
All applications share core tokens and components in root `/.design/`. Subprojects maintain lightweight pointers:

```markdown
# Apps/User — Design System Scope

## Parent System Reference
This application derives strictly from the root design system:
- Core Tokens: `../../.design/tokens.design.md`
- Shared Components: `../../.design/components.design.md`
- App Surface Rules: `../../.design/dashboard.design.md`

## App-Specific Invariants
1. Interactive elements use Neumorphism3DButton and GlassCard.
2. Dialogs morph to Vaul bottom drawers on viewports < 1024px.
```

---

## 4. Elimination of Nested Archive Subfolders

> [!IMPORTANT]
> **Never create `.design/archive/` or deep nested subdirectories.**

### Why Flat Directory Structure is Mandatory:
1. **Direct Agent Discoverability**: LLM agents can instantly discover all available design files using a single directory scan without tree traversal timeouts.
2. **Context Stability**: Domain design files evolve via surgical in-place updates. Historical iterations belong in git history and architectural decision logs (`.memory/frontend.memory.md`), not as dead markdown artifacts.
3. **Binary Mental Model**: The agent's cognitive path remains crystal clear:
   - Check `design.md` to identify the relevant domain.
   - Inspect `.design/<file>.design.md` via `view_file` to retrieve exact code recipes and constraints.

---

## 5. Architectural Memory & Agent Integration

The design system architecture interfaces directly with the other core orchestrator systems:
- **`agent-system-architecture`**: `AGENTS.md` and `.rules/frontend-architecture.rules.md` declare the mandatory trigger: *"You MUST inspect `design.md` and relevant `.design/*.design.md` before generating any UI/UX, styling, or frontend code."*
- **`memory-system-architecture`**: Major design system changes (e.g., migrating an icon set, adopting a new motion library) are permanently recorded into `.memory/frontend.memory.md` using the Date/Decision/Why/Alternatives format.
- **`doc-writing`**: All `design.md` and `.design/*.design.md` files strictly follow the `doc-writing` standard (YAML frontmatter, Notion-tier alerts, Mermaid topology, formatted tables).
