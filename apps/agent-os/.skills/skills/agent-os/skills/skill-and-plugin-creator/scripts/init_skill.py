#!/usr/bin/env python3
"""
Skill & Plugin Initializer - Creates a new skill or plugin bundle from template,
updates skills_and_plugins_index.json, SKILLS_AND_PLUGINS_INDEX.md, and CHANGELOG.md.

Usage:
    init_skill.py <name> [--path <path>] [--plugin] [--display-name "Name"] [--short-description "Blurb"] [--resources references,assets] [--examples]

Examples:
    # Standard Skill -> creates in .skills/skills/
    init_skill.py my-new-skill

    # Plugin Bundle (Pattern 4) -> creates in .skills/plugins/
    init_skill.py my-scraper --plugin --display-name "Web Scraper" --short-description "Deterministic web scraper"
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

MAX_SKILL_NAME_LENGTH = 64
ALLOWED_RESOURCES = {"scripts", "references", "assets"}

SKILL_TEMPLATE = """---
name: {skill_name}
description: [TODO: Complete and informative explanation of what the skill does and when to use it. Include WHEN to use this skill - specific scenarios, file types, or tasks that trigger it.]
---

# {skill_title}

## Overview

[TODO: 1-2 sentences explaining what this skill enables]

## When to Use

[TODO: Clear trigger scenarios and use-cases]

## Workflow

[TODO: Step-by-step procedures]
"""

SKILL_TEMPLATE_PLUGIN = """---
name: {skill_name}
description: {short_description}
---

# {skill_title}

{short_description}

## Quick Start (SDK Usage)

```python
from {import_name} import run

result = run(...)
print(result)
```

## CLI Usage

```bash
python scripts/main.py --help
```

## Manifest & Configuration

See `plugin.json` for entrypoints, UI bindings, and dependencies.
"""


def get_workspace_root() -> Path:
    p = Path(__file__).resolve()
    for parent in p.parents:
        if (parent / ".agents").exists() and (parent / ".skills").exists():
            return parent
    return Path(".").resolve()


def get_skills_root(ws: Path) -> Path:
    return ws / ".skills"


def normalize_skill_name(raw_name: str) -> str:
    name = raw_name.strip().lower()
    name = re.sub(r"[_\s]+", "-", name)
    name = re.sub(r"[^a-z0-9-]", "", name)
    name = re.sub(r"-+", "-", name).strip("-")
    return name


def title_case_skill_name(skill_name: str) -> str:
    words = skill_name.split("-")
    return " ".join(word.capitalize() for word in words)


def parse_resources(resources_str: str) -> set:
    if not resources_str:
        return set()
    resources = {r.strip() for r in resources_str.split(",") if r.strip()}
    invalid = resources - ALLOWED_RESOURCES
    if invalid:
        print(f"[ERROR] Invalid resources: {', '.join(invalid)}")
        print(f"Allowed: {', '.join(ALLOWED_RESOURCES)}")
        sys.exit(1)
    return resources


def append_changelog_entry(ws_root: Path, item_name: str, is_plugin: bool, title: str):
    changelog = ws_root / ".readme" / "changelog.readme.md"
    if not changelog.exists():
        changelog = ws_root / "CHANGELOG.md"
    if not changelog.exists():
        return

    kind = "plugin bundle" if is_plugin else "skill"
    entry = f"- `{item_name}` — {title}. Source: created {kind} via skill-and-plugin-creator."
    text = changelog.read_text(encoding="utf-8", errors="ignore")

    if "## [Unreleased]" in text:
        if "### Added" in text.split("## [Unreleased]")[1]:
            parts = text.split("### Added", 1)
            new_text = parts[0] + "### Added\n" + entry + "\n" + parts[1]
        else:
            parts = text.split("## [Unreleased]", 1)
            new_text = parts[0] + "## [Unreleased]\n\n### Added\n" + entry + "\n" + parts[1]
        changelog.write_text(new_text, encoding="utf-8")
        print(f"[OK] Logged creation to CHANGELOG.md")
    else:
        changelog.write_text(text + f"\n\n### Added\n{entry}\n", encoding="utf-8")
        print(f"[OK] Logged creation to CHANGELOG.md")


def init_skill(skill_name: str, path: str, is_plugin: bool, display_name: str, short_description: str, resources: set, include_examples: bool):
    ws_root = get_workspace_root()
    skills_root = get_skills_root(ws_root)

    if not path:
        target_parent = skills_root / "plugins" if is_plugin else skills_root / "skills"
    else:
        target_parent = Path(path).resolve()

    target_parent.mkdir(parents=True, exist_ok=True)
    skill_dir = target_parent / skill_name

    if skill_dir.exists():
        print(f"[ERROR] Directory already exists: {skill_dir}")
        return None

    try:
        skill_dir.mkdir(parents=True, exist_ok=False)
        print(f"[OK] Created directory: {skill_dir}")
    except Exception as e:
        print(f"[ERROR] Error creating directory: {e}")
        return None

    skill_title = display_name or title_case_skill_name(skill_name)
    short_desc = short_description or f"Deterministic capability for {skill_title}"

    # Write SKILL.md
    skill_md_path = skill_dir / "SKILL.md"
    if is_plugin:
        import_name = skill_name.replace("-", "_")
        skill_content = SKILL_TEMPLATE_PLUGIN.format(
            skill_name=skill_name,
            skill_title=skill_title,
            short_description=short_desc,
            import_name=import_name
        )
    else:
        skill_content = SKILL_TEMPLATE.format(skill_name=skill_name, skill_title=skill_title)

    skill_md_path.write_text(skill_content, encoding="utf-8")
    print("[OK] Created SKILL.md")

    # If Plugin (Pattern 4) -> write plugin.json, requirements.txt, and scripts/main.py
    if is_plugin:
        manifest = {
            "name": skill_name,
            "version": "1.0.0",
            "displayName": skill_title,
            "shortDescription": short_desc,
            "entrypoint": "scripts/main.py",
            "dependencies": {
                "mcp": []
            }
        }
        (skill_dir / "plugin.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        print("[OK] Created plugin.json")

        (skill_dir / "requirements.txt").write_text("# Add Python package dependencies here\n", encoding="utf-8")
        print("[OK] Created requirements.txt")

        scripts_dir = skill_dir / "scripts"
        scripts_dir.mkdir(exist_ok=True)
        script_body = f"""#!/usr/bin/env python3
\"\"\"
Core SDK Script for {skill_title}
Deterministic logic returning structured Python objects.
\"\"\"

import sys
from typing import Dict, Any

def run(*args, **kwargs) -> Dict[str, Any]:
    \"\"\"Core function returning structured results without terminating the process.\"\"\"
    return {{"status": "success", "data": "Hello from {skill_name}"}}

if __name__ == "__main__":
    result = run()
    print(result)
"""
        (scripts_dir / "main.py").write_text(script_body, encoding="utf-8")
        print("[OK] Created scripts/main.py")

    for resource in resources:
        res_dir = skill_dir / resource
        res_dir.mkdir(exist_ok=True)
        print(f"[OK] Created {resource}/")

    print(f"\n[OK] {'Plugin' if is_plugin else 'Skill'} '{skill_name}' initialized successfully at {skill_dir}")

    # Log to CHANGELOG.md
    append_changelog_entry(ws_root, skill_name, is_plugin, skill_title)

    # Reindex
    try:
        gen_script = (
            Path(__file__).resolve().parents[2]
            / "skill-and-plugin-finder"
            / "scripts"
            / "generate_index.py"
        )
        if gen_script.exists():
            subprocess.run([sys.executable, str(gen_script)], capture_output=True, text=True)
            print(f"[OK] Index refreshed (skills_and_plugins_index.json & SKILLS_AND_PLUGINS_INDEX.md)")
    except Exception as e:
        print(f"[WARN] Could not run indexer: {e}")

    return skill_dir


def main():
    parser = argparse.ArgumentParser(description="Create a new skill directory or plugin bundle.")
    parser.add_argument("skill_name", help="Skill or Plugin name (normalized to hyphen-case)")
    parser.add_argument("--path", default="", help="Output directory (defaults to .skills/plugins if --plugin, else .skills/skills)")
    parser.add_argument("--plugin", action="store_true", help="Scaffold as Pattern 4 Plugin Bundle in plugins directory")
    parser.add_argument("--display-name", default="", help="Human-friendly UI display title")
    parser.add_argument("--short-description", default="", help="Short UI description blurb")
    parser.add_argument("--resources", default="", help="Optional comma-separated resource directories: scripts,references,assets")
    parser.add_argument("--examples", action="store_true", help="Create example placeholders")
    args = parser.parse_args()

    skill_name = normalize_skill_name(args.skill_name)
    if not skill_name:
        print("[ERROR] Invalid skill name.")
        sys.exit(1)

    resources = parse_resources(args.resources)
    init_skill(
        skill_name=skill_name,
        path=args.path,
        is_plugin=args.plugin,
        display_name=args.display_name,
        short_description=args.short_description,
        resources=resources,
        include_examples=args.examples
    )


if __name__ == "__main__":
    main()
