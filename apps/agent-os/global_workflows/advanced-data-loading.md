---
title: "Advanced data loading"
description: "Plan and verify server prefetching and client cache hydration for an App Router feature."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Advanced data loading

Trace the first request for the requested Next.js App Router feature, including its authenticated data access and loading states. Measure the initial waterfall and confirm server prefetching is appropriate before proposing changes.

1. Reuse a server-side data path that applies the same authorization, filters, and output shape as the client path. Keep secrets and private records on the server.
2. If the app uses TanStack Query, create the prefetch cache per server request. Match the client query key and infinite query parameters, then hydrate the corresponding client boundary.
3. Preserve existing interaction, pagination, fallback behavior, and styling. Describe the affected files and implementation sequence in the plan.
4. After implementation, run the project's build and test commands. Check authenticated and signed-out first loads, no duplicate fetch when the data is fresh, subsequent pages, and error recovery.
