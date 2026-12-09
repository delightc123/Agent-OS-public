# Memory System Production Templates

> **Core Axiom**: Consistency creates discoverability. Use these standardized templates when scaffolding or refactoring root `memory.md`, domain files, or session logs.

---

## 1. Root `memory.md` Production Template

```markdown
# [Project Name] — Architecture Memory & System Index

> **Purpose**: This repository uses a unified Progressive Disclosure memory system. The root file provides the active system snapshot and routes to domain decision logs in `/.memory/`.

---

## 1. Active System Architecture (Current State)
- **Monorepo / App Layout**: [e.g. Turborepo with apps/user, apps/admin, apps/trader, packages/ui]
- **Core Technology Stack**: [e.g. Next.js 15 (App Router), TypeScript, TailwindCSS, Supabase Postgres]
- **Package Manager**: [e.g. pnpm (Strict workspace:* protocol)]
- **Primary Data Layer**: [e.g. Supabase Postgres with RLS, Edge Functions, no client-side direct writes]
- **Critical System Invariants**:
  1. Financial ledger records use `ON DELETE RESTRICT` and are immutable.
  2. All primary keys use `uuid DEFAULT gen_random_uuid()`.
  3. All monetary values stored in integer cents (no floating points).

---

## 2. Memory Reference Map
Before modifying core architecture or querying past decisions, inspect the corresponding domain memory log:

| Domain | Memory File | Triggers (Read when...) |
| :--- | :--- | :--- |
| **Database & Auth** | `.memory/database.memory.md` | Schema changes, RLS policy changes, migration history, DB constraints |
| **Financial Ledger** | `.memory/financial.memory.md` | Ledger math, payout flows, balance state machines, transaction integrity |
| **Frontend & UI** | `.memory/frontend.memory.md` | Shared UI package changes, Next.js architecture, state management |
| **Monorepo & Ops** | `.memory/monorepo.memory.md` | Turborepo pipeline, pnpm workspace dependencies, build/deploy setup |
| **Session History** | `.memory/sessions.memory.md` | Chronological session logs, sprint milestones, historical bug fixes |

---

## 3. Active Sprint & Recent Milestones
- **[YYYY-MM-DD]**: [Most recent major milestone completed]
- **[YYYY-MM-DD]**: [Previous major milestone completed]
- **[YYYY-MM-DD]**: [Initial baseline or migration milestone]
*(Full chronological sprint and task history logged in `.memory/sessions.memory.md`)*

---

## 4. Memory Maintenance Protocol
1. **Architectural Decisions**: Add new decisions to `.memory/<domain>.memory.md` using the Date/Decision/Why/Alternatives format.
2. **Session Logs**: Conclude tasks by appending to `.memory/sessions.memory.md` and bumping the top milestone above.
3. **Keep Lean**: Never let this root file exceed 200 lines.
```

---

## 2. Domain Memory File Template (`.memory/<domain>.memory.md`)

```markdown
# [Domain Name] — Architecture Decision Log

> **Domain Scope**: Covers all permanent architectural decisions, data constraints, trade-offs, and rejected alternatives for [Domain Name].

---

### [YYYY-MM-DD] — [Decision Title]

**Decision**:
[Clear statement of what was adopted or changed.]

**Why chosen**:
- [Primary reason]
- [Secondary reason / trade-off justification]

**Alternatives rejected**:
- *[Alternative 1]*: Rejected because [reason].
- *[Alternative 2]*: Rejected because [reason].

**System Impact**:
- [Affected tables, packages, or services]
```

---

## 3. Session Log Template (`.memory/sessions.memory.md`)

```markdown
# Chronological Sprint & Session History

> **Purpose**: Complete chronological audit trail of completed tasks, sprints, bug fixes, and development sessions.

---

### [YYYY-MM-DD] — [Milestone or Session Title]
- **Scope**: [e.g. apps/user, packages/ui]
- **Summary**: [Brief description of what was completed]
- **Key Changes**:
  - [Module/Component]: [Details]
  - [Commands run]: [e.g. pnpm run db:push]
- **Verification**: [Verification steps / tests run]
```
