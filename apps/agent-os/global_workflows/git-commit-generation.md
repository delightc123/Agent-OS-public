---
title: "Git commit generation"
description: "Draft a Conventional Commit from the scoped diff and verify release versioning."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Git commit generation

Inspect Git status, the staged and unstaged diff, and relevant session context. Keep the draft tied to the current work and preserve unrelated user changes.

1. Identify any version declarations used for releases and the existing versioning policy. If a version bump is requested, list the exact proposed change and use the authorized version.
2. Draft a concise Conventional Commit title and a body that explains important changes and verification.
3. If command instructions are requested, stage explicit paths. Use a commit message file with `git commit --file` for multiline text.
4. Prepare or perform a commit, push, tag, or publication only within the user-authorized scope.
