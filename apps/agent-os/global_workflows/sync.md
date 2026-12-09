---
title: "Review tool synchronization"
description: "Prepare a tool-specific synchronization plan for Agent OS rules, prompts, or MCP definitions."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Review tool synchronization

Identify the target AI tool and the subset of Agent OS files the user wants it to use. Check that tool's documented configuration paths and supported formats. Prepare the intended changes as a reviewable plan with independent sections for rules, skill discovery, workflow prompts, and MCP definitions.

The public CLI creates the shared workspace. Apply a synchronization plan through the chosen tool's documented configuration with the user's authorization. Preserve existing configuration and handle credentials through environment variables or the tool's secret store.
