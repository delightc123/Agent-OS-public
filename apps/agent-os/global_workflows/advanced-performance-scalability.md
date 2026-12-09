---
title: "Performance and scalability audit"
description: "Identify measured data access, infrastructure, and response-size bottlenecks."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Performance and scalability audit

Inspect workloads, observed latencies, data volume, traffic patterns, and deployment limits before recommending changes.

| Concern | Evidence and options |
| --- | --- |
| Deep pagination | Inspect query plans and stable sorting. Consider cursor pagination if it improves measured cost and preserves navigation. |
| N+1 requests | Trace per-item queries. Reuse existing joins, batched reads, or request-scoped deduplication where suitable. |
| Indexes | Use query plans and representative data to justify indexes. Assess write overhead and migration impact. |
| Payload size | Measure selected fields, asset sizes, and optional requests. Use projections and responsive media where they improve the critical path. |
| Connections and cache | Review pooling, request lifecycle, eviction, and authorization boundaries. |

Return a prioritized plan with supporting measurements, affected files, test criteria, and any migration or rollback requirements. Keep production changes tied to the scope the user approved.
