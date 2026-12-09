---
title: "Implementation planning"
description: "Build a scoped implementation plan from project evidence and the requested outcome."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Implementation planning

Read the request and the project rules. Use [initialize rules and skills](init-rule.md) when working in Agent OS. Inspect the normal entry points, dependencies, and existing implementations. Verify uncertain APIs against current primary documentation and consult the project's design system for UI work.

1. Define the desired outcome and acceptance checks.
2. Locate affected files, state transitions, and dependent callers. Reuse existing patterns where they fit.
3. Choose the smallest design that meets the requirements. Explain meaningful options when they change scope or behavior.
4. Sequence the work and name the checks, migration, and recovery steps where applicable.
5. Return the [planning output](planning-output.md) with open decisions and relevant constraints.
