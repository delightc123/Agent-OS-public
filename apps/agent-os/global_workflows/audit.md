---
title: "Implementation audit"
description: "Review a completed implementation against its request, plan, and project rules."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Implementation audit

Use [initialization](init.md) to load relevant rules, skills, and profiles. Read the original request, implementation plan, current diff, and primary callers. Inspect applicable design recipes when the implementation touches a UI.

1. Check the implementation against the requested outcome and verified interfaces. Trace regressions, reused logic, error and retry behavior, access controls, data boundaries, redundant work, and UI or accessibility impact.
2. Check current primary documentation where a finding depends on a library's behavior. Run relevant validation and record what each check proves.
3. Rank findings by impact and cite evidence. Use the [audit report format](audit-output.md) for the result. Propose focused fixes and follow-up checks when needed.

This workflow produces a read-only assessment. Use [post-audit](post-audit.md) to turn confirmed findings into work.
