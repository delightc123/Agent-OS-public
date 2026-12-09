---
title: "Domain Design Clusters & Anti-Micro-File Standard"
description: "Taxonomy of domain design files in /.design/, standard cluster boundaries, anti-micro-file invariants, and trigger contracts."
date: "2026-10-02"
last_updated: "2026-10-02"
author: "Lead Systems Architect & Design Orchestrator"
category: "spec"
status: "approved"
tags: ["design-system", "domain-clusters", "taxonomy", "anti-micro-file", "tokens"]
---

# Domain Design Clusters & Anti-Micro-File Standard

> **Core Invariant**: Every `.design.md` file in `/.design/` must represent a substantive, cohesive domain cluster (**100–500 lines**). Creating 5-to-15-line micro-files for individual components (e.g., `button.design.md`, `badge.design.md`) is strictly forbidden.

---

## 1. The Anti-Micro-File Invariant

A major failure mode in design system management is **file fragmentation**. When an agent creates an individual file for every button, input, or color token:
1. Directory listings swell to dozens of scattered markdown files.
2. Cross-cutting rules (e.g., how buttons interact with card surfaces) are lost in isolated files.
3. Agents waste roundtrips scanning and reading fragmented notes.

### The Cluster Sizing Standard:
- **Prohibited**: Micro-files (< 50 lines) dedicated to a single atom.
- **Enforced**: Cohesive domain clusters (100–500 lines) that group related visual primitives, atomic recipes, and layout paradigms into authoritative units.

```mermaid
flowchart LR
    subgraph AntiPattern [PROHIBITED: Micro-File Fragmentation]
        A1[button.design.md]
        A2[badge.design.md]
        A3[input.design.md]
        A4[avatar.design.md]
        A5[card.design.md]
    end

    subgraph ApprovedCluster [ENFORCED: Cohesive Domain Cluster]
        B1["components.design.md<br/>• Atoms: Buttons, Inputs, Badges<br/>• Molecules: StatCards, SearchBars<br/>• Organisms: Modals, Headers<br/>• Allowed vs Forbidden Contexts"]
    end
```

---

## 2. Standard Domain Taxonomy

A production-grade design system in `/.design/` categorizes its design engineering specifications into the following standard domain clusters:

| Domain File | Core Scope & Responsibilities | Triggers (Read when...) |
| :--- | :--- | :--- |
| `tokens.design.md` | CSS variables, hex color palettes, gradients, border radiuses, backdrop blur levels, box-shadows, z-index stack | Editing `globals.css`, modifying color palettes, configuring Tailwind themes, setting shadow elevations |
| `theme.design.md` | Mode invariants (permanent dark vs light/dark), surface depth tiers (base vs card vs modal), ambient lighting & fluid cycles | Adding new background surfaces, changing dark/light mode behavior, configuring ambient canvas glows |
| `typography.design.md` | Font stacks, heading tracking rules, tabular numerals, text effects (Liquid Metal, ShinyText, Brand Gradient) | Styling titles, rendering KPI financial metrics, configuring font families, creating display text |
| `components.design.md` | Brad Frost Atomic Design recipes: Atoms (`Neumorphism3DButton`, `GlassCTA`), Molecules, Organisms, context restrictions | Building or editing buttons, cards, modals, dropdowns, badges, or evaluating component usage |
| `motion.design.md` | Framer Motion layout springs (`layoutId`), GSAP timelines/ScrollTrigger, tactile click physics (`active:scale-95`) | Writing animations, scroll effects, entrance sequences, hover transitions, or tactile button feedback |
| `layout.design.md` | Breakpoints, mobile bottom tab bar & Vaul drawers vs desktop sidebar & dialogs, grid degradation | Building responsive layouts, modals, sheets, navigation headers, sidebars, or responsive grid systems |
| `forms-and-states.design.md` | Neutral consistency, WebKit autofill overrides, minimal empty states, loading skeletons | Building forms, inputs, autofill styles, zero-data empty states, error banners, or skeleton screens |
| `dependencies.design.md` | Lucide icon stroke/weights (`16px`/`h-4 w-4`), approved component libraries (Radix, Vaul), WebGL shaders | Importing icons, adding third-party UI packages, integrating canvas/WebGL shaders, managing asset specs |
| `landing.design.md` | High-conversion marketing aesthetics, hero laser flows, iridescent hover CTAs, GSAP ScrollTrigger | Building or editing marketing pages, landing hero sections, feature carousels, public footer sections |
| `dashboard.design.md` | High-density SaaS application UI, KPI metrics, fixed-height modals with tab sidebars, investor panels | Building or editing application dashboards, data tables, account settings dialogs, user profile views |

---

## 3. Surface & Scoped Clusters (Monorepos)

When an organization maintains multiple distinct product surfaces with fundamentally different user contexts, the design system splits surface-specific rules into dedicated surface clusters while inheriting foundational tokens:

### The Example SaaS Archetype:
1. **Marketing Surface (`landing.design.md`)**:
   - Focus: High-trust, ambient, conversion-driven visual drama.
   - Core primitives: Top-down WebGL fluid lasers (`LaserFlow`), volumetric side rays (`SideRays`), 3D typography reveals (`rotationX: -20` to `0`), and long-fade ambient hover transitions (`duration-1000 ease-in-out`).
2. **Dashboard Surface (`dashboard.design.md`)**:
   - Focus: High-density, tactile, instant-feedback data interface.
   - Core primitives: Pure black `#000000` canvas, glassmorphic cards (`bg-white/[0.04]` + `backdrop-blur-xl`), fixed-height modals with internal scrolling, mobile Vaul drawers, and Neumorphism 3D buttons.

---

## 4. Trigger Contract for the Reference Map

The root `design.md` must link each domain cluster using **behavior-based, imperative trigger conditions**:

```markdown
## Design Reference Map

Before writing or editing any UI, UX, styling, or frontend code in a domain below, you MUST inspect its rule file via `view_file`:

| Domain | File Path | Triggers (Read when...) |
| :--- | :--- | :--- |
| **Tokens & Theme** | `.design/tokens.design.md` | Modifying CSS variables, color palettes, glass blurs, or surface elevations |
| **Atomic Components** | `.design/components.design.md` | Building or editing buttons, cards, badges, dropdowns, or atomic UI primitives |
| **Motion & Physics** | `.design/motion.design.md` | Implementing Framer Motion springs, GSAP timelines, or tactile click physics |
| **Layout & Responsive** | `.design/layout.design.md` | Creating responsive screens, mobile drawers, desktop sidebars, or modals |
| **Forms & States** | `.design/forms-and-states.design.md` | Building form inputs, autofill styles, empty state fallbacks, or skeletons |
| **Dependencies & Icons** | `.design/dependencies.design.md` | Importing Lucide icons, adding UI component libraries, or WebGL shaders |
| **Landing Surface** | `.design/landing.design.md` | Working on public marketing pages, hero laser flows, or GSAP scroll reveals |
| **Dashboard Surface** | `.design/dashboard.design.md` | Working on investor dashboards, admin panels, KPI cards, or account settings |
```

> [!TIP]
> **Action-Oriented Triggers**: Avoid vague descriptions like `"styles and things"`. Always specify exact technical operations like `"modifying CSS variables, color palettes, glass blurs"`.
