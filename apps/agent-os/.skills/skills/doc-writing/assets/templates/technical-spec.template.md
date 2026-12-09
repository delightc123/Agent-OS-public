---
title: "RFC: [Feature / Architecture Name]"
description: "Technical specification for [Feature/System], detailing data models, sequence interactions, security controls, and rollout phases."
date: "YYYY-MM-DD"
last_updated: "YYYY-MM-DD"
author: "[Author / Agent Name]"
category: "spec"
status: "draft" # draft | in-review | approved | deprecated
tags:
  - "spec"
  - "[domain]"
  - "[feature]"
target_audience: "backend-engineers"
related_documents:
  - "path/to/research-or-adr.md"
---

# 🚀 RFC: [Feature / Architecture Name]

`Engineering` / `RFC` / **`[Feature Name]`**

---

## ⚡ Executive Summary

> [!NOTE]
> [1-2 sentences summarizing the business need and technical solution proposed in this RFC].

---

## 🗄️ Data Model & ERD

```mermaid
erDiagram
    ENTITY_A ||--o{ ENTITY_B : contains
    ENTITY_A {
        uuid id PK
        string name
        timestamptz created_at
    }
    ENTITY_B {
        uuid id PK
        uuid entity_a_id FK
        bigint amount_cents
    }
```

---

## 🔄 Interaction Sequence Flow

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Client as Frontend Client
    participant API as API Handler
    participant DB as Postgres (Supabase)

    User->>Client: Triggers Action
    Client->>API: POST /api/v1/resource
    API->>API: Zod Validation
    API->>DB: Execute Transaction
    DB-->>API: Row Created
    API-->>Client: 201 Created { id }
    Client-->>User: Optimistic Update Confirmed
```

---

## 🛡️ Security Boundaries & RLS Policies

> [!IMPORTANT]
> [State all access controls, tenant isolation guarantees, and encryption standards].

```sql
-- Example RLS Policy
CREATE POLICY "Users can only read own tenant rows"
ON public.resources
FOR SELECT
USING (tenant_id = (auth.jwt() ->> 'tenant_id')::uuid);
```

---

## 🚀 Rollout & Migration Plan

```mermaid
timeline
    title Feature Rollout Timeline
    Phase 1 : Schema Migration : Seed Baseline Data
    Phase 2 : Backend API Deployment : Dark Launch / Feature Flag
    Phase 3 : 10% User Canary Rollout : Monitor Error Rates
    Phase 4 : 100% General Availability : Deprecate Legacy Endpoints
```

---

## 🏁 Verification Checklist

- [ ] Automated Vitest suite passing (`pnpm test`)
- [ ] RLS policies verified with non-privileged user JWT
- [ ] Load test verifies p99 latency < 100ms
- [ ] OpenAPI / TypeScript contracts updated
