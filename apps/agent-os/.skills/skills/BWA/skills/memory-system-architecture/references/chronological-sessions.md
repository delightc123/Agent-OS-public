# Chronological Session Logging & Milestone Tracking

> **Core Axiom**: Not every task is an architectural decision. Tasks that fix bugs, implement established features, or complete sprint milestones belong in the **Chronological Session Log (`.memory/sessions.memory.md`)**, keeping domain memory files strictly focused on permanent architectural rationale.

---

## 1. Architectural Decisions vs. Session Logs

To maintain high precision, agents must classify information into the correct memory tier:

| Attribute | Domain Decision Log (`<domain>.memory.md`) | Session Log (`sessions.memory.md`) |
| :--- | :--- | :--- |
| **Purpose** | Records the "Why": Invariants, trade-offs, rejected alternatives. | Records the "What" & "When": Tasks executed, milestones completed, bugs resolved. |
| **Lifecycle** | Permanent. Remains active for the lifetime of the architecture. | Chronological audit trail. Appended as sessions conclude. |
| **Trigger** | Adding or changing infrastructure, libraries, data schemas, or fundamental patterns. | Concluding a coding session, sprint goal, refactoring pass, or major bug fix. |
| **Example** | *"Why we chose `ON DELETE RESTRICT` over `CASCADE`."* | *"Refactored payment reconciliation endpoint to fix timeout bug."* |

---

## 2. Structure of `.memory/sessions.memory.md`

`sessions.memory.md` lives directly inside the flat `.memory/` directory. It is ordered chronologically (newest entries appended or prepended according to project convention, with standard chronological dates).

### Session Entry Schema
```markdown
### [YYYY-MM-DD] — [Milestone / Session Title]

- **Scope / Apps**: [e.g., `apps/user`, `packages/ui`]
- **Summary**: [2–3 sentences describing the primary accomplishment of the session]
- **Key Changes**:
  - [File / Module]: [What was modified or created]
  - [Bug Fix]: [Root cause and resolution]
  - [Command run]: [Migrations applied, packages added via pnpm]
- **Architectural Link**: [Reference to `<domain>.memory.md` if an architectural choice was made]
- **Verification**: [Test command, build status, or verification steps executed]
```

---

## 3. The Sync Protocol with Root `memory.md`

When a session concludes and `sessions.memory.md` is updated:

1. **Update `sessions.memory.md`**: Append the detailed session entry.
2. **Update Root `memory.md` (Recent Milestones)**:
   - Check the **Active Sprint & Recent Milestones** section in `memory.md`.
   - Update the top 3–5 bullet points so anyone glancing at `memory.md` immediately understands the current progress state without reading the full session log.
   - Example:
     ```markdown
     ## 3. Active Sprint & Recent Milestones
     - **[2026-09-23]**: Modularized AGENTS.md and memory.md systems to progressive disclosure architecture.
     - **[2026-09-20]**: Integrated Supabase RLS policies for financial ledger.
     - **[2026-09-15]**: Completed User Dashboard portfolio analytics view.
     *(Full chronological history in `.memory/sessions.memory.md`)*
     ```
