---
title: "Design Token & Component Recipe Anatomy"
description: "Standardized structural anatomy for writing locked-down tokens, atomic component recipes, form rules, and responsive paradigms in .design/."
date: "2026-10-02"
last_updated: "2026-10-02"
author: "Lead Systems Architect & Design Orchestrator"
category: "spec"
status: "approved"
tags: ["design-system", "tokens", "recipes", "glassmorphism", "neumorphism", "vaul"]
---

# Design Token & Component Recipe Anatomy

> **Core Invariant**: Every component recipe and design token documented in `/.design/` must be **exact, executable, and zero-guesswork**. Ambiguous descriptions ("make it look modern") are strictly prohibited. Recipes must specify exact CSS variables, Tailwind classes, atomic tiers, and context boundaries.

---

## 1. Anatomy of a Locked-Down Design Token

Tokens must be recorded with their CSS variable name, raw HEX/HSL value, and precise semantic usage:

```markdown
### Color Tokens & Dynamic Variables

Defined as CSS custom properties in `globals.css`:

| Token | Value | Semantic Role & Surface Tier |
|---|---|---|
| `--background` | `#000000` | Universal canvas background. Forced permanently dark. |
| `--foreground` | `#f1f5f9` | High-contrast primary body text. |
| `--brand-from` | `#7e22ce` | Brand gradient start (Dark Purple). |
| `--brand-to` | `#ec4899` | Brand gradient end (Pink). |
| `--brand-secondary`| `#8b5cf6` | Secondary gradient accent (Purple-Blue). |
| `--metal-from` | `#e2e8f0` | Titanium shimmer gradient start. |
| `--metal-mid` | `#94a3b8` | Titanium shimmer gradient mid. |
| `--metal-to` | `#cbd5e1` | Titanium shimmer gradient end. |
| `--glass-bg` | `rgba(255,255,255,0.04)` | Card and surface glass background. |
| `--glass-border` | `rgba(255,255,255,0.08)` | Subtle translucent rim light border. |
| `--surface-modal`| `#0F0F0F` | High-density dialog and dropdown solid charcoal surface. |
```

---

## 2. Anatomy of an Atomic Component Recipe

Every component recipe in `.design/components.design.md` must follow a 5-part anatomy:
1. **Header & Atomic Tier**: Component name + Brad Frost classification (Atom, Molecule, Organism).
2. **File Location**: Canonical component path in the codebase.
3. **Executable TSX Snippet**: Production-ready code with exact Tailwind classes.
4. **Visual & Interaction Behavior**: Surface, border, spotlight glow, resting state, active click physics.
5. **Context Boundaries (Allowed vs. Forbidden)**: Explicit constraints on where the component may and may not be rendered.

### Example: GlassCard Recipe (Atom)

```markdown
#### GlassCard (Atom)
- **File:** `src/components/ui/glass-card.tsx`
- **Usage:** Wraps cards, summary widgets, and overview panels.

\`\`\`tsx
import { GlassCard } from "@/components/ui/glass-card"

<GlassCard className="p-6">
  {/* Content */}
</GlassCard>

// With hover spotlight glow:
<GlassCard withHoverGlow className="p-6">
  {/* Content */}
</GlassCard>
\`\`\`

- **Visual Recipe:**
  - `bg-white/[0.04]` — Frosted glass depth
  - `backdrop-blur-xl` — 20px hardware-accelerated blur
  - `border border-white/[0.08]` — Subtle rim light
  - Top-edge highlight: `via-white/20` gradient line
- **Context Boundaries:**
  - ✅ **ALLOWED**: Dashboard overview panels, KPI metrics, stand-alone feature grids.
  - ❌ **FORBIDDEN**: Do NOT wrap zero-data empty states in heavy GlassCards. Do NOT nest GlassCards inside other GlassCards.
```

---

## 3. Advanced Component Recipes & Context Gates

### Example: Liquid Metal CTA vs. GlassCTA Gate

A classic multi-agent failure mode is using heavy, shader-based buttons inside tight modal dialogs. Recipes must establish clear context gates:

```markdown
#### Liquid Metal CTA Button (Atom)
- **Usage:** Primary hero CTAs on stand-alone landing or dashboard pages ONLY.
- **Restriction:** Strictly **FORBIDDEN** inside popups, modal dialogs, side-peeks, or cards. Heavy WebGL animations degrade rendering inside portals. Use `<GlassCTA>` instead.

\`\`\`tsx
<div className="relative inline-flex rounded-xl overflow-hidden p-[1px] active:scale-95 transition-all duration-200">
  {/* Animated spinning light for the border */}
  <div className="absolute inset-[-100%] animate-[spin_3s_linear_infinite] bg-[conic-gradient(from_0deg,transparent_0_270deg,rgba(168,85,247,1)_360deg)]" />

  {/* Actual Button Surface */}
  <button className="group relative inline-flex items-center justify-center gap-2 rounded-[11px] bg-[#0F0F0F] px-6 py-3 text-sm font-medium text-white outline-none w-full h-full overflow-hidden">
    <div className="absolute inset-0 rounded-[11px] bg-white/[0.04] backdrop-blur-xl border border-white/[0.08] bg-[radial-gradient(ellipse_at_top_right,rgba(168,85,247,0.25),transparent_60%)] shadow-[0_1px_0_0_rgba(255,255,255,0.05)_inset,0_-1px_0_0_rgba(0,0,0,0.3)_inset] group-hover:shadow-[0_0_30px_rgba(168,85,247,0.3)] transition-all duration-200" />
    <span className="relative z-10">Submit</span>
  </button>
</div>
\`\`\`

#### GlassCTA Button (Modal & Card Default)
- **Usage:** The standard CTA inside Modals, Cards, and Side-Peeks.

\`\`\`tsx
<button className="group relative inline-flex items-center justify-center gap-2 rounded-xl bg-[#0F0F0F] px-6 py-2.5 text-sm font-medium text-white outline-none overflow-hidden transition-all duration-200 active:scale-95">
  <div className="absolute inset-0 rounded-xl bg-white/[0.04] backdrop-blur-xl border border-white/[0.08] bg-[radial-gradient(ellipse_at_top_right,rgba(168,85,247,0.25),transparent_60%)] shadow-[0_1px_0_0_rgba(255,255,255,0.05)_inset,0_-1px_0_0_rgba(0,0,0,0.3)_inset] group-hover:shadow-[0_0_30px_rgba(168,85,247,0.3)] transition-all duration-200" />
  <span className="relative z-10 flex items-center justify-center gap-2">Save Changes</span>
</button>
\`\`\`
```

---

## 4. Tactile Physics & Neumorphism

To ensure physical, tactile feel across all interactive controls:

```markdown
#### Neumorphism3DButton (Atom)
- **File:** `src/components/rareui/Neumorphism3DButton.tsx`
- **Usage:** Header icon triggers (Bell, Avatar, Settings), compact interactive controls.

\`\`\`tsx
<Neumorphism3DButton onClick={handleClick} className="h-10 w-10">
  <Bell className="h-4 w-4 text-slate-300" />
</Neumorphism3DButton>
\`\`\`

- **Physics Mechanics:**
  - **Resting**: Layered drop-shadow creates raised, metallic tactile depth.
  - **Pressed (`active:scale-[0.975]`)**: Instant inset shadow inversion simulates mechanical push-button depression.
```

---

## 5. Responsive Paradigms: Vaul Drawers vs. Dialogs

`.design/layout.design.md` must mandate the responsive transformation contract:

```markdown
### Viewport Overlay Paradigm

| Device Viewport | Breakpoint | Navigation | Overlay / Dialog Paradigm |
|---|---|---|---|
| **Mobile** (`< 768px`) | `default` | Bottom Dock / Tab Bar | **Vaul Bottom Drawer** (auto-height, pull handle, swipe down) |
| **Tablet** (`768px - 1023px`) | `md:` | Bottom Dock / Tab Bar | **Vaul Bottom Drawer** (centered max-w-md, pull handle) |
| **Desktop** (`>= 1024px`) | `lg:`, `xl:` | Left Fixed Sidebar | **Centered Dialog Modal** (`bg-[#0F0F0F] rounded-[2rem]`) |

#### Vaul Drawer Implementation Rules:
1. **No Manual 'X' Close Buttons**: Users swipe down or tap backdrop to dismiss.
2. **Auto-Height**: Use `h-auto max-h-[96vh]` with `overflow-y-auto`. Never lock to rigid snap points that leave empty bottom gaps.
3. **Drag Pill Handle**: Mandatory top pill: `<div className="bg-white/20 h-1.5 w-12 rounded-full mx-auto my-3" />`.
```

---

## 6. Form Neutral Consistency & Autofill Overrides

Form inputs must never shift background or text colors upon user interaction or browser autofill:

```markdown
### Rule of Neutral Consistency

Form inputs must maintain identical visual weight across default, focus, and autofill states:
- **Typed text color** (`text-neutral-500` or `text-muted-foreground`) MUST match placeholder text color. Never use `text-white` for typed text if placeholder is grey.
- **Autofill Overrides**: Mandatory `globals.css` WebKit autofill override to eliminate ugly browser yellow/blue fills:

\`\`\`css
/* Mandatory in globals.css */
input:-webkit-autofill,
input:-webkit-autofill:hover, 
input:-webkit-autofill:focus, 
input:-webkit-autofill:active {
  -webkit-box-shadow: 0 0 0 30px transparent inset !important;
  -webkit-text-fill-color: #737373 !important; /* text-neutral-500 */
  transition: background-color 5000s ease-in-out 0s;
}
\`\`\`
```

---

## 7. Minimalist Empty States

Empty states (zero-data fallbacks) must **never** be wrapped in heavy glass cards:

```markdown
### Empty States Standard

\`\`\`tsx
// ✅ CORRECT — Minimal, transparent, breathable
<div className="py-16 text-center">
  <p className="text-sm text-neutral-600">No records found.</p>
</div>

// ❌ WRONG — Never wrap empty states in heavy cards
<div className="glass-surface rounded-2xl p-10 text-center">
  <p>No records found.</p>
</div>
\`\`\`
```
