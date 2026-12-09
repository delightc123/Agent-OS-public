# Monorepo Agent System Architecture

> **Core Axiom**: In a monorepo, governance is unified while execution is scoped. The monorepo has **one shared `.rules/` folder at the root**, one **Root Orchestrator `AGENTS.md`**, and lightweight **Scoped Subproject `AGENTS.md`** files that index back to the root rules.

---

## 1. The Monorepo Dilemma: Unified vs. Fragmented Rules

### Why Subfolders Inside `.rules/` Fail
Creating nested subdirectories (e.g. `.rules/apps/user/`, `.rules/apps/admin/`) causes:
1. **Rule Drift**: Database rules, UI styling patterns, and TypeScript standards are copied or restated with slight differences across folders.
2. **Path Confusion**: Tools and subagents spend tool calls navigating relative directory depths.
3. **Loss of Shared Foundation**: In modern monorepos (Turborepo, Nx, pnpm workspaces), packages like `@repo/ui` and `@repo/db` are shared across apps. Fragmented rule folders obscure shared architecture.

### The Single Root `.rules/` Standard
All rule files live in a single, flat directory at the workspace root:
```
/ (Monorepo Root)
├── AGENTS.md                         <-- Master Monorepo Orchestrator
├── .rules/                           <-- Single flat rule directory
│   ├── monorepo.rules.md             <-- Shared workspace & pnpm rules
│   ├── database.rules.md             <-- Shared database & RLS rules
│   ├── frontend.rules.md             <-- Shared design system & atomic design
│   ├── app-user.rules.md             <-- User dashboard specific rules
│   ├── app-admin.rules.md            <-- Admin dashboard specific rules
│   └── app-trader.rules.md           <-- Trader dashboard specific rules
└── apps/
    ├── user/
    │   └── AGENTS.md                 <-- Scoped Subproject Agent
    ├── admin/
    │   └── AGENTS.md                 <-- Scoped Subproject Agent
    └── trader/
        └── AGENTS.md                 <-- Scoped Subproject Agent
```

---

## 2. Dual-Tier Indexing Architecture

A monorepo uses two distinct tiers of `AGENTS.md`:

```
┌──────────────────────────────────────────────────────────────┐
│ TIER 1: Master Orchestrator (Root AGENTS.md)                 │
│ • Cross-app coordination                                     │
│ • Monorepo health (pnpm, turbo pipelines, shared packages)   │
│ • Indexes all subproject AGENTS.md files                     │
│ • Indexes shared root .rules/*.rules.md                      │
└──────────────────────────────┬───────────────────────────────┘
                               │ Delegates & Scopes
                               ▼
┌──────────────────────────────────────────────────────────────┐
│ TIER 2: Scoped Subproject Agents (apps/<app>/AGENTS.md)      │
│ • Strictly scoped to apps/<app>/                             │
│ • Forbids cross-app edits without delegation                 │
│ • Indexes back to root rules: ../../.rules/*.rules.md        │
│ • Indexes app-specific rules: ../../.rules/app-<app>.rules.md│
└──────────────────────────────────────────────────────────────┘
```

---

## 3. Subproject `AGENTS.md` Specification

Subproject agent files must be concise (< 100 lines) and strictly enforce scope isolation.

### Scope Isolation Rules
1. **Scope Boundary**: The agent working in `apps/user` must NEVER modify `apps/admin` or `apps/trader`.
2. **Shared Package Protocol**: If a feature requires changes in `packages/ui` or `packages/database`, the agent must ensure backward compatibility with all apps consuming that shared package.
3. **Relative Rule Mapping**: The reference map must use relative paths to the root `.rules/` folder (`../../.rules/<file>.rules.md`).

---

## 4. Production Subproject `AGENTS.md` Template

Use this template for `apps/<app_name>/AGENTS.md`:

```markdown
# [App Name] — Scoped Agent System

## 1. Agent Scope & Role
- **Scope**: `apps/<app_name>/` ONLY.
- **Role**: Specialist Engineer for [App Name].
- **Boundary Restriction**: You are forbidden from modifying files outside `apps/<app_name>/` except shared packages in `packages/*` when explicitly required. When editing shared packages, do not break sibling apps.

## 2. Scoped Rules Reference Map
Before implementing features in this application, inspect the required rule files in the root `/.rules/` folder:

| Domain | Rule File | Triggers (Read when...) |
| :--- | :--- | :--- |
| **Shared UI & Primitives** | `../../.rules/frontend.rules.md` | Building views, consuming components from `@repo/ui`, styling |
| **Database & Models** | `../../.rules/database.rules.md` | Data fetching, Supabase client queries, RLS assumptions |
| **[App Name] Specifics** | `../../.rules/app-<app_name>.rules.md` | App routing, specific workflows, domain business logic |
| **Monorepo Workflow** | `../../.rules/monorepo.rules.md` | Adding pnpm dependencies (`workspace:*`), building |

## 3. Local Invariants
1. All client inputs must be validated at the component/action boundary.
2. Comply strictly with the shared design system; do not invent ad-hoc colors or unstyled primitives.
3. Every async operation must render proper loading, empty, and error states.
```
