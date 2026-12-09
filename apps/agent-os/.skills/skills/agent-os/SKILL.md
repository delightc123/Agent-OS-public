---
name: agent-os
description: >
  Master orchestration skill for Agent OS. Routes and manages the complete lifecycle of skills, plugins, and subagents across the workspace. Use when organizing, scaffolding, discovering, installing, or auditing capabilities in Agent OS. Triggers include "agent os", "manage agent os", "agent os skill", "agent management suite", "skill management suite", "manage agents and skills".
---

# Agent OS Master Orchestrator

The central orchestration skill for **Agent OS**. Provides unified routing, discovery, creation, and lifecycle management for all subagents, skills, and plugins across the workspace.

## System Architecture

Agent OS partitions capabilities into three clear operational layers:
1. **Subagents (`.agents/agents/`)**: Specialized autonomous personas partitioned across 8 domain categories.
2. **Skills (`.skills/skills/`)**: Pure markdown workflows, prompt rules, backend API specs, and reasoning standards.
3. **Plugins (`.skills/plugins/`)**: Frontend/UI bundles, full suites with manifests (`plugin.json`), standalone tools, and SDKs.

## Management Suites

### 1. Skills & Plugins Management Suite

| Skill | Role | Triggers |
| :--- | :--- | :--- |
| [`skill-and-plugin-creator`](skills/skill-and-plugin-creator/SKILL.md) | Scaffolds new skills in `skills/` or plugins in `plugins/` | "create skill", "build plugin" |
| [`skill-and-plugin-finder`](skills/skill-and-plugin-finder/SKILL.md) | Queries `skills_and_plugins_index.json` | "find skill", "search plugin" |
| [`skill-and-plugin-installer`](skills/skill-and-plugin-installer/SKILL.md) | Installs packages from GitHub or URLs | "install skill", "install plugin" |
| [`skill-and-plugin-updater`](skills/skill-and-plugin-updater/SKILL.md) | Updates and reindexes existing packages | "update skill", "sync plugin" |

### 2. Subagent Management Suite

| Skill | Role | Triggers |
| :--- | :--- | :--- |
| [`subagent-creator`](skills/subagent-creator/SKILL.md) | Scaffolds 15-section personas in `.agents/agents/` | "create agent", "build subagent" |
| [`subagent-finder`](skills/subagent-finder/SKILL.md) | Matches queries to specialist agents | "who is the frontend agent", "find agent" |
| [`subagent-installer`](skills/subagent-installer/SKILL.md) | Imports agent definitions from external sources | "install agent", "import agent" |
| [`subagent-updater`](skills/subagent-updater/SKILL.md) | Audits agent schemas & syncs tools | "audit agent", "update agent" |

## Unified Routing Guide

When receiving a user request to manage Agent OS capabilities:
1. **Identify Target Category**: Is it a subagent, a skill (logic/workflow), or a plugin (frontend/tool)?
2. **Execute via Corresponding Skill**:
   - For searching $\rightarrow$ query `.skills/skills_and_plugins_index.json` via `search_index.py`
   - For creating $\rightarrow$ invoke `init_skill.py` or `init_agent.py`
   - For updating $\rightarrow$ invoke `update_skill.py` or `update_agent.py`
3. **Verify Registry Integrity**: Ensure `skills_and_plugins_index.json` is updated after any filesystem mutation.

See `references/orchestration-map.md` for full command and path mapping.
