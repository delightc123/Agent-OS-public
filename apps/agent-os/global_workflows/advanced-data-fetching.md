---
title: "Advanced data fetching"
description: "Optimize query caching and mutations for a scoped feature while preserving its behavior."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Advanced data fetching

Audit the requested route or feature and its related components, dialogs, and subpages. Trace the initial reads, manual state, query keys, cache lifetimes, mutations, and real-time subscriptions.

1. Identify repeated reads, waterfall requests, over-fetching, and N+1 queries. Record the evidence and the files involved.
2. For a project that uses TanStack Query, reuse its query and mutation conventions. Include inputs and user scope in keys, set freshness to reflect how often the data changes, and invalidate the narrowest relevant keys when a mutation or subscription changes data.
3. Preserve existing CRUD payloads, authorization, validation, error handling, and business logic. Use optimistic updates only where a failed mutation can roll back reliably.
4. Present the scoped plan and validation checks before editing. Verify cold and warm navigation, mutations, refreshes, and error states with representative data.
