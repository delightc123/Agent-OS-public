---
title: "Audit report format"
description: "Report an audit with evidence, priorities, remediation, and verification coverage."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Audit report format

Begin with the audited goal, exact scope, diff or files reviewed, and status. Use the project's report conventions when available.

| Field | What to record |
| --- | --- |
| Finding | Summarize the issue and cite the relevant file, line, and normal execution path. |
| Impact | Explain who is affected, the conditions that trigger it, severity, and confidence. |
| Remediation | Propose the smallest reliable fix and name affected callers. |
| Verification | List completed checks and a test that would demonstrate the fix. |

Review reuse, regressions, side effects, failure handling, permissions, data boundaries, UI behavior, performance, and maintainability where applicable. Separate confirmed findings from open questions and record tests that could not run. Close with unresolved items and whether the implementation meets the stated goal.
