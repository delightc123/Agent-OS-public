---
title: "Design System Lifecycle, Migration & Maintenance Protocols"
description: "Step-by-step procedures for scaffolding new design systems, refactoring legacy monolithic documents, atomic updates, and QA audits."
date: "2026-10-02"
last_updated: "2026-10-02"
author: "Lead Systems Architect & Design Orchestrator"
category: "spec"
status: "approved"
tags: ["design-system", "lifecycle", "migration", "refactoring", "maintenance"]
---

# Design System Lifecycle, Migration & Maintenance Protocols

> **Core Invariant**: Design systems evolve through **surgical, domain-specific updates**. Root `design.md` is strictly protected against line bloating (< 150–200 lines). Deep token changes, component recipes, and motion adjustments are applied exclusively to their corresponding `.design/<domain>.design.md` files.

---

## 1. Scaffolding a New Design System

When initializing a design system for a greenfield project or undocumented codebase:

```mermaid
flowchart TD
    S1[1. Audit Brand & Aesthetics] --> S2[2. Create Flat /.design/ Directory]
    S2 --> S3[3. Populate Domain Design Files]
    S3 --> S4[4. Scaffold Root design.md Router]
    S4 --> S5[5. Bind Reference Map into AGENTS.md]
```

### Step 1: Audit Brand & Aesthetics
- Determine primary canvas aesthetic (e.g., Bleeding-Edge Dark FinTech, Clean Light B2B, Neo-brutalist).
- Identify dark/light mode rules (permanent dark vs toggled).
- Select core typography families and brand gradient spectrums.

### Step 2: Create Flat `/.design/` Directory
- Create `/.design/` at the repository root.
- Never create subdirectories like `/.design/archive/` or `/.design/legacy/`.

### Step 3: Populate Core Domain Files
- Scaffold standard domain files based on project scope:
  - `tokens.design.md`
  - `theme.design.md`
  - `typography.design.md`
  - `components.design.md`
  - `motion.design.md`
  - `layout.design.md`
  - `dependencies.design.md`
  - Surface files: `landing.design.md` and/or `dashboard.design.md` if applicable.

### Step 4: Author Lean Root `design.md` (< 150 lines)
- Declare Identity, Core Aesthetic Philosophy, and 5–8 Universal Invariants.
- Include a 15-line Active Visual Tokens Snapshot.
- Build the **Design Reference Map** table with actionable trigger conditions.
- Specify the Maintenance Protocol.

### Step 5: Bind Reference Map into `AGENTS.md`
- Add the mandatory progressive loading invariant to `AGENTS.md`:
  > *"Before writing or modifying any UI, UX, styling, or frontend components, you MUST inspect `design.md` and view the relevant `.design/*.design.md` file."*

---

## 2. Refactoring Legacy / Monolithic Design Documents

When migrating legacy design files (such as massive `.context/*Design-System.md` files or a bloated 800+ line markdown doc):

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Engineer / Agent
    participant Legacy as Legacy Monolith (.context/*.md)
    participant DesignDir as Flat /.design/
    participant Index as Root design.md
    participant Memory as .memory/frontend.memory.md

    Dev->>Legacy: 1. Extract tokens, components, motion, and layout
    Dev->>DesignDir: 2. Write cohesive domain files (.design/*.design.md)
    Dev->>Index: 3. Construct lean root design.md router (< 150 lines)
    Dev->>Memory: 4. Log migration decision (Date/Decision/Why/Alternatives)
    Dev->>Legacy: 5. Deprecate or archive legacy document safely
```

### Migration Checklist:
- [ ] **Extract Visual Tokens**: Move CSS variables, hex codes, and border radii into `.design/tokens.design.md`.
- [ ] **Extract Atomic Components**: Move button, card, and modal recipes into `.design/components.design.md`.
- [ ] **Extract Responsive Paradigms**: Move Vaul drawer and mobile dock rules into `.design/layout.design.md`.
- [ ] **Extract Motion Curves**: Move GSAP and Framer Motion easing into `.design/motion.design.md`.
- [ ] **Verify Zero Loss**: Ensure no code recipes, forbidden context rules, or autofill hacks were dropped during migration.
- [ ] **Log Migration in Memory**: Record migration in `.memory/frontend.memory.md`.

---

## 3. Atomic Update Protocol

When modifying or expanding the design system:

### For Architectural or Token Changes:
1. **Target the Domain File**: Edit the specific `.design/<domain>.design.md` file (e.g., adding a new badge recipe in `components.design.md`).
2. **Preserve Root Index**: Do **NOT** copy full component code or large CSS blocks into root `design.md`. Keep `design.md` strictly as a router.
3. **Update Token Snapshot (If Critical)**: Only if a foundational brand color or universal font changes, update the 3-line entry in the `design.md` snapshot.
4. **Log Major Decisions**: Record breaking or architectural design changes in `.memory/frontend.memory.md` using the Date/Decision/Why/Alternatives format.

---

## 4. Verification & QA Audit Checklist

Before finalizing any frontend task, verify alignment against the design system:

```markdown
### Design System Verification Checklist:

- [ ] **Canvas Integrity**: Is background canvas locked to the exact `--background` token (`#000000`), avoiding unapproved dark colors (`zinc-900`, `slate-950`)?
- [ ] **Atomic Hierarchy**: Do components strictly respect Brad Frost's hierarchy (Atoms → Molecules → Organisms)?
- [ ] **Context Gates**: Are shader-based animations (like Liquid Metal) isolated to stand-alone pages and never nested inside modals or cards?
- [ ] **Responsive Overlays**: Do dialogs automatically convert to Vaul bottom drawers on viewports < 1024px?
- [ ] **Form Neutral Consistency**: Do form inputs override WebKit autofill yellow/blue backgrounds in `globals.css`? Does typed text color match placeholder?
- [ ] **Empty States**: Are zero-data states clean and transparent, free from heavy glass cards?
- [ ] **Icon Standards**: Are Lucide icons locked to standard sizing (`16px`/`h-4 w-4`) and approved stroke weights?
- [ ] **Tactile Feedback**: Do interactive buttons feature tactile click physics (`active:scale-95` or `scale-[0.975]`)?
```
