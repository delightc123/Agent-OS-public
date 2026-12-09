---
title: "Code audit"
description: "Check a recent change for correctness and regressions against its original goal."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Code audit

Review the relevant Git diff, implementation plan when available, and current production paths. Look for behavior changes outside the requested scope, incomplete error handling, TODOs in active paths, and project-rule violations.

Check affected callers and test coverage, then run relevant checks. Return a pass or fail against the requested outcome with concrete findings and evidence. Use [audit](audit.md) for a broader review or [post-audit](post-audit.md) when the user requests a remediation plan.
