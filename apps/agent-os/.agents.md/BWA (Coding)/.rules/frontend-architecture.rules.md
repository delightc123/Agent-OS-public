---
title: "Frontend Architecture & UI Component Rules"
description: "Governs component hierarchy (Atomic Design), Next.js App Router boundaries, layout routing, image optimization, and data-type bridging between database layers and React components."
date: "2026-12-08"
category: "guide"
status: "draft"
tags: ["agents", "workspace", "governance"]
author: "Agent OS maintainers"
---

# Frontend Architecture & UI Component Rules

> **Scope**: Governs component hierarchy (Atomic Design), Next.js App Router boundaries, layout routing, image optimization, and data-type bridging between database layers and React components.

---

## 1. Domain Invariants (Hard Constraints)

1. **Brad Frost Atomic Design**: All UI components must adhere strictly to the atomic hierarchy (Atoms → Molecules → Organisms → Templates → Pages). Never skip layers or invent ad-hoc unclassified primitives.
2. **Server Components by Default**: Every component is a Server Component unless interactive browser APIs or state hooks (`useState`, `useQuery`) are explicitly required.
3. **Deep Client Boundaries**: Push the `'use client'` boundary as deep as possible into the component tree. Keep parent layouts and page skeletons as Server Components, isolating interactivity into targeted client leaves.
4. **Route Groups for Application Layouts**: In dedicated applications (admin, dashboard), NEVER redirect the root `/` to a nested URL like `/dashboard`. Always use Next.js Route Groups (e.g. `src/app/(dashboard)/`) to segregate authenticated layouts so `/` natively serves the primary view with clean URLs.
5. **Image Optimization**: Never use raw HTML `<img>` tags. Always use Next.js `<Image>` from `next/image`. Always declare the `priority` prop on above-the-fold hero images.
6. **Data Types & UI Bridging Pattern (`null` vs. `undefined`)**:
   - **Database Layer**: Always use `null` (never `undefined`) for missing values in SQL schemas, Supabase queries, and data models.
   - **React / UI Layer**: Always use `undefined` (never `null`) for missing values in component props and HTML attributes.
   - **The Bridging Pattern**: Translate database `null` to UI `undefined` at the exact render boundary using the nullish coalescing operator (`?? undefined`).
   - **Serialization Guard**: Never allow `undefined` to cross the Server-to-Client component boundary, as JSON serialization strips it and causes hydration mismatches. Always serialize missing values as `null`.
7. **Mandatory Design System Alignment**: Every project maintains a root `design.md` and flat `/.design/` directory. Before generating or editing UI, styling, or animations, inspect `design.md` and the relevant `.design/*.design.md` files. Never introduce ad-hoc CSS colors, unapproved fonts, or arbitrary layout margins.
8. **Living Design System Revamp Protocol**: When a UI component is modified, revamped, or newly approved by the user, the agent MUST immediately update the corresponding recipe in `/.design/components.design.md` (or tokens in `tokens.design.md`) and log the architectural rationale in `.memory/frontend.memory.md`.
9. **Responsive Overlay Paradigm**: Dialogs on viewports < 1024px must automatically convert to Vaul bottom drawers (`vaul`) with auto-height and top drag handles. Centered desktop dialogs on mobile screens are strictly prohibited.
10. **Form Neutral Consistency & Empty States**: Form inputs must match typed text color to placeholder color and strictly override WebKit autofill yellow/blue backgrounds in `globals.css`. Empty state UIs must be lightweight and transparent, never wrapped in heavy cards.
11. **Mandatory Visual Verification via `browser-use`**: When implementing or updating UI/UX interfaces (especially landing pages, responsive sections, and navigation flows), always use the [`browser-use`](../../../.skills/plugins/browser-use/SKILL.md) skill to inspect the live DOM, capture layout state, and verify visual correctness before marking the task complete.

---

## 2. Approved Implementation Patterns

### The Bridging Pattern (`null` to `undefined`)
```tsx
// ✅ APPROVED: Safely bridging database null to React undefined
interface UserAvatarProps {
  user: {
    name: string;
    avatar_url: string | null; // Database shape
  };
}

export function UserAvatar({ user }: UserAvatarProps) {
  return (
    <Avatar>
      {/* Component expects src?: string | undefined */}
      <AvatarImage src={user.avatar_url ?? undefined} alt={user.name} />
      <AvatarFallback>{user.name.charAt(0)}</AvatarFallback>
    </Avatar>
  );
}

// ❌ PROHIBITED: Passing null directly breaks component fallbacks
// <AvatarImage src={user.avatar_url} />
```

### Deep Client Boundary Pattern
```tsx
// src/app/(dashboard)/portfolio/page.tsx (Server Component)
import { Suspense } from 'react';
import { PortfolioSummaryCard } from './_components/portfolio-summary-card'; // Client Island
import { PortfolioSkeleton } from './_components/portfolio-skeleton';

export default async function PortfolioPage() {
  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold tracking-tight">Portfolio</h1>
      <Suspense fallback={<PortfolioSkeleton />}>
        <PortfolioSummaryCard />
      </Suspense>
    </div>
  );
}
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| Marking top-level `page.tsx` as `'use client'` | Kills server-side rendering benefits and increases bundle | Push `'use client'` down to child widgets |
| Redirecting `/` to `/dashboard` | Introduces unnecessary HTTP redirect and ugly URL | Use Route Groups: `app/(dashboard)/page.tsx` |
| Using raw `<img>` tags | No automatic responsive sizes, WebP/AVIF, or lazy load | Use `next/image` |
| Passing `null` to `src` or optional props | Causes React warning or breaks component fallback logic | Use `prop={value ?? undefined}` |
| Sending `undefined` in Server Action payloads | Stripped during JSON serialization causing hydration mismatch | Normalize to `null` before sending |
| Vibe-coding ad-hoc CSS colors or component styles | Causes visual and interaction drift across sessions | Inspect and reuse `design.md` and `.design/` recipes |
| Centered modal dialogs on mobile viewports (< 1024px) | Poor touch ergonomics and virtual keyboard clipping | Automatically convert to Vaul bottom drawers |
| Wrapping zero-data empty states in heavy glass cards | Visually heavy and feels like a broken container | Minimal, transparent `py-16 text-center` |
| Leaving `/.design/` un-updated after an approved revamp | Creates drift where future agents revert to old designs | Update `/.design/components.design.md` immediately |

---

## 4. Verification & Lint Checklist

- [ ] Are all UI components organized under atomic design folders?
- [ ] Is `'use client'` restricted to only components that manage state or browser events?
- [ ] Are all image tags using `next/image` with `priority` set on hero visuals?
- [ ] Are all database `null` values safely bridged with `?? undefined` when passed to React props?
- [ ] Did you inspect `design.md` and relevant `.design/*.design.md` before generating UI code?
- [ ] Do mobile viewports utilize Vaul drawers instead of centered dialogs?
- [ ] If a component was revamped and approved by the user, was `/.design/components.design.md` updated?
