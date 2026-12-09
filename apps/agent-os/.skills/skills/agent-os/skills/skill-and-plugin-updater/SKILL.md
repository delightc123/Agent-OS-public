---
name: skill-and-plugin-updater
description: >
  Update an existing skill or plugin to a newer version. Use when a skill or plugin is outdated, has known improvements available, or when syncing with a remote source. Triggers include "update skill", "update plugin", "sync plugin", "refresh from source", "upgrade skill". Searches both .skills/skills/ and .skills/plugins/. Refreshes skills_and_plugins_index.json.
---

# Skill & Plugin Updater

Updates an existing skill or plugin to a newer version from a specified source (GitHub, URL, local folder, cloud, or Kimi). Preserves local custom workflows where possible, logs changes to `.readme/changelog.readme.md`, and refreshes `skills_and_plugins_index.json`.

## Prerequisites

- Use Python 3.12 or later.
- The skill or plugin must already exist in `.skills/skills/<name>/` or `.skills/plugins/<name>/`.
- You must know the source type (GitHub, URL, local path, cloud, Kimi).

## Automated Update

Use `update_skill.py` — it handles fetching, de-Codexing, validation, CHANGELOG logging, and reindexing:

```bash
# Update from GitHub
python scripts/update_skill.py <skill-or-plugin-name> --source github --repo owner/repo --path path/to/source --ref main

# Update from URL archive
python scripts/update_skill.py <skill-or-plugin-name> --source url --url https://example.com/package.tar.gz

# Update from local folder
python scripts/update_skill.py <skill-or-plugin-name> --source local --path .system/my-package
```

The script automatically:
1. Locates the target in `.skills/skills/` or `.skills/plugins/`
2. Fetches and overlays update files
3. Runs structural validation (`quick_validate.py`)
4. Appends to `.readme/changelog.readme.md`
5. Updates `skills_and_plugins_index.json` via `reindex_skill.py`