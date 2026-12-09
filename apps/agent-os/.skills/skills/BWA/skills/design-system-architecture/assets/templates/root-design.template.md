# [Project Name] — Design System Architecture & Master Index

> **Aesthetic Identity**: [e.g., Bleeding-Edge 2026 Institutional FinTech / Ultra-Minimal Ambient SaaS]
> **Status**: Active — All UI, UX, styling, and frontend implementations MUST strictly comply.

---

## 1. Universal Design Invariants (Non-Negotiables)

1. **Canvas Integrity**: Universal canvas background is locked to `#000000` (pure black). No `zinc-900` or `slate-950`.
2. **Permanent Dark Mode**: The app is permanently dark. The `dark` class is forced on `<html>`. No light toggle.
3. **Atomic Hierarchy**: Strictly respect Brad Frost's Atomic Design (Atoms → Molecules → Organisms → Templates → Pages).
4. **Responsive Overlays**: Modals MUST automatically convert into Vaul bottom drawers on viewports < 1024px.
5. **Form Neutral Consistency**: Typed form text matches placeholder color. WebKit autofill backgrounds are strictly overridden.
6. **Zero Guesswork**: Never introduce ad-hoc CSS colors, arbitrary margins, or unapproved third-party UI components.

---

## 2. Active Visual Tokens (Snapshot)

| Token | Value | Role |
| :--- | :--- | :--- |
| **Canvas Background** | `#000000` | Universal canvas |
| **Primary Foreground** | `#f1f5f9` | High-contrast body text |
| **Brand Accent Gradient** | `#7e22ce` → `#ec4899` | Primary brand accent and glow |
| **Surface Glass** | `bg-white/[0.04]` + `backdrop-blur-xl` | Cards, panels, and widgets |
| **Surface Modal / Dropdown** | `#0F0F0F` | Solid charcoal high-density dialogs |
| **Typography Family** | Sans: `Inter` / Geist | Display & body hierarchy |

---

## 3. Design Reference Map

Before writing or modifying any frontend code in a domain below, you MUST inspect its rule file via `view_file`:

| Domain | Rule File | Triggers (Read when...) |
| :--- | :--- | :--- |
| **Tokens & Theme** | `.design/tokens.design.md` | Editing CSS variables, modifying color palettes, configuring surface layers |
| **Typography & Text** | `.design/typography.design.md` | Styling headings, tabular numbers, liquid metal or shiny text effects |
| **Atomic Components** | `.design/components.design.md` | Building buttons, cards, dialogs, badges, or evaluating component usage |
| **Motion & Physics** | `.design/motion.design.md` | Adding Framer Motion springs, GSAP timelines, or tactile click physics |
| **Layout & Responsive** | `.design/layout.design.md` | Building responsive layouts, Vaul drawers, sidebars, or responsive grids |
| **Forms & States** | `.design/forms-and-states.design.md`| Building form inputs, autofill styles, empty state fallbacks, skeletons |
| **Dependencies & Icons**| `.design/dependencies.design.md` | Importing Lucide icons, adding UI component libraries, WebGL shaders |
| **Landing Surface** | `.design/landing.design.md` | Marketing hero laser flows, 3D text reveals, GSAP ScrollTrigger |
| **Dashboard Surface** | `.design/dashboard.design.md` | Investor dashboards, KPI cards, account settings dialogs, tables |

---

## 4. Maintenance & Atomic Update Protocol

1. **Keep Root Lean**: Never paste component code or full CSS stylesheets into this file.
2. **Target Domains**: Append or edit rules exclusively in the matching `.design/<domain>.design.md` file.
3. **Log Architectural Changes**: Record permanent design decisions into `.memory/frontend.memory.md`.
