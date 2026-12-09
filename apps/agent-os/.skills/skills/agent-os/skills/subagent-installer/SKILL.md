---
name: subagent-installer
description: >
  Install or import an external subagent persona definition into .agents/agents/. Use when bringing in community agents, team personas, or pre-configured specialists from GitHub repos, raw URLs, or local files. Triggers include "install agent", "import agent", "add agent from URL", "install persona", "agent installer".
---

# Subagent Installer

Imports and registers external subagent definitions into the appropriate domain directory within `.agents/agents/`.

## When to Use

- "Install this cloud engineer agent from GitHub"
- "Import an agent definition from another repository"
- "Add a new marketing specialist agent to `.agents/agents/`"

## CLI Installation

```bash
# From a URL
python scripts/install_agent.py --source https://example.com/agents/Devops_Lead.md --domain "Backend & Infrastructure"

# From a local file
python scripts/install_agent.py --source /path/to/Security_Auditor.md --domain "Backend & Infrastructure" --name Security_Auditor
```

## Post-Install Workflow

1. Verifies the agent lands in the correct domain subfolder.
2. Automatically triggers `generate_index.py` to index the new persona into `skills_and_plugins_index.json`.
