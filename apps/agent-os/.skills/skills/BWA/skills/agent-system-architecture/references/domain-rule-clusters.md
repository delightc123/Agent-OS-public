# Domain Rule Clustering & The Anti-Micro-File Standard

> **Core Axiom**: Rules must be grouped into **cohesive domain clusters**. Creating dozens of fragmented 5-line rule files creates directory chaos and tool call exhaustion. A healthy rule file is comprehensive, actionable, and between **50 to 300 lines**.

---

## 1. The Anti-Micro-File Standard

### The Fragmentation Anti-Pattern
```
❌ BAD: Over-fragmented Micro-Files
.rules/
├── button-rules.md          (6 lines)
├── input-rules.md           (8 lines)
├── select-rules.md          (5 lines)
├── postgres-pk.md           (7 lines)
├── postgres-fk.md           (9 lines)
└── pnpm-install.md          (4 lines)
```
**Why this fails**:
- The agent must execute 10 separate `view_file` calls just to build one form connected to a database.
- It exhausts agent tool limits and creates search confusion.
- Related context is severed across multiple files.

### The Cohesive Domain Cluster Standard
```
✅ GOOD: Domain-Clustered Architecture
.rules/
├── monorepo.rules.md        (Shared workspace, pnpm, turbo pipelines, build hygiene)
├── database.rules.md        (Postgres schemas, Supabase RLS, foreign keys, migrations)
├── frontend.rules.md        (Atomic design, component contracts, Tailwind, client state)
├── financial.rules.md       (Ledger state machines, currency precision, payout math)
└── security.rules.md        (Auth guards, input validation schemas, token handling)
```

---

## 2. Standard Domain Taxonomy

When organizing `.rules/`, evaluate the system against these standard domain clusters:

| Cluster Name | Typical Size | Covers |
| :--- | :--- | :--- |
| **`monorepo.rules.md`** | 60–150 lines | pnpm workspace rules, `workspace:*` dependencies, Turbo cache rules, shared package governance (`packages/*`). |
| **`database.rules.md`** | 100–300 lines | Primary keys (`uuid DEFAULT gen_random_uuid()`), foreign key constraints (`ON DELETE RESTRICT`), RLS helper functions, schema migration naming. |
| **`frontend.rules.md`** | 100–300 lines | Brad Frost Atomic Design (atoms, molecules, organisms), Server vs Client component boundaries, Tailwind color tokens, Framer Motion guidelines. |
| **`financial.rules.md`** | 80–250 lines | Ledger immutability, currency arithmetic (integer cents or Decimal, no floats), state machines (`pending → active → completed`). |
| **`security.rules.md`** | 60–200 lines | Role checks, Zod schema validation on all inputs, sanitization, secret management, CORS and edge handlers. |
| **`app-<name>.rules.md`** | 50–200 lines | Specialized rules unique to a single subproject (e.g. `app-trader.rules.md` for TradingView charting and WebSocket connections). |

---

## 3. Anatomy of a Compliant `.rules/<domain>.rules.md` File

Every domain rule file must follow this exact four-part anatomy:

```markdown
# [Domain Name] — Engineering Rules & Constraints

> **Scope**: Clearly define what this file governs and what it delegates to sibling files.

## 1. Domain Invariants (Hard Constraints)
Non-negotiable rules that must never be broken under any circumstances.
- Rule 1 with explicit justification.
- Rule 2 with explicit justification.

## 2. Approved Implementation Patterns
Concrete, production-ready code examples illustrating the correct way to implement logic in this domain.
- TypeScript interfaces, SQL migration templates, or React patterns.

## 3. Prohibited Anti-Patterns
Explicit "What NOT to do" examples showing common failure modes and their approved alternatives.
| Anti-Pattern | Why Rejected | Approved Alternative |
| :--- | :--- | :--- |
| Using `any` type | Defeats type safety | Use strict union or generic |
| `ON DELETE CASCADE` on financial FKs | Destroys financial audit trail | `ON DELETE RESTRICT` |

## 4. Verification & Lint Checklist
Specific commands, queries, or manual steps the agent must take to verify that the implementation adheres to this rule file.
```

---

## 4. Size & Splitting Thresholds

- **Minimum Size**: ~40 lines. If a proposed rule file is smaller, merge it into its parent domain (e.g., merge "button rules" into `frontend.rules.md`).
- **Target Size**: 100 to 250 lines.
- **Splitting Threshold**: > 350 lines. If a domain rule file grows beyond 350 lines, split it by logical sub-domain (e.g., split `database.rules.md` into `database-schema.rules.md` and `database-rls.rules.md`).
