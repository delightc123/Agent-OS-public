# Agent System Workflows & Audits

> **Core Axiom**: Updating rules requires strict discipline. An agent must never dump raw rules directly into `AGENTS.md`. Every rule addition or modification follows an atomic lifecycle that maintains clean routing and zero lost constraints.

---

## 1. Decision Flow: Adding or Modifying a Rule

When a new rule, constraint, or convention must be logged:

```
New Rule / Constraint identified
               │
               ▼
Does an existing domain file in `.rules/*.rules.md` govern this topic?
 ├── YES ──► 1. Open the existing `.rules/<domain>.rules.md`.
 │           2. Add the rule under the appropriate section (Invariants, Patterns, or Anti-Patterns).
 │           3. Check if `.rules/<domain>.rules.md` exceeds 350 lines (split if necessary).
 │           4. Verify that `AGENTS.md` Reference Map has accurate trigger keywords.
 │
 └── NO  ──► 1. Does the rule represent a substantial domain (≥ 40 lines of context/patterns)?
              ├── YES ──► Create `.rules/<new-domain>.rules.md`.
              │           Add entry to `AGENTS.md` Rules Reference Map with clear triggers.
              │
              └── NO  ──► Locate the closest related parent domain file.
                          Add it as a sub-section in that file. DO NOT create a 5-line micro-file.
```

---

## 2. Workflow: Refactoring a Monolithic `AGENTS.md`

Use this 5-step procedure to dismantle a legacy, monolithic `AGENTS.md` (> 300 lines):

### Step 1: Inventory & Domain Extraction
1. Read the monolithic `AGENTS.md` completely.
2. Group the existing lines into domain buckets:
   - Tooling, package management, build scripts -> `monorepo.rules.md`
   - Database schemas, ORMs, RLS, queries -> `database.rules.md`
   - UI components, styling, atomic hierarchy -> `frontend.rules.md`
   - State machines, business calculations -> `business.rules.md` (or domain-specific)
   - Scope boundaries for individual apps -> `apps/<app>/AGENTS.md`

### Step 2: Create the `.rules/` Directory
Ensure the root `/.rules/` directory exists.

### Step 3: Populate Domain Rule Files
Write each domain cluster into `.rules/<domain>.rules.md` following the standard four-part anatomy (Invariants, Approved Patterns, Prohibited Anti-Patterns, Verification Checklist).
> **Critical Audit Rule**: NEVER summarize away concrete code snippets, SQL definitions, or specific type declarations. Move them intact into the domain rule file.

### Step 4: Re-author the Lean Root `AGENTS.md`
Rewrite the root `AGENTS.md` (target < 120 lines):
1. State Agent Identity and high-level operating persona.
2. Declare 5–8 universal non-negotiable invariants.
3. Construct the **Rules Reference Map** linking all created `.rules/*.rules.md` files with explicit trigger scenarios.
4. For monorepos, provide the routing table to `apps/<app>/AGENTS.md`.

### Step 5: Verify Coverage
Cross-check the old monolithic file against the newly created files to guarantee that **zero** business rules, security policies, or coding standards were dropped.

---

## 3. Workflow: Updating Rules in a Monorepo

When an app developer or agent encounters a new pattern in a subproject:

1. **Determine Scope**:
   - Is this rule shared across apps (e.g., a standard way to format dates in React)?
     -> Update root `.rules/frontend.rules.md`.
   - Is this rule unique to one app (e.g., trader chart interaction pattern)?
     -> Update or create `.rules/app-trader.rules.md` at root, and reference it in `apps/trader/AGENTS.md`.
2. **Update the Index**:
   - If a new rule file was created, update the Reference Map in the corresponding `AGENTS.md`.
   - If modifying an existing file, ensure triggers in `AGENTS.md` remain accurate.

---

## 4. Audit Checklist for `AGENTS.md` Systems

Run this checklist when reviewing any agent system:

- [ ] **Root `AGENTS.md` Line Count**: Is it strictly ≤ 150 lines?
- [ ] **No Inline Code Dumps in Root**: Are deep code snippets housed in `.rules/`, not in `AGENTS.md`?
- [ ] **Reference Map Present**: Does `AGENTS.md` contain an explicit table with Domain, Rule File, and Triggers?
- [ ] **No Micro-Files**: Are all files in `.rules/` at least 40 lines and clustered by domain?
- [ ] **Flat `.rules/` Folder**: Are all rule files directly in `.rules/` with NO subdirectories?
- [ ] **Monorepo Relative Paths**: Do subproject `apps/<app>/AGENTS.md` reference `../../.rules/<file>.rules.md`?
- [ ] **Mandatory Trigger Contract**: Does `AGENTS.md` explicitly instruct the agent to view the rule file before generating code?
