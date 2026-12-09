---
title: "Agent OS workspace rules"
description: "Route agents to shared rules, profiles, subagents, and skills."
date: "2026-12-07"
category: "guide"
status: "draft"
tags: ["agents", "governance", "workspace"]
author: "Agent OS"
---

# Agent OS workspace rules

Read [CONTEXT.md](CONTEXT.md) for the workspace purpose and [memory.md](memory.md) for current decisions before editing.

- Read applicable shared rules from `.rules/` and open the profile under `.agents.md/` that matches the task.
- Discover specialist subagents in `.agents/agents/`, skills in `.skills/skills/`, and plugin bundles in `.skills/plugins/`.
- Keep credentials in the local environment or tool secret store. Confirm which assets are approved for public distribution before adding them to the release.
