# Architectural Memory Governance Rules

> **Scope**: Governs the progressive-disclosure memory system (`memory.md` and `.memory/`) in `Agents-OS` and child projects.

---

## 1. Domain Invariants (Hard Constraints)

1. **Unified Flat Progressive Disclosure**: Memory lives in a lean root `memory.md` (< 150 lines) and a flat `/.memory/` directory at the repository root.
2. **Zero Nested Archive Folders**: Never create `.memory/archive/` or nested folders. All memory files remain directly discoverable at the top level of `/.memory/`.
3. **Anti-Micro-File Standard**: Prohibit 10-line micro-files for individual decisions. Group decisions into cohesive domain files of 100–500 lines (`architecture.memory.md`, `sessions.memory.md`, etc.).
4. **Structured Decision Anatomy**: Every architectural record must explicitly follow:
   - **Date & Title**: `### [YYYY-MM-DD] — Title`
   - **Decision**: What was decided.
   - **Why chosen**: Concrete technical rationale.
   - **Alternatives rejected**: Why other options were rejected.
   - **System Impact**: Downstream changes and ripple effects.
5. **Session History Isolation**: Chronological sprint logs, bug fixes, and maintenance actions belong exclusively in `.memory/sessions.memory.md`. Never pollute architectural decision files with raw task logs.

---

## 2. Approved Implementation Patterns

### Standard Decision Anatomy
```markdown
### [YYYY-MM-DD] — Title of Architectural Decision

**Decision**: Explicit statement of what was decided and implemented.

**Why chosen**:
- Primary technical reason 1
- Primary technical reason 2

**Alternatives rejected**:
- *Alternative A*: Rejected due to [specific reason].
- *Alternative B*: Rejected due to [specific reason].

**System Impact**:
- Description of downstream components, configs, or files affected.
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| Bloating root `memory.md` (> 200 lines) | Causes tool edit timeouts and context saturation | Keep root `memory.md` as an index; put details in `/.memory/` |
| Omitting rejected alternatives | Destroys the institutional context of why decisions were made | Always include "Alternatives rejected" section |
| Creating `.memory/archive/` subfolders | Hides critical decisions from agent search tools | Keep all domain memory files flat in `/.memory/` |

---

## 4. Verification Checklist

- [ ] Is root `memory.md` under 150 lines?
- [ ] Are architectural choices recorded in `.memory/<domain>.memory.md` with Decision/Why/Alternatives?
- [ ] Are completed tasks logged in `.memory/sessions.memory.md`?
- [ ] Is `/.memory/` strictly flat with zero nested subfolders?
