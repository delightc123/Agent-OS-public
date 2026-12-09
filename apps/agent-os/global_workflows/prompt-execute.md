---
title: "Execute an approved plan"
description: "Implement the approved work in dependency order and verify each outcome."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Execute an approved plan

Read the task, approved plan, applicable project rules, and the latest workspace state. Use [initialize rules and skills](init-rule.md) to choose relevant guidance. For UI work, inspect the applicable design tokens and component recipes.

1. Implement only what the approved scope calls for. Work in dependency order, preserving existing behavior outside the requested changes.
2. Verify each completed part through its normal entry point. Include tests for any regression the existing suite misses.
3. Record deviations, roadblocks, and meaningful decisions so the user can verify the result. Update the project's design system or memory when the task calls for it.
4. Complete the agreed verification and report the delivered changes, results, and remaining work.
