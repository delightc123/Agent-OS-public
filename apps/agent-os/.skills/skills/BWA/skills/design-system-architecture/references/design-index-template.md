---
title: "Production Templates: Root design.md and Domain Design Files"
description: "Drop-in production templates for root design.md, domain design clusters (.design/*.design.md), and subproject pointer files."
date: "2026-10-02"
last_updated: "2026-10-02"
author: "Lead Systems Architect & Design Orchestrator"
category: "spec"
status: "approved"
tags: ["design-system", "templates", "boilerplate", "drop-in"]
---

# Production Templates: Root design.md and Domain Design Files

> **Usage**: Copy and populate these templates when establishing or refactoring a design system architecture.

---

## 1. Master Root `design.md` Template (< 150 lines)

```markdown
# [Project Name] — Design System Architecture & Master Index

> **Aesthetic Identity**: [e.g., Bleeding-Edge 2026 Institutional FinTech / Ultra-Minimal Ambient SaaS]
> **Status**: Active — All UI, UX, styling, and frontend implementations MUST strictly comply.

---

## 1. Universal Design Invariants (Non-Negotiables)

1. **Canvas Integrity**: Universal canvas background is locked to \`#000000\` (pure black). No \`zinc-900\` or \`slate-950\`.
2. **Permanent Dark Mode**: The app is permanently dark. The \`dark\` class is forced on \`<html>\`. No light toggle.
3. **Atomic Hierarchy**: Strictly respect Brad Frost's Atomic Design (Atoms → Molecules → Organisms → Templates → Pages).
4. **Responsive Overlays**: Modals MUST automatically convert into Vaul bottom drawers on viewports < 1024px.
5. **Form Neutral Consistency**: Typed form text matches placeholder color. WebKit autofill backgrounds are strictly overridden.
6. **Zero Guesswork**: Never introduce ad-hoc CSS colors, arbitrary margins, or unapproved third-party UI components.

---

## 2. Active Visual Tokens (Snapshot)

| Token | Value | Role |
| :--- | :--- | :--- |
| **Canvas Background** | \`#000000\` | Universal canvas |
| **Primary Foreground** | \`#f1f5f9\` | High-contrast body text |
| **Brand Accent Gradient** | \`#7e22ce\` → \`#ec4899\` | Primary brand accent and glow |
| **Surface Glass** | \`bg-white/[0.04]\` + \`backdrop-blur-xl\` | Cards, panels, and widgets |
| **Surface Modal / Dropdown** | \`#0F0F0F\` | Solid charcoal high-density dialogs |
| **Typography Family** | Sans: \`Inter\` / Geist | Display & body hierarchy |

---

## 3. Design Reference Map

Before writing or modifying any frontend code in a domain below, you MUST inspect its rule file via \`view_file\`:

| Domain | Rule File | Triggers (Read when...) |
| :--- | :--- | :--- |
| **Tokens & Theme** | \`.design/tokens.design.md\` | Editing CSS variables, modifying color palettes, configuring surface layers |
| **Typography & Text** | \`.design/typography.design.md\` | Styling headings, tabular numbers, liquid metal or shiny text effects |
| **Atomic Components** | \`.design/components.design.md\` | Building buttons, cards, dialogs, badges, or evaluating component usage |
| **Motion & Physics** | \`.design/motion.design.md\` | Adding Framer Motion springs, GSAP timelines, or tactile click physics |
| **Layout & Responsive** | \`.design/layout.design.md\` | Building responsive layouts, Vaul drawers, sidebars, or responsive grids |
| **Forms & States** | \`.design/forms-and-states.design.md\`| Building form inputs, autofill styles, empty state fallbacks, skeletons |
| **Dependencies & Icons**| \`.design/dependencies.design.md\` | Importing Lucide icons, adding UI component libraries, WebGL shaders |
| **Landing Surface** | \`.design/landing.design.md\` | Marketing hero laser flows, 3D text reveals, GSAP ScrollTrigger |
| **Dashboard Surface** | \`.design/dashboard.design.md\` | Investor dashboards, KPI cards, account settings dialogs, tables |

---

## 4. Maintenance & Atomic Update Protocol

1. **Keep Root Lean**: Never paste component code or full CSS stylesheets into this file.
2. **Target Domains**: Append or edit rules exclusively in the matching \`.design/<domain>.design.md\` file.
3. **Log Architectural Changes**: Record permanent design decisions into \`.memory/frontend.memory.md\`.
```

---

## 2. Domain Design Cluster Template (`.design/<domain>.design.md`)

```markdown
# [Domain Name] Design System Specification

**Scope:** \`/.design/[domain].design.md\`
**Status:** Active — Authority for [Tokens / Components / Motion / Layout].

---

## 1. Domain Invariants & Rules

1. [Invariant 1 — Non-negotiable constraint]
2. [Invariant 2 — Non-negotiable constraint]
3. [Invariant 3 — Non-negotiable constraint]

---

## 2. Approved Implementation Patterns & Recipes

### [Recipe / Pattern Name]
- **File / Canonical Path:** \`src/components/ui/... \`
- **Atomic Tier:** [Atom | Molecule | Organism]

\`\`\`tsx
// Fully executable, copy-pasteable component recipe
\`\`\`

- **Visual & Interaction Behavior:**
  - Surface:
  - Border:
  - Motion / Hover:
  - Tactile Click:

- **Context Boundaries:**
  - ✅ **ALLOWED:** [Where this component belongs]
  - ❌ **FORBIDDEN:** [Where this component is prohibited]

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why It Is Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| [e.g., Heavy glass empty state] | Creates visual clutter on zero records | Minimal transparent \`py-16 text-center\` |
| [e.g., Unscaled Lucide icons] | Breaks visual hierarchy | Locked to \`h-4 w-4\` (16px) |

---

## 4. Verification & QA Checklist

- [ ] [Audit check 1]
- [ ] [Audit check 2]
```

---

## 3. Monorepo Subproject Pointer Template (`apps/<app>/design.md`)

```markdown
# [App Name] — Design System Scope & Local Pointers

> **Parent Architecture**: This application derives directly from the root design system at \`/.design/\`.

---

## 1. Parent Design References

Before building UI in this app, inspect the parent rules:
- **Foundational Tokens:** \`../../.design/tokens.design.md\`
- **Atomic Components:** \`../../.design/components.design.md\`
- **Motion Language:** \`../../.design/motion.design.md\`
- **Surface Specification:** \`../../.design/[dashboard|landing].design.md\`

---

## 2. App-Specific Invariants & Scope Boundaries

1. **Scoped Isolation:** Components built inside \`apps/[app]/src/components\` must not be imported into sibling applications directly.
2. **Surface Specialization:** [e.g., Uses Neumorphism3DButton for all header controls; uses Vaul drawer for all mobile overlays].
```
