---
name: subagent-updater
description: >
  Audit, update, and align existing subagent personas in .agents/agents/. Use when adding new tools, updating constraints, syncing with AGENTS.md rules, or verifying schema completeness. Triggers include "update agent", "sync agent", "add tool to agent", "audit agent", "validate agent", "agent updater".
---

# Subagent Updater

Audits and updates existing subagent personas to prevent architectural drift, synchronize tool permissions, and ensure adherence to the 15-section Agent OS standard.

## When to Use

- "Add Supabase MCP to Database_Architect.md"
- "Audit Frontend.md for missing sections"
- "Update constraints on Billing_Payments_Agent.md"

## CLI Operations

### Audit & Validate

```bash
python scripts/update_agent.py Frontend --validate
```

### Append Tools to Agent

```bash
python scripts/update_agent.py Database_Architect --add-tool "Supabase MCP Server" --add-tool "PostgreSQL CLI"
```

## Maintenance Guarantees

Whenever an agent file is updated, `update_agent.py` ensures:
- The 15 standard schema sections remain intact
- `skills_and_plugins_index.json` is refreshed with the latest capabilities
