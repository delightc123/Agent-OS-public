---
name: skill-and-plugin-installer
description: >
  Install a skill or plugin bundle from a GitHub repo or URL into the workspace. Use when the user asks to install a skill or plugin from GitHub, a URL, or a repo path. Triggers include "install skill from GitHub", "install plugin from GitHub", "add skill from repo", "install plugin from URL". Routes plugins to .skills/plugins/ and skills to .skills/skills/.
---

# Skill & Plugin Installer

Installs skills into `.skills/skills/<skill-name>/` and plugins into `.skills/plugins/<plugin-name>/` from GitHub repositories or direct URLs.

## Installation Methods

### Install a Standard Skill (into `.skills/skills/`)

```bash
python scripts/install-skill-from-github.py --repo <owner>/<repo> --path <path/to/skill> [--ref <branch-or-tag>]
```

### Install a Plugin Bundle (into `.skills/plugins/`)

```bash
python scripts/install-skill-from-github.py --repo <owner>/<repo> --path <path/to/plugin> --dest .skills/plugins
```

### From a GitHub URL

```bash
python scripts/install-skill-from-github.py --url https://github.com/<owner>/<repo>/tree/<ref>/<path/to/package>
```

## Routing & Options

| Option | What it does | Default |
| :--- | :--- | :--- |
| `--repo` | `owner/repo` format | required if no `--url` |
| `--url` | Full GitHub URL | required if no `--repo` |
| `--path` | Path to skill or plugin inside the repo | required |
| `--ref` | Branch, tag, or commit SHA | `main` |
| `--dest` | Destination directory (`.skills/skills` or `.skills/plugins`) | `.skills/skills` |
| `--name` | Override destination folder name | derived from path |

## Post-Install Workflow

1. **Validation**: Runs `quick_validate.py` on the installed directory.
2. **Auto-Reindex**: Automatically invokes `skill-and-plugin-updater/scripts/reindex_skill.py` to register the new item into `.skills/skills_and_plugins_index.json`.
3. **Changelog Entry**: Automatically records the installation into `.readme/changelog.readme.md`.