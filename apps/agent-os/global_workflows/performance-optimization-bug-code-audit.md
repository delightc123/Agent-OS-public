---
title: "Performance optimization and bug audit"
description: "Trace a scoped performance or correctness problem and plan the smallest verified change."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Performance optimization and bug audit

Reproduce the reported problem in the named feature and its affected subviews. Trace the request, data access, mutations, caches, and render path. Measure the issue where practical and verify whether the major cost is backend, network, or UI work.

Use [advanced data fetching](advanced-data-fetching.md), [advanced data loading](advanced-data-loading.md), or the [scalability audit](advanced-performance-scalability.md) when relevant. Preserve the feature's contracts and authorization. Report the root cause, change boundaries, verification steps, and comparable before and after measurements when available.
