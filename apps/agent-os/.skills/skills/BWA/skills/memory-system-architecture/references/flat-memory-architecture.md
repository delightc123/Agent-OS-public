# Flat Memory Architecture & Root Index Standard

> **Core Axiom**: A repository has **one unified memory system** located at the root. It consists of a lean **`memory.md` root index (< 150–200 lines)** and a **flat `/.memory/` directory** containing cohesive domain memory files and a session log. There are **no nested archive subfolders**.

---

## 1. Why Unified Memory at the Root (Even for Monorepos)

While a monorepo may have multiple apps (`apps/user`, `apps/admin`, `apps/trader`, `apps/landing`) with scoped `AGENTS.md` files, the **architectural memory MUST remain unified at the root**:
- **Shared Infrastructure**: All apps share the same database schema, foreign keys, RLS security policies, and financial transactions. Splitting memory per app creates conflicting architectural decisions.
- **Single Source of Truth**: When an architectural choice is made (e.g., migrating from Convex to Supabase, or using UUIDs over serial IDs), that decision applies system-wide.
- **Zero Drift**: Developers and agents working on the User dashboard can immediately see decisions made on the Admin or Database layer.

---

## 2. The Problem with Monolithic Memory Files (> 2,000 Lines)

When a project logs every decision and session chronologically into a single `memory.md`:
1. **Tool Breakage & Failed Edits**: Tool calls (`replace_file_content`) frequently fail or truncate when manipulating 2,000+ line documents.
2. **Context Window Saturation**: Reading memory burns tens of thousands of tokens per session.
3. **Temporal Confusion**: Decisions from months ago (e.g., initial migration steps) are mixed with current active constraints, confusing the agent about what is true *right now*.

---

## 3. The Flat `/.memory/` Standard (No Archive Subfolders)

All deep memory logs live directly inside a single flat directory:

```
/ (Workspace Root)
├── memory.md                         <-- Master Index, Active Snapshot & Reference Map
└── .memory/                          <-- Flat directory (NO nested subfolders)
    ├── database.memory.md            <-- All DB architectural decisions
    ├── financial.memory.md           <-- All financial/business ledger decisions
    ├── frontend.memory.md            <-- All design system & UI decisions
    ├── monorepo.memory.md            <-- All workspace tooling & package decisions
    └── sessions.memory.md            <-- Chronological sprint & session logs
```

### Why NO Nested Archive Folders?
1. **Flat Searchability**: Agents use `view_file` or `grep_search` across `.memory/*.memory.md` without traversing subfolder trees.
2. **Cohesive Lifecycles**: Instead of dumping old logs into `.memory/archive/` (which becomes an unmaintained digital landfill), older decisions remain organized in their respective domain files or in `sessions.memory.md`.
3. **Zero Directory Confusion**: The mental model is binary: check `memory.md` for routing, open `.memory/<file>.memory.md` for details.

---

## 4. Anatomy of the Root `memory.md`

The root `memory.md` must strictly contain four sections:

```markdown
# [Project Name] — Architecture Memory & System Index

## 1. Active System Architecture (Snapshot)
A 10–20 line summary of the current live technology stack, core constraints, and architectural reality (what is true RIGHT NOW).

## 2. Memory Reference Map
A structured Markdown table mapping architectural domains to their `.memory/*.memory.md` files with clear "Read when..." trigger conditions.

## 3. Active Sprint & Recent Milestones
A concise list of the last 3–5 completed milestones or active initiatives, linking to `.memory/sessions.memory.md` for historical detail.

## 4. How to Update Memory Protocol
Mandatory 3-step instructions for agents on how to append or update domain logs without inflating the root index.
```
