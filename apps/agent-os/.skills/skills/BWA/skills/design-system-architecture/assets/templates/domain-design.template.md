# [Domain Name] Design System Specification

**Scope:** `/.design/[domain].design.md`
**Status:** Active — Authority for [Tokens / Components / Motion / Layout].

---

## 1. Domain Invariants & Rules

1. [Invariant 1 — Non-negotiable constraint]
2. [Invariant 2 — Non-negotiable constraint]
3. [Invariant 3 — Non-negotiable constraint]

---

## 2. Approved Implementation Patterns & Recipes

### [Recipe / Pattern Name]
- **File / Canonical Path:** `src/components/ui/...`
- **Atomic Tier:** [Atom | Molecule | Organism]

```tsx
// Fully executable, copy-pasteable component recipe
```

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
| [e.g., Heavy glass empty state] | Creates visual clutter on zero records | Minimal transparent `py-16 text-center` |
| [e.g., Unscaled Lucide icons] | Breaks visual hierarchy | Locked to `h-4 w-4` (16px) |

---

## 4. Verification & QA Checklist

- [ ] [Audit check 1]
- [ ] [Audit check 2]
