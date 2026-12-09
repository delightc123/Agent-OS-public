---
title: "Living Design System Revamp & Memory Sync Protocol"
description: "Protocol for updating, revamping, and syncing UI components and design tokens when user-approved changes occur, preventing drift across future chat sessions."
date: "2026-10-03"
last_updated: "2026-10-03"
author: "Lead Systems Architect & Design Orchestrator"
category: "spec"
status: "approved"
tags: ["design-system", "revamp", "sync", "memory-sync", "living-system"]
---

# Living Design System Revamp & Memory Sync Protocol

> **Core Axiom**: A design system is not a static museum piece. When a human developer redesigns or approves a new UI component, the design system must be **surgically and immediately updated in `/.design/`** so that all future agent sessions and subagents inherit the new design automatically.

---

## 1. The Component Revamp Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer / User
    participant Agent as AI Agent (Executor)
    participant Code as Component Code (src/components/...)
    participant Design as Design System (/.design/components.design.md)
    participant Memory as Architectural Memory (.memory/frontend.memory.md)

    Dev->>Agent: "Revamp this modal button to use a liquid glass spotlight"
    Agent->>Code: 1. Implement and test new component styling
    Agent->>Dev: 2. Present visual implementation for human review
    Dev->>Agent: 3. "Looks great! I approve this new design."
    Agent->>Design: 4. Surgically update component recipe in /.design/
    Agent->>Memory: 5. Log permanent decision (Date/Decision/Why/Alternatives)
    Agent->>Dev: 6. Confirm component revamped and design system synced
```

---

## 2. Step-by-Step Revamp Protocol

### Step 1: Implement & Validate the Component Revamp
- Develop the updated component in code (`src/components/ui/...`).
- Ensure it respects atomic design and responsive paradigms (Vaul drawers on mobile, etc.).
- Never update the design system markdown *before* the user validates the visual result.

### Step 2: Solicit Explicit User Approval
- Once the component is rendered, request user confirmation:
  > *"Here is the revamped GlassCTA button with asymmetrical spotlight glow. Please confirm if this is approved as our new standard."*

### Step 3: Surgically Update `/.design/components.design.md`
Upon receiving confirmation:
1. Locate the component section in `/.design/components.design.md` (or create a new entry if an atom was born).
2. Update the TSX code recipe with exact Tailwind classes.
3. Update the visual behavior notes (surface, border, hover, active tactile physics).
4. Update or clarify context boundaries (where allowed vs where forbidden).

### Step 4: Cross-Sync with Architectural Memory
Log the permanent decision in `.memory/frontend.memory.md` following the standard four-part format:

```markdown
### 2026-10-03 — Revamped Modal CTAs to GlassCTA with Top-Right Spotlight

- **Decision**: Replaced raw Tailwind buttons inside modal dialogs with `<GlassCTA>` atom featuring `ellipse_at_top_right` purple spotlight.
- **Why**: Standard buttons felt flat and clashed with the glassmorphism surface. Shader-based LiquidMetal buttons cause WebGL rendering glitches inside Radix dialog portals.
- **Alternatives Rejected**:
  - *LiquidMetalButton*: Heavy WebGL context switches inside modal portals.
  - *Flat Charcoal Button*: Lacked brand glow and depth hierarchy.
- **System Impact**: Updated recipe in `/.design/components.design.md`. Applied across `apps/user` and `apps/admin` modals.
```

---

## 3. What NOT to Do (Revamp Anti-Patterns)

| Anti-Pattern | Why It Breaks the System | Correct Procedure |
| :--- | :--- | :--- |
| **Silent Code Changes** | Changing a component in JSX without updating `/.design/` causes future agents to revert it to the old pattern | Update `/.design/components.design.md` immediately upon user approval |
| **Premature System Edits** | Updating `/.design/` before the user has reviewed the visual result in the browser | Only update after explicit user approval |
| **Bloating Root `design.md`** | Pasting the new component recipe into root `design.md` | Keep root `design.md` lean (< 150 lines); edit the domain file in `/.design/` |
| **Skipping Memory Logging** | Updating the component without logging the "Why" in `.memory/` | Always log the decision and rejected alternatives in `.memory/frontend.memory.md` |
