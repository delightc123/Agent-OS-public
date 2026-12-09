# [App Name] — Design System Scope & Local Pointers

> **Parent Architecture**: This application derives directly from the root design system at `/.design/`.

---

## 1. Parent Design References

Before building UI in this app, inspect the parent rules:
- **Foundational Tokens:** `../../.design/tokens.design.md`
- **Atomic Components:** `../../.design/components.design.md`
- **Motion Language:** `../../.design/motion.design.md`
- **Surface Specification:** `../../.design/[dashboard|landing].design.md`

---

## 2. App-Specific Invariants & Scope Boundaries

1. **Scoped Isolation:** Components built inside `apps/[app]/src/components` must not be imported into sibling applications directly.
2. **Surface Specialization:** [e.g., Uses Neumorphism3DButton for all header controls; uses Vaul drawer for all mobile overlays].
