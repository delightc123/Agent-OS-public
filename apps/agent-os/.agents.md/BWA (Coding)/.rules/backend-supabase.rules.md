# Backend & Supabase Engineering Rules

> **Scope**: Governs Supabase client instantiation, query construction, pagination patterns, CLI management, and database-level security policies across the platform.

---

## 1. Domain Invariants (Hard Constraints)

1. **Client Isolation**:
   - Use the **Server Client** (`createClient` from `@repo/utils/supabase/server`) inside Server Components, Route Handlers, and Server Actions.
   - Use the **Browser Client** (`createClient` from `@repo/utils/supabase/client`) inside Client Components (`'use client'`).
2. **Explicit Column Selection (No `select('*')`)**: Never execute `select('*')`. Always declare the precise column names needed by the UI to minimize data over-fetching and network payload.
3. **Cursor-Based Pagination (No Offset)**: Never use SQL `OFFSET` or `.range()` pagination on large datasets. Always implement cursor-based pagination (e.g. `.lt('created_at', cursor).order('created_at', { ascending: false }).limit(20)`).
4. **Mandatory Row Level Security (RLS)**: Every database table MUST have Row Level Security enabled. When querying or creating new tables, RLS policies must be explicitly considered and verified. Blanket `true` policies on mutating operations (`INSERT`, `UPDATE`, `DELETE`) are strictly forbidden.
5. **Supabase CLI Environment Rules**:
   - Supabase CLI is installed natively via Scoop (non-docker local setup).
   - Use native CLI commands (e.g., `supabase db push`, `supabase db pull`, `supabase gen types typescript`).
   - NEVER execute `npx supabase` (prevents downloading conflicting npm versions).
   - NEVER run `supabase status` (docker daemon check will fail in non-docker setups).

---

## 2. Approved Implementation Patterns

### Explicit Column Selection with Cursor Pagination
```typescript
import { createClient } from '@repo/utils/supabase/server';

export async function fetchTransactionsCursor(lastCreatedAt?: string, limit = 20) {
  const supabase = await createClient();

  let query = supabase
    .from('transactions')
    .select('id, amount_cents, status, created_at') // Explicit columns only
    .order('created_at', { ascending: false })
    .limit(limit);

  if (lastCreatedAt) {
    query = query.lt('created_at', lastCreatedAt); // Cursor constraint
  }

  const { data, error } = await query;
  if (error) throw error;
  return data;
}
```

### Server vs. Client Client Usage
```typescript
// In Server Component or Route Handler:
import { createClient } from '@repo/utils/supabase/server';
const supabase = await createClient();

// In Client Component ('use client'):
import { createClient } from '@repo/utils/supabase/client';
const supabase = createClient();
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| `supabase.from('users').select('*')` | Leaks sensitive fields and inflates response payload | Explicit list: `.select('id, name, email')` |
| `.range(100, 120)` on large tables | Postgres scans and discards 100 rows; degrades at scale | Cursor: `.lt('created_at', cursor).limit(20)` |
| Using Browser Client in Server Component | Fails to read HTTP-only authentication cookies | Use Server Client from `supabase/server` |
| Running `npx supabase` or `supabase status` | Corrupts environment; docker check fails | Use native Scoop `supabase <cmd>` |
| Creating tables without `ENABLE ROW LEVEL SECURITY` | Complete data exposure vulnerability | Always enable RLS in migration |

---

## 4. Verification & Lint Checklist

- [ ] Does every `.select()` query specify explicit column names?
- [ ] Are list queries using cursor-based ordering and limit constraints?
- [ ] Is RLS verified on all accessed tables?
- [ ] Are Server and Browser clients correctly matched to their execution environments?
