---
name: skill-and-plugin-finder
description: Search for existing skills, plugins, and subagents in the workspace. Use when the user asks "do we have a skill for X", "find a plugin for Y", "what skills do we have for Z", "search for [topic]", or before creating a duplicate. Maintains and queries skills_and_plugins_index.json.
---

# Skill & Plugin Finder

Searches the workspace for skills, plugins, and subagents by name, description, role, and use-case keywords. Queries `skills_and_plugins_index.json` for fast, token-efficient lookups without loading full files into the context window.

## When to Use

- "Do we have a skill for PDF editing?"
- "What plugins handle scraping or frontend components?"
- "Which agent handles payment gateways or security?"
- "Find me something for writing documents"
- Before creating a new skill or plugin: "does this capability already exist?"

## Searching the Index

### Unified Search

```bash
python scripts/search_index.py "query keywords"
```

### Filtered Search

```bash
# Search only skills
python scripts/search_index.py --type skill "database"

# Search only plugins
python scripts/search_index.py --type plugin "scraper"

# Search only agents
python scripts/search_index.py --type agent "frontend"
```

### Rebuild Full Index

If skills, plugins, or subagents were added or moved manually, regenerate the unified index:

```bash
python scripts/generate_index.py
```

## Index Maintenance

The registry index `.skills/skills_and_plugins_index.json` is updated automatically when:
- `skill-and-plugin-creator` creates a new skill or plugin
- `skill-and-plugin-updater` updates a skill or plugin
- `skill-and-plugin-installer` installs an external package
- `subagent-creator` creates a new subagent persona

Rebuild manually when bulk edits or monorepo renames occur.