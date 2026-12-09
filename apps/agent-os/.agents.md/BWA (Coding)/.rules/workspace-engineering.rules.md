---
title: "Workspace Tooling & Precision Engineering Rules"
description: "Governs package management (`pnpm`), surgical change hygiene, the \"Zero Guesswork\" research loop, impact audits, and compiler rigor across the workspace."
date: "2026-12-08"
category: "guide"
status: "draft"
tags: ["agents", "workspace", "governance"]
author: "Agent OS maintainers"
---

# Workspace Tooling & Precision Engineering Rules

> **Scope**: Governs package management (`pnpm`), surgical change hygiene, the "Zero Guesswork" research loop, impact audits, and compiler rigor across the workspace.

---

## 1. Domain Invariants (Hard Constraints)

1. **Exclusively `pnpm`**: `pnpm` is the sole package manager for the workspace. Never execute `npm`, `npx`, or `yarn`.
2. **Workspace Dependency Protocol**: Internal shared packages must declare `"workspace:*"` in `package.json`. Every dependency used must be explicitly listed in local `package.json` to prevent phantom dependency errors under strict symlink linkers.
3. **Surgical Changes Hygiene**:
   - Touch only what you must. Clean up only your own mess.
   - Never "improve" adjacent code, comments, or formatting outside the task scope.
   - Never refactor things that are not broken.
   - When your edits create orphans, remove imports/variables that your changes made unused. Do not touch pre-existing dead code unless asked.
   - *The Test*: Every single changed line must trace directly to the active requirement.
4. **The "Zero Guesswork" Protocol**:
   - Never guess library syntax or function signatures.
   - If any validation command (`tsc`, `lint`, `test`) fails, your first action is **Research**, not guessing a speculative fix.
   - Verify external APIs against current primary documentation and check repository code for local behavior. Use Context7 or DeepWiki when available.
5. **No Type Tape (`any` / `as unknown`)**:
   - "Almost right" code is worse than broken code.
   - Never use `any` or `as unknown` as a temporary bridge to silence compiler errors. Resolve the underlying type definition cleanly.
6. **Overconfidence Suppression & 3-Way Audit**:
   - Never assume you know the contents of a file without reading it in the current turn.
   - If a fix fails twice, STOP immediately. Conduct a 3-way audit (Manual file read + Documentation check + Comparative analysis) and explain the discrepancy to the user before attempting a third fix.
7. **Comprehensive Downstream Fallout Audit**:
   - Before modifying a shared hook, component, or utility, run a `grep_search` to identify every file importing it. You are forbidden from fixing one file while breaking three others.
8. **Manual Terminal Command Safety**:
   - Advanced terminal commands and long-running installation scripts must be given to the user to run manually when appropriate.
9. **Programmatic Execution & Tool Batching ("Code Mode")**:
   - Rather than running 5–10 individual commands or tool calls in a turn-by-turn conversational loop (which bloats context with intermediate logs and slows execution), compose multi-step inspections, batch operations, and verifications into a single programmatic scratch script (Python, Bash, or Node) or a chained one-line pipeline.
   - Enforce local goal assertions inside the script and emit only a concise synthesized summary to the agent context.

---

## 2. Approved Implementation Patterns

### Downstream Impact Search Before Refactoring
```bash
# Verify all consumers before modifying a shared utility
rg "useSharedSession" --glob "!node_modules/**"
```

### Programmatic Batching & Output Capping (Code Mode)
```bash
# Filter build errors to top 15 lines only, discarding passing noise
pnpm run build 2>&1 | grep -E "Error|error|Failed|ERR" | head -n 15 || echo "Build clean."
```

### Strict TypeScript Without Type Escapes
```typescript
// ✅ APPROVED: Exhaustive discriminated union handling
type ActionState = 
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'success'; data: UserProfile }
  | { status: 'error'; error: string };

function renderState(state: ActionState) {
  switch (state.status) {
    case 'idle': return null;
    case 'loading': return <Spinner />;
    case 'success': return <ProfileCard user={state.data} />;
    case 'error': return <ErrorMessage text={state.error} />;
  }
}

// ❌ PROHIBITED: Bypassing type safety
// const data = (state as any).data;
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| `// @ts-ignore` or `any` | Silences compiler without fixing the runtime bug | Define precise interface or generic |
| "Drive-by" formatting of unrelated lines | Pollutes Git diff and obscures review | Restrict edits strictly to modified logic |
| Guessing a library fix after failure | Generates hallucinated APIs and compound bugs | Query Context7 / docs before editing |
| Conversational tool ping-pong (5+ calls) | Saturates context with intermediate noisy output | Batch via local script/pipeline (Code Mode) |
| Deleting existing comments/docstrings | Destroys institutional knowledge and context | Preserve existing unrelated comments |

---

## 4. Verification & Lint Checklist

- [ ] Does `pnpm run build` or `pnpm run lint` pass with zero compiler warnings?
- [ ] Were all downstream consumers checked before modifying shared exports?
- [ ] Are all dependencies explicitly declared in local `package.json`?
- [ ] Can every modified line be traced directly to the user's explicit request?
- [ ] Were multi-step commands batched programmatically with noise filters to protect context window tokens?
