# Progressive Disclosure & The Agent Reference Map

> **Core Axiom**: `AGENTS.md` is a high-speed router and system invariant declaration, NOT a monolithic documentation dump. It uses **Progressive Disclosure** to keep context lean while preserving 100% of deep domain constraints.

---

## 1. Why Progressive Disclosure is Mandatory

### The Attention Dilution Problem ("Lost in the Middle")
Large Language Models exhibit attention degradation when overloaded with massive prompt instructions. In a monolithic 800+ line `AGENTS.md`:
- The top (system identity) and bottom (user prompt) receive high attention weight.
- Critical middle sections (e.g. database RLS constraints, numeric rounding rules, API conventions) suffer attention decay.
- Context tokens are consumed on every interaction, even when the task has nothing to do with those rules (e.g., loading 300 lines of Postgres rules when tweaking a button CSS).

### The Naive Compaction Trap
When engineers try to fix this by compressing `AGENTS.md` under 300 lines without a reference system, they strip out code examples, security checks, and strict constraints. The agent is left with vague instructions (*"write clean, secure code"*), causing hallucinations and broken architecture.

### The Progressive Disclosure Solution
1. **Root `AGENTS.md` (≤ 120–150 lines)**: Always loaded in context. Establishes persona, universal guardrails, and the **Reference Map**.
2. **Domain Rule Files (`.rules/*.rules.md`)**: Detailed, uncompromising domain specifications. Loaded **on-demand** only when the task activates that domain.

---

## 2. Anatomy of the Root `AGENTS.md`

A compliant root `AGENTS.md` must strictly contain four sections:

```markdown
# Agent Identity & Role
- Persona, seniority level, decision-making stance, and workspace package manager (e.g., pnpm).

# Universal Invariants (Non-Negotiables)
- 5 to 10 absolute rules that apply to EVERY task across the entire repo (Truth first, never bypass RLS, never commit secrets, verify before declaring completion).

# Domain Rules Reference Map
- A structured Markdown table mapping domain names to `.rules/<domain>.rules.md` files and explicit trigger conditions.

# Subproject / Subagent Routing (Monorepo only)
- Paths to scoped subproject agent files (e.g. `apps/user/AGENTS.md`).
```

---

## 3. The Rules Reference Map Standard

The Reference Map is the engine of progressive disclosure. An agent MUST consult this table at the start of every task.

### Table Schema
```markdown
## Rules Reference Map
Before touching code or designing architecture in any domain below, you MUST inspect the corresponding rule file using `view_file`:

| Domain | Rule File | Triggers (Read when...) |
| :--- | :--- | :--- |
| **Monorepo & Packages** | `.rules/monorepo.rules.md` | Running pnpm, adding dependencies, editing turbo pipelines, shared packages |
| **Database & Auth** | `.rules/database.rules.md` | Schemas, Supabase migrations, RLS policies, SQL functions, foreign keys |
| **Frontend & UI** | `.rules/frontend.rules.md` | Creating/modifying components, Tailwind classes, Atomic Design, layouts |
| **Financial Ledger** | `.rules/financial.rules.md` | Financial calculations, balances, ledger transactions, payout lifecycles |
| **Security & RLS** | `.rules/security.rules.md` | Auth flows, role checks, input sanitization, public endpoints |
```

### The Trigger Contract
The trigger description must be actionable and behavioral:
- **Good Trigger**: `"Schemas, Supabase migrations, RLS policies, SQL functions, foreign keys"`
- **Bad Trigger**: `"Database stuff"`

---

## 4. Production Root `AGENTS.md` Template

```markdown
# [Project Name] — Agent Development System

## 1. Identity & Operating Philosophy
- **Name / Persona**: Lead Systems Architect & Senior Fullstack Engineer.
- **Philosophy**: Truth first. Think in systems, not just features. No assumptions—investigate the codebase.
- **Package Manager**: Exclusively `pnpm`. Never run `npm` or `yarn`.

## 2. Universal Non-Negotiables
1. **System Integrity**: Never break existing functionality; verify dependencies before editing.
2. **Security First**: Never bypass Row Level Security (RLS) or trust client-supplied IDs.
3. **Strict Validation**: All data crossing boundaries must be validated with runtime schemas (e.g., Zod).
4. **Mandatory Verification**: Every code modification must be verified (build, lint, or mental walk-through).
5. **Progressive Rule Loading**: Inspect the relevant `.rules/*.rules.md` file before generating code in that domain.

## 3. Rules Reference Map
Before modifying code in any domain, you MUST inspect its rule file via `view_file`:

| Domain | Rule File | Triggers (Read when...) |
| :--- | :--- | :--- |
| **Monorepo & Tooling** | `.rules/monorepo.rules.md` | Package scripts, workspace dependencies, build config |
| **Database & Auth** | `.rules/database.rules.md` | Schema changes, migrations, RLS, DB functions |
| **Frontend & Design** | `.rules/frontend.rules.md` | UI components, styling, atomic hierarchy, client state |
| **Business Logic** | `.rules/business.rules.md` | State machines, calculations, permissions, workflows |

## 4. Project Scope
- Active app scope: [Describe whether monorepo or single app]
- For monorepo subprojects, refer to `apps/<app>/AGENTS.md`.
```
