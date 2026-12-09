# Data Fetching, Realtime & State Ownership Rules

> **Scope**: Governs client-side data fetching via TanStack Query, query key discipline, mutations, Supabase Realtime event handling, and the strict separation between Server State and Client State.

---

## 1. Domain Invariants (Hard Constraints)

1. **No `useEffect + useState` for Data Fetching**: Never fetch server data using raw `useEffect` and `useState` loops. All client-side asynchronous data must be managed through TanStack Query (`useQuery`, `useInfiniteQuery`).
2. **Explicit Cache Configuration**: Every query MUST explicitly declare both `staleTime` and `gcTime` (formerly `cacheTime`). Leaving default zero staleTime causes unnecessary duplicate network requests.
3. **Structured Query Keys**:
   - Always include dynamic scoping parameters (e.g. `['users', userId]`, `['transactions', { status, cursor }]`).
   - Use a centralized query key factory file.
   - Never use generic string keys like `['data']` or `['fetch']`.
4. **Mutations with Automatic Invalidation**: All mutating operations must use `useMutation` and invoke `queryClient.invalidateQueries({ queryKey: [...] })` upon success. Never manually splice or mutate cached data unless executing an optimistic update with a documented rollback.
5. **Realtime Invalidation Pattern**: When a Supabase Realtime broadcast or postgres changes event fires, do NOT manually push the payload into local component state. Trigger `queryClient.invalidateQueries` to let TanStack Query reconcile fresh authoritative data.
6. **Mandatory Subscription Cleanup**: Every Realtime channel subscription must be unsubscribed inside the `useEffect` cleanup return function.
7. **The "No Dual Ownership" Mandate**:
   - **Server State (TanStack Query)**: Owns ALL database, API, and network data.
   - **Client State (Zustand)**: Owns UI-only ephemeral flags (sidebar open, active modal, theme toggle).
   - *Strict Rule*: NEVER copy or synchronize TanStack Query data into a Zustand store or local state. Dual ownership causes stale UI, race conditions, and broken cache invalidation.

---

## 2. Approved Implementation Patterns

### Standard Query with Explicit Cache Parameters
```typescript
import { useQuery } from '@tanstack/react-query';
import { createClient } from '@repo/utils/supabase/client';

export const userQueryKeys = {
  all: ['users'] as const,
  detail: (id: string) => [...userQueryKeys.all, 'detail', id] as const,
};

export function useUserProfile(userId: string) {
  const supabase = createClient();

  return useQuery({
    queryKey: userQueryKeys.detail(userId),
    queryFn: async () => {
      const { data, error } = await supabase
        .from('profiles')
        .select('id, full_name, email, role')
        .eq('id', userId)
        .single();
      if (error) throw error;
      return data;
    },
    staleTime: 1000 * 60 * 5, // 5 minutes fresh
    gcTime: 1000 * 60 * 30,    // 30 minutes garbage collection
    enabled: Boolean(userId),
  });
}
```

### Realtime Subscription with Cache Invalidation
```typescript
'use client';

import { useEffect } from 'react';
import { useQueryClient } from '@tanstack/react-query';
import { createClient } from '@repo/utils/supabase/client';
import { userQueryKeys } from './queries';

export function useRealtimeNotifications(userId: string) {
  const queryClient = useQueryClient();
  const supabase = createClient();

  useEffect(() => {
    const channel = supabase
      .channel(`notifications:${userId}`)
      .on(
        'postgres_changes',
        { event: 'INSERT', schema: 'public', table: 'notifications', filter: `user_id=eq.${userId}` },
        () => {
          // Revalidate cache instead of mutating useState
          queryClient.invalidateQueries({ queryKey: userQueryKeys.detail(userId) });
        }
      )
      .subscribe();

    return () => {
      supabase.removeChannel(channel);
    };
  }, [userId, queryClient, supabase]);
}
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| `useEffect(() => { fetch().then(setData) }, [])` | Causes race conditions, unhandled aborts, no caching | `useQuery` |
| Copying `data` from `useQuery` into Zustand | Creates dual state ownership and stale data drift | Read directly from `useQuery` |
| Generic query key `['items']` | Accidental cross-page cache collisions | `['items', { category, page }]` |
| Omitting channel removal in cleanup | Memory leak and multiple duplicate event triggers | Return `() => { supabase.removeChannel(ch) }` |
| Omitting `staleTime` | Triggers immediate background refetch on every window focus | Set explicit `staleTime` (e.g. 1–5 min) |

---

## 4. Verification & Lint Checklist

- [ ] Does every `useQuery` call define explicit `staleTime` and `gcTime`?
- [ ] Are query keys derived from a centralized query key object?
- [ ] Do all mutations trigger `invalidateQueries` upon success?
- [ ] Are all Supabase Realtime subscriptions cleaned up in return functions?
- [ ] Is Zustand strictly reserved for UI flags, with zero database models stored in it?
