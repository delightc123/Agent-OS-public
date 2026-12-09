---
name: skill-and-plugin-creator
description: >
  Create a new skill or plugin bundle from scratch. Use when building a skill to extend an agent's capabilities with specialized knowledge, workflows, or tool integrations, or building a plugin bundle (Pattern 4) with standalone scripts, frontend/UI components, or manifests. Triggers include "create a skill", "build a skill", "make a new skill", "add a skill", "create a plugin", "build a plugin", "new plugin", "scaffold a plugin", "skill for [use-case]", "plugin for [use-case]". Covers the full creation workflow from understanding the use-case to validated, packaged skill or plugin.
---

# Skill & Plugin Creator

Creates skills and plugin bundles — self-contained packages that give an agent specialized knowledge, workflows, tool integrations, or standalone UI/frontend modules.

## Core Principles

**Concise is key.** The context window is shared. Challenge every piece of information: does the agent already know this? Does this paragraph justify its token cost?

**Match freedom to fragility.** Use text instructions when multiple approaches are valid. Use scripts when operations are fragile and must be deterministic. Use reference files when the SKILL.md would exceed 500 lines.

**Progressive disclosure.** Skills and plugins use a three-level loading system:
1. Metadata (name + description in `skills_and_plugins_index.json`) — always in context
2. SKILL.md body — loaded on trigger
3. Reference files / Scripts — loaded on demand

## Skill vs. Plugin Partitioning

| Type | Destination | Structural Pattern | Content & Scope |
| :--- | :--- | :--- | :--- |
| **Skill** | `.skills/skills/<name>/` | Pattern 1–3 | Pure markdown workflows, prompt rules, architectural guidelines, backend API specs, reasoning procedures. |
| **Plugin** | `.skills/plugins/<name>/` | Pattern 4 | Full suites, executable tools, Python SDKs (`core.py`, `cli.py`), frontend/UI modules, client tool configs (`.mcp.json`), and standalone dependencies (`requirements.txt`, `plugin.json`). |

## Creation Workflow

### Step 1 — Understand the Use-Case

Confirm what the capability must do and whether it is a pure skill or a full plugin:
- What user phrases should trigger this?
- Does it require executable code, UI assets, or a standalone manifest?
  - If **NO**: scaffold as a **Skill** (`.skills/skills/<name>/`)
  - If **YES**: scaffold as a **Plugin** (`.skills/plugins/<name>/`)

### Step 2 — Initialize the Skill or Plugin

Run the initialization script:

```bash
# To create a standard Skill in .skills/skills/
python scripts/init_skill.py <skill-name> [--display-name "Name"] [--resources references,assets]

# To create a Plugin Bundle in .skills/plugins/
python scripts/init_skill.py <plugin-name> --plugin [--display-name "Name"] [--short-description "Blurb"]
```

### Step 3 — Implement Resources & Code

- For Skills: Add reference documents to `references/` and examples to `examples/`.
- For Plugins: Implement pure business logic in `core.py` (or `scripts/main.py`), CLI wrapper in `cli.py`, and dependencies in `requirements.txt`.

### Step 4 — Write SKILL.md

Ensure valid YAML frontmatter with `name` matching folder name, concise description with exhaustive triggers, and step-by-step workflow.

### Step 5 — Validate and Forward-Test

```bash
python scripts/quick_validate.py <path/to/skill-or-plugin>
```

### Step 6 — Indexing & Registry Log

The script automatically registers the newly created skill or plugin into `.skills/skills_and_plugins_index.json` and updates `.readme/changelog.readme.md`.

---

## Reference Map

| File | When to read |
| :--- | :--- |
| `references/structural-patterns.md` | Choosing between Minimal, References, Examples, and Pattern 4 Plugin Suites |
| `references/naming-conventions.md` | Skill & plugin naming edge cases and examples |
| `references/creation-workflow.md` | Deep-dive on creation and forward-testing |