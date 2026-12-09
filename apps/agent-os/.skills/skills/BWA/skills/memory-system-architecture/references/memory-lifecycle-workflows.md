# Memory Lifecycle Workflows & Atomic Write Discipline

> **Core Axiom**: An agent must treat memory with the same rigor as production code. Updates must be atomic, precise, and scoped to the correct domain file. Never overwrite or re-summarize entire memory files blindly.

---

## 1. Workflow: Splitting a Monolithic `memory.md` (> 1,000 Lines)

When a project has accumulated a massive monolithic memory file:

### Step 1: Read and Categorize Existing Entries
Read the monolithic file in chunks. Extract entries by architectural domain:
- Database, migrations, RLS, SQL -> `database.memory.md`
- Money, ledgers, payouts, financial math -> `financial.memory.md`
- Frontend framework, UI components, layouts -> `frontend.memory.md`
- Workspace packages, build pipelines, dependencies -> `monorepo.memory.md`
- Sprint updates, deployment notes, bug fixes -> `sessions.memory.md`

### Step 2: Ensure Flat Directory Structure
Create the flat `/.memory/` directory at the project root. (Never create subfolders like `archive/`).

### Step 3: Populate Domain Files
Write categorized entries into their respective `.memory/<domain>.memory.md` files:
- Ensure each entry preserves the full: Date, Decision, Why chosen, Alternatives rejected, and System Impact.
- Preserve all domain nuances—do NOT discard technical rationale.

### Step 4: Write the Root `memory.md` Index
Replace the bloated monolithic root file with the lean `memory.md` (< 150 lines):
1. Write the **Active System Architecture** snapshot.
2. Build the **Memory Reference Map** pointing to all `.memory/*.memory.md` files with trigger scenarios.
3. List the 3–5 most recent milestones under **Active Sprint & Recent Milestones**.

---

## 2. Workflow: Logging an Architectural Decision During Development

When an engineer or agent makes a significant architectural choice:

```
Significant Decision Made (e.g., choice of library, schema change, state machine)
                               │
                               ▼
Identify target domain:
Does a corresponding `.memory/<domain>.memory.md` exist?
 ├── YES ──► 1. Open `.memory/<domain>.memory.md`.
 │           2. Append the new entry using the standard decision format
 │              (Date, Title, Decision, Why chosen, Alternatives rejected).
 │           3. If the decision alters the current active system reality,
 │              update the Active System Architecture snapshot in root `memory.md`.
 │
 └── NO  ──► 1. Does this represent a major system domain?
              ├── YES ──► Create `.memory/<new-domain>.memory.md`.
              │           Add entry to Memory Reference Map in root `memory.md`.
              └── NO  ──► Append to the closest parent domain memory file.
```

---

## 3. Workflow: Concluding a Session or Task

When a feature, refactor, or bug fix is finished:

1. Open `.memory/sessions.memory.md`.
2. Append the session log (Scope, Summary, Key Changes, Verification).
3. Open root `memory.md` and update the top item under **Active Sprint & Recent Milestones**.
4. Confirm that root `memory.md` remains strictly under 200 lines.

---

## 4. Atomic Write Discipline (Preventing Truncation & Hallucinations)

- **Surgical Edits Only**: When adding an entry, append to the target `.memory/<domain>.memory.md` file. Never re-write the entire file from scratch unless creating it for the first time.
- **Line Count Guards**:
  - Root `memory.md`: Target 100–180 lines. Maximum 200 lines.
  - Domain memory files: Target 100–400 lines. If a single domain file exceeds 600 lines, evaluate if it contains historical session notes that belong in `sessions.memory.md`.
- **Search Before Query**: When asked to recall past architectural reasoning, first check the Reference Map in `memory.md`, then read the specific domain file via `view_file` or search via `grep_search`.
