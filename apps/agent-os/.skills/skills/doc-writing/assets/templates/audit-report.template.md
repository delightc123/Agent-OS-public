---
title: "Audit: [System / Security / Performance Review]"
description: "Comprehensive audit of [Target System/Component], assessing security posture, test coverage, compliance, and architectural gaps."
date: "YYYY-MM-DD"
last_updated: "YYYY-MM-DD"
author: "[Author / Agent Name]"
category: "audit"
status: "approved" # draft | in-review | approved | deprecated
tags:
  - "audit"
  - "[security | performance | quality]"
  - "[domain]"
target_audience: "leadership, engineers"
---

# 🛡️ Audit Report: [Target System Name]

`Engineering` / `Audit` / **`[Audit Title]`**

---

## ⚡ Executive Summary & Health Scorecard

| Overall Health Score | Critical Vulnerabilities | High Issues | Medium / Low | Audit Verdict |
| :---: | :---: | :---: | :---: | :---: |
| **88 / 100** | **0** 🟢 | **1** 🟡 | **4** 🟢 | **PASSED WITH ACTION ITEMS** |

> [!NOTE]
> [2-3 sentences summarizing the audit scope, primary strengths discovered, and the single most urgent remediation priority].

---

## 🎯 Audit Scope & Boundaries

```text
Target Monorepo: <project-root>
Audited Domains:
├── Database Layer (Supabase RLS & Migrations)
├── Financial Ledger (Precision Math & Immutability)
└── Frontend Islands (Atomic Design & Data Fetching)
```

---

## 🔍 Detailed Findings & Risk Matrix

| ID | Domain | Issue Description | Severity | Remediation Priority |
| :---: | :--- | :--- | :---: | :---: |
| **SEC-01** | Database | RLS policy missing on audit_logs table | 🟡 High | P0 |
| **PERF-01**| Frontend | Unmemoized TanStack Query selector in TableRow | 🟢 Medium | P2 |
| **ARCH-01**| Monorepo | Cross-app relative import bypassing package | 🟢 Low | P3 |

---

## 🛠️ Remediation Deep Dive

### SEC-01: RLS Policy Missing on `audit_logs` Table

#### Risk & Impact
Anonymous users could theoretically read internal system event logs if service credentials leaked.

#### Recommended Fix
```sql
ALTER TABLE public.audit_logs ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Admins can view audit logs"
ON public.audit_logs
FOR SELECT
TO authenticated
USING (auth.jwt() ->> 'role' = 'admin');
```

---

## 🏁 Verification & Signoff Checklist

- [ ] SEC-01 remediation merged and deployed to staging
- [ ] Automated regression tests run with zero failures
- [ ] Security officer signoff obtained
