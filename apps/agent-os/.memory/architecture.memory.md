---
title: "Architecture decisions"
description: "Track technical decisions for the public Agent OS workspace."
date: "2026-12-07"
category: "adr"
status: "draft"
tags: ["architecture", "release", "workspace"]
author: "Agent OS"
---

# Architecture decisions

## 2026-12-08 — Separate public repository and CLI installer

**Decision** — Use a fresh Git repository with a pnpm workspace. Keep the workspace in `apps/agent-os/`, the CLI in `packages/cli/`, and the landing scaffold in `apps/landing/`.

**Why** — Fresh Git history keeps release content independent of private development history. An explicit package file list lets the clone and installer use the same reviewed workspace files.

**Alternatives** — A public subtree inside the private checkout would require an extra export and separate history management on each release.

**Impact** — Git distributes the source repository and framework docs. The package registry distributes the CLI and approved workspace files.
