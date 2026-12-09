---
name: agent-system-architecture
description: "Architect, scaffold, audit, and maintain progressive-disclosure AGENTS.md rule systems and .rules directories. Use when: user asks to organize, compact, or structure AGENTS.md or project rules; modularizing monolithic rule files exceeding 300 lines; setting up monorepo or single-repo agent router systems; adding new rules or updating existing domain rules without bloating context; creating a rules reference map with trigger conditions; or ensuring agents load domain rules on-demand without losing critical constraints."
---

# Agent System Architecture

Architects, scaffolds, and maintains high-precision, progressive-disclosure `AGENTS.md` and `.rules/` systems for single repositories and monorepos.

## Overview

This skill eliminates the "monolithic rule file" dilemma. Instead of bloating `AGENTS.md` into an unmaintainable 800+ line monster (which causes LLM attention drift) or naively stripping rules down to vague summaries (which causes hallucinations and broken code), it establishes a **Progressive Disclosure Architecture**:
1. A lean **Root `AGENTS.md` (< 150 lines)** acting as a system router and invariant declaration.
2. A structured **Rules Reference Map** pairing domain triggers with dedicated rule files.
3. A single, flat **`/.rules/` directory** containing comprehensive domain clusters (e.g., `database.rules.md`, `frontend.rules.md`, `monorepo.rules.md`).

---

## When to Use This Skill

- **Refactoring Monoliths**: When an existing `AGENTS.md` is bloated (> 300 lines) and needs modularization.
- **Scaffolding New Repositories**: When setting up the agent governance architecture for a new project or monorepo.
- **Adding Rules**: When a new architectural rule, invariant, or coding convention must be added without bloating the root file.
- **Updating Rules**: When modifying an existing rule file or updating triggers in the Reference Map.
- **Auditing Agent Systems**: When evaluating whether an agent setup satisfies progressive disclosure and zero-loss rules.

---

## Core Architecture Principles

1. **Root `AGENTS.md` is a Router, Not a Manual**: The root file strictly declares agent identity, non-negotiable universal invariants, and the Rules Reference Map. It delegates deep code examples and domain rules to `.rules/`.
2. **Cohesive Domain Clusters, Zero Micro-Files**: Prohibit 5-line rule files. Group related concerns into substantive domain clusters (50–300 lines).
3. **Single Flat `/.rules/` Folder in Monorepos**: Never create nested `.rules/apps/...` directories. All rules live in a single root `.rules/` folder. App-specific rules use the `app-<name>.rules.md` naming convention.
4. **Mandatory Trigger Contract**: The Reference Map explicitly instructs the agent: *"You MUST inspect the corresponding rule file via `view_file` before generating code in that domain."*

---

## Step-by-Step Workflow

### Step 1: Analyze Repository Architecture
- Detect whether the workspace is a **Monorepo** (Turborepo, Nx, pnpm workspaces) or a **Single App**.
- Inspect existing rule files or `AGENTS.md` to identify existing domain constraints.

### Step 2: Establish the Domain Clusters
Identify the 4–8 cohesive domain clusters required:
- `monorepo.rules.md` — Workspace commands, package management (e.g., pnpm strictness), Turbo pipeline.
- `database.rules.md` — Postgres schemas, Supabase migrations, RLS policies, functions, foreign keys.
- `frontend.rules.md` — Atomic design hierarchy, component contracts, Tailwind tokens, client state.
- `financial.rules.md` / `business.rules.md` — State machines, ledger immutability, calculations.
- `security.rules.md` — Input sanitization, auth guards, Zod schemas, secret management.
- `app-<name>.rules.md` — Scoped rules unique to a single subproject in a monorepo.

### Step 3: Populate `.rules/<domain>.rules.md`
Write each domain rule file following the standard four-part anatomy:
1. **Domain Invariants**: Non-negotiable hard rules.
2. **Approved Implementation Patterns**: Concrete, working code snippets.
3. **Prohibited Anti-Patterns**: What NOT to do, with explanations.
4. **Verification & Lint Checklist**: Concrete commands and audit steps.

### Step 4: Construct the Master `AGENTS.md`
Draft or refactor the root `AGENTS.md` (keep strictly ≤ 150 lines):
1. State Agent Identity, role, and package manager.
2. Declare 5–8 Universal Non-Negotiables.
3. Build the **Rules Reference Map** table with Domain, Rule File path, and actionable triggers.
4. If a monorepo, include the routing table to `apps/<app>/AGENTS.md`.

### Step 5: Configure Subproject `AGENTS.md` (Monorepos Only)
For each app in `apps/<app>/`:
1. Create or refactor `apps/<app>/AGENTS.md` (< 100 lines).
2. Set strict scope boundaries (forbid touching other apps).
3. Map rules back to the root using relative paths (`../../.rules/<file>.rules.md`).

### Step 6: Validate & Verify
Run the audit checklist in `references/workflows-and-audits.md` to guarantee:
- Zero loss of existing domain rules during refactoring.
- Root files are lean (< 150 lines).
- Reference Map paths and triggers are accurate and tested.

---

## Reference Map

| File | When to Read |
| :--- | :--- |
| `references/progressive-disclosure-index.md` | Designing the root `AGENTS.md`, constructing the Rules Reference Map, and understanding the progressive disclosure theory. |
| `references/monorepo-agents-pattern.md` | Setting up multi-app monorepos, dual-tier indexing (root orchestrator vs scoped subproject agents), and relative path linking. |
| `references/domain-rule-clusters.md` | Grouping rules into cohesive clusters, standard domain taxonomy, and enforcing the anti-micro-file standard. |
| `references/workflows-and-audits.md` | Detailed step-by-step procedures for refactoring legacy monoliths, adding new rules, updating existing rules, and audit checklists. |

---

## Examples

| Scenario | Recommended Action |
| :--- | :--- |
| Existing `AGENTS.md` is 1,200 lines long | Follow Workflow in `references/workflows-and-audits.md` to split into `.rules/` domain files and leave a <150-line index. |
| Adding a new rule for Supabase RLS policies | Check if `database.rules.md` exists; append the rule under Invariants and Approved Patterns. Verify `AGENTS.md` Reference Map has RLS triggers. |
| Adding rules for a new Trader dashboard | Create `.rules/app-trader.rules.md` in root `.rules/`, configure `apps/trader/AGENTS.md` to point to it via `../../.rules/app-trader.rules.md`. |
| Developer wants a 5-line rule file for buttons | Prohibit micro-file; merge button guidelines into `.rules/frontend.rules.md` under Atomic Design Atoms. |

---

## Best Practices & Common Pitfalls

- ✅ **DO keep root `AGENTS.md` under 150 lines**: Prioritize routing clarity over rule density.
- ✅ **DO write behavior-based triggers**: Use specific terms (`"migrations, RLS, SQL functions"`, not `"database stuff"`).
- ✅ **DO keep a single flat `.rules/` folder in monorepos**: Avoid nested `.rules/apps/...` directories.
- ❌ **DON'T delete nuance when compacting**: Move deep code examples and edge cases into `.rules/`, never delete them.
- ❌ **DON'T create 5-line micro-files**: Always cluster rules into meaningful domains of 50–300 lines.
