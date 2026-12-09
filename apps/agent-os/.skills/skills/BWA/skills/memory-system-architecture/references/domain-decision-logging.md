# Domain Decision Logging & Structured Records

> **Core Axiom**: Architectural memory records **permanent decisions and trade-offs**, not temporary status updates. Decisions must be clustered into domain-focused files, adhering strictly to the **Anti-Micro-File Rule**.

---

## 1. The Anti-Micro-File Standard for Memory

### The Anti-Pattern: Micro-Decision Files
```
❌ BAD: One file per decision
.memory/
├── 001-why-supabase.md       (15 lines)
├── 002-why-uuid.md           (12 lines)
├── 003-on-delete-restrict.md (14 lines)
└── 004-rls-helper.md         (18 lines)
```
**Why this fails**:
- After 6 months, `.memory/` contains 200+ tiny files.
- The agent cannot build a unified mental model of the database architecture without reading dozens of individual files.
- Indexing 200 files in `memory.md` turns `memory.md` into an unreadable monster.

### The Approved Pattern: Domain-Clustered Decision Logs
```
✅ GOOD: Domain Memory Files (100–500 lines each)
.memory/
├── database.memory.md        <-- Contains all DB decisions in one place
├── financial.memory.md       <-- Contains all financial ledger decisions
├── frontend.memory.md        <-- Contains all UI & frontend decisions
└── monorepo.memory.md        <-- Contains all tooling & package decisions
```

---

## 2. Standard Domain Memory Taxonomy

| Memory File | Scope & Contents |
| :--- | :--- |
| **`database.memory.md`** | Backend engine choices (Supabase over Convex), primary key choices (UUID vs BigInt), referential integrity (`ON DELETE RESTRICT`), RLS helper design, caching layers. |
| **`financial.memory.md`** | Ledger structure, state machine transitions (`pending → active → completed`), precision arithmetic, admin approval gates, payout processing rules. |
| **`frontend.memory.md`** | Next.js App Router conventions, shared UI component contracts (`packages/ui`), state management (Zustand, React Query), styling standards. |
| **`monorepo.memory.md`** | Workspace toolchain (pnpm, Turborepo), package dependency rules (`workspace:*`), CI/CD pipelines, environment variable handling. |
| **`custom-domain.memory.md`**| Project-specific major domains (e.g. `telegram.memory.md` for Telegram WebApp/Bot architectures). |

---

## 3. The Mandatory Decision Record Format

Every architectural decision entered into a `.memory/<domain>.memory.md` file must answer three fundamental questions:
1. **What was decided?**
2. **Why was it chosen?**
3. **What alternatives were rejected and why?**

### Markdown Schema
```markdown
### [YYYY-MM-DD] — [Descriptive Decision Title]

**Decision**: 
[Precise statement of what was adopted or changed across the system.]

**Why chosen**:
- [Primary technical rationale]
- [Secondary operational or performance benefit]
- [Security or data-integrity guarantee]

**Alternatives rejected**:
- *[Alternative 1]*: Rejected because [specific limitation or failure mode].
- *[Alternative 2]*: Rejected because [specific reason].

**System Impact**:
- Affected components/tables/packages: [List affected areas]
```

---

## 4. Example Domain Entry

```markdown
### [2026-05-09] — Why Supabase (Postgres) over Convex backend

**Decision**: We are migrating entirely from Convex to Supabase (Postgres + Auth + Edge Functions + RLS) with Supabase CLI initialized at monorepo root.

**Why chosen**:
- Absolute admin control over financial state transitions via Postgres transactional guarantees and Row Level Security (RLS).
- Native Postgres `CHECK` constraints, foreign keys with `ON DELETE RESTRICT`, and typed enum constraints guarantee ledger integrity.
- Single integrated platform: Auth, DB, and Edge Functions in one unified stack.

**Alternatives rejected**:
- *Convex (legacy)*: Rejected because Convex reactive document model is optimized for real-time collaboration, not financial state machines with strict lifecycle statuses. RLS is impossible in Convex.
- *PlanetScale/MySQL*: Rejected due to lack of RLS and existing team standardization on Supabase Postgres.

**System Impact**:
- Replaced Convex schemas with `/supabase/migrations/`.
- All dashboard apps consume Supabase client from shared environment config.
```
