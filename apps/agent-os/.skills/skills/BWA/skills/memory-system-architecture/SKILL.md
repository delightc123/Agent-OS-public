---
name: memory-system-architecture
description: "Architect, scaffold, audit, and maintain progressive-disclosure memory systems (root memory.md and flat .memory directory). Use when: user asks to organize, structure, or compact memory.md; modularizing massive monolithic memory files exceeding 1000 lines; setting up unified architecture decision logs for monorepos or single repos; logging new architectural decisions with What/Why/Alternatives format; updating chronological session logs; or finding past design choices without bloating context."
---

# Memory System Architecture

Architects, scaffolds, and maintains high-precision, progressive-disclosure memory systems using a lean root `memory.md` index and a flat `/.memory/` directory.

## Overview

This skill prevents the breakdown of project memory. As codebases grow, chronological memory files swell beyond 2,000+ lines, causing tool edit timeouts, line-replacement errors, and context saturation. 

This skill establishes a **Unified Flat Progressive-Disclosure Architecture**:
1. **Root `memory.md` (< 150–200 lines)**: Serves as the master index, active stack snapshot, and Memory Reference Map.
2. **Flat `/.memory/` Directory (Root Level)**: Holds cohesive domain memory files (e.g., `database.memory.md`, `financial.memory.md`, `frontend.memory.md`) and a chronological milestone log (`sessions.memory.md`).
3. **No Nested Archive Subfolders**: All memory remains directly discoverable and searchable in a flat directory.

---

## When to Use This Skill

- **Refactoring Monoliths**: When `memory.md` exceeds 1,000 lines and needs to be partitioned into domain decision logs.
- **Logging Architectural Decisions**: When an architectural choice is made (What was decided, Why chosen, Alternatives rejected).
- **Updating Session History**: When recording completed sprint tasks, milestones, or bug fixes into `sessions.memory.md`.
- **Scaffolding New Projects**: When setting up the memory architecture for a new repository or monorepo.
- **Auditing Memory State**: When reviewing whether past architectural decisions match the current codebase state.

---

## Core Architecture Principles

1. **Unified Memory at Root (Monorepo Standard)**: In a monorepo with multiple apps (`apps/user`, `apps/admin`, etc.), there is strictly **one unified memory system** at the repository root. All apps share database schemas, business invariants, and infrastructure.
2. **Flat Directory, Zero Archive Subfolders**: Never create `.memory/archive/`. Older decisions remain organized in their domain files; chronological task history lives in `.memory/sessions.memory.md`.
3. **Anti-Micro-File Standard**: Prohibit creating 10-line files for individual decisions. Group decisions into cohesive domain files of 100–500 lines.
4. **Structured Decision Anatomy**: Every architectural record must explicitly state:
   - What was decided?
   - Why was it chosen?
   - What alternatives were rejected and why?
   - System impact.

---

## Step-by-Step Workflow

### Step 1: Assess Repository Memory State
- Check if `memory.md` exists and inspect its line count.
- If it exceeds 1,000 lines, prepare to dismantle it using the 4-step workflow in `references/memory-lifecycle-workflows.md`.

### Step 2: Establish the Flat `/.memory/` Structure
Ensure `/.memory/` exists at the workspace root with standard domain files:
- `.memory/database.memory.md` — Schema choices, RLS policies, migrations, DB constraints.
- `.memory/financial.memory.md` / `business.memory.md` — State machines, ledgers, precision math.
- `.memory/frontend.memory.md` — Framework patterns, shared component contracts, styling.
- `.memory/monorepo.memory.md` — Toolchain, package management, build pipeline.
- `.memory/sessions.memory.md` — Chronological sprint and session history.

### Step 3: Scaffold or Refactor Root `memory.md`
Construct the lean root `memory.md` (< 150 lines):
1. **Active System Architecture**: 15–20 line snapshot of the live tech stack and hard invariants.
2. **Memory Reference Map**: Table linking domains to `.memory/*.memory.md` with trigger conditions.
3. **Active Sprint & Recent Milestones**: Top 3–5 recent milestones.
4. **Maintenance Protocol**: Clear guidelines on atomic updates.

### Step 4: Atomic Decision & Session Logging
- **For Architectural Changes**: Append to `.memory/<domain>.memory.md` using the Date/Decision/Why/Alternatives format.
- **For Completed Work**: Append to `.memory/sessions.memory.md` and bump the top milestone in `memory.md`.

---

## Reference Map

| File | When to Read |
| :--- | :--- |
| `references/flat-memory-architecture.md` | Designing the root `memory.md`, understanding why monorepos use one root memory, and why nested archive folders are eliminated. |
| `references/domain-decision-logging.md` | Grouping decisions into domain files, enforcing the anti-micro-file standard, and applying the Date/Decision/Why/Alternatives format. |
| `references/chronological-sessions.md` | Recording sprint tasks, bug fixes, and milestones in `sessions.memory.md` without cluttering architectural decisions. |
| `references/memory-lifecycle-workflows.md` | Step-by-step procedures for splitting legacy 2,000+ line memory files, executing atomic writes, and preventing tool edit failures. |
| `references/memory-index-template.md` | Production-ready drop-in templates for root `memory.md`, domain files, and session logs. |

---

## Examples

| Scenario | Recommended Action |
| :--- | :--- |
| `memory.md` is 2,300 lines long | Follow `references/memory-lifecycle-workflows.md` to split into `.memory/*.memory.md` domain files, leaving root `memory.md` at ~150 lines. |
| Engineer decides to switch from Convex to Supabase | Log full decision with rejected alternatives in `.memory/database.memory.md`; update active stack snapshot in root `memory.md`. |
| Completed session fixing payment webhook timeouts | Append session log to `.memory/sessions.memory.md`; update latest milestone in root `memory.md`. |
| Developer wants a new file for every single table created | Prohibit micro-files; keep all database decisions consolidated inside `.memory/database.memory.md`. |

---

## Best Practices & Common Pitfalls

- ✅ **DO keep root `memory.md` under 150–200 lines**: It is an index and snapshot, not a historical dump.
- ✅ **DO maintain one unified memory at root for monorepos**: Shared infrastructure requires shared memory.
- ✅ **DO document rejected alternatives**: The value of memory is understanding *why* other options failed.
- ❌ **DON'T create an archive subfolder**: Keep `.memory/` flat for clean agent navigation and search.
- ❌ **DON'T overwrite entire memory files**: Perform surgical appends or targeted replacements to small domain files.
