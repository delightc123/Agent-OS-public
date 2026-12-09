#!/usr/bin/env python3
"""
Generate or rebuild skills_and_plugins_index.json and agents_index.json.
Scans skills, plugins, and agents, generating both machine-readable JSON
and human/LLM-readable Markdown tables.

Outputs:
    - .skills/skills_and_plugins_index.json
    - .skills/SKILLS_AND_PLUGINS_INDEX.md
    - .agents/agents_index.json
    - .agents/AGENTS_INDEX.md

Usage:
    python generate_index.py
"""

import json
import re
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path


def get_workspace_root() -> Path:
    p = Path(__file__).resolve()
    for parent in p.parents:
        if (parent / ".agents").exists() and (parent / ".skills").exists():
            return parent
    return Path(".").resolve()


def get_skills_root(ws: Path) -> Path:
    return ws / ".skills"


def extract_skill_frontmatter(skill_path: Path) -> dict:
    skillyaml = skill_path / "SKILL.md"
    if not skillyaml.exists():
        return {}

    content = skillyaml.read_text(encoding="utf-8", errors="ignore")
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return {}

    fm = {}
    for line in match.group(1).split("\n"):
        if ":" in line:
            key, _, value = line.partition(":")
            fm[key.strip()] = value.strip().strip('"').strip("'").strip(">").strip()

    return fm


def extract_use_cases(item_path: Path, description: str) -> list[str]:
    words = (item_path.name + " " + description).lower().split()
    stopwords = {
        "the", "and", "for", "from", "with", "that", "this", "when", "what",
        "have", "has", "will", "would", "could", "should", "into", "with",
        "not", "are", "but", "can", "use", "using", "used", "does", "doesnt",
        "your", "you", "all", "any", "each", "every", "about", "also", "skill", "plugin"
    }
    keywords = [w.strip("-") for w in words if len(w) >= 3 and w.strip("-") not in stopwords]
    seen = set()
    unique = []
    for kw in keywords:
        if kw not in seen:
            seen.add(kw)
            unique.append(kw)
    return unique[:20]


def scan_skills_directory(skills_dir: Path, ws_root: Path) -> list[dict]:
    if not skills_dir.exists():
        return []

    skills = []
    # Scan standard skills in skills/
    for skill_path in sorted(skills_dir.iterdir()):
        if not skill_path.is_dir() or skill_path.name.startswith("."):
            continue

        fm = extract_skill_frontmatter(skill_path)
        name = fm.get("name", skill_path.name)
        description = fm.get("description", "")

        try:
            rel_path = skill_path.relative_to(ws_root).as_posix()
        except Exception:
            rel_path = str(skill_path)

        entry = {
            "name": name,
            "type": "skill",
            "description": description,
            "path": rel_path,
            "use_cases": extract_use_cases(skill_path, description),
        }
        skills.append(entry)

        # If this is agent-os or a bundle with an inner skills/ directory, index inner skills too
        nested_skills_dir = skill_path / "skills"
        if nested_skills_dir.exists() and nested_skills_dir.is_dir():
            for nested_path in sorted(nested_skills_dir.iterdir()):
                if not nested_path.is_dir() or nested_path.name.startswith("."):
                    continue
                nested_fm = extract_skill_frontmatter(nested_path)
                n_name = nested_fm.get("name", nested_path.name)
                n_desc = nested_fm.get("description", "")
                try:
                    n_rel_path = nested_path.relative_to(ws_root).as_posix()
                except Exception:
                    n_rel_path = str(nested_path)

                entry = {
                    "name": n_name,
                    "type": "skill",
                    "bundle": skill_path.name,
                    "description": n_desc,
                    "path": n_rel_path,
                    "use_cases": extract_use_cases(nested_path, n_desc),
                }
                skills.append(entry)

    return skills


def scan_plugins_directory(plugins_dir: Path, ws_root: Path) -> list[dict]:
    if not plugins_dir.exists():
        return []

    plugins = []
    for plugin_path in sorted(plugins_dir.iterdir()):
        if not plugin_path.is_dir() or plugin_path.name.startswith("."):
            continue

        fm = extract_skill_frontmatter(plugin_path)
        name = fm.get("name", plugin_path.name)
        description = fm.get("description", "")

        try:
            rel_path = plugin_path.relative_to(ws_root).as_posix()
        except Exception:
            rel_path = str(plugin_path)

        entry = {
            "name": name,
            "type": "plugin",
            "description": description,
            "path": rel_path,
            "use_cases": extract_use_cases(plugin_path, description),
        }

        plugin_json = plugin_path / "plugin.json"
        if not plugin_json.exists():
            claude_plugin = plugin_path / ".claude-plugin" / "plugin.json"
            if claude_plugin.exists():
                plugin_json = claude_plugin

        if plugin_json.exists():
            try:
                pdata = json.loads(plugin_json.read_text(encoding="utf-8", errors="ignore"))
                entry["display_name"] = pdata.get("displayName") or pdata.get("display_name", "")
                entry["short_description"] = pdata.get("shortDescription") or pdata.get("short_description", "")
                if "entrypoint" in pdata:
                    entry["entrypoint"] = pdata["entrypoint"]
            except Exception:
                pass

        plugins.append(entry)

    return plugins


def extract_agent_metadata(agent_file: Path, ws_root: Path, agents_root: Path) -> dict:
    content = agent_file.read_text(encoding="utf-8", errors="ignore")
    lines = content.splitlines()

    title = agent_file.stem
    role = ""
    persona = ""
    category = agent_file.parent.name if agent_file.parent != agents_root else "Orchestration"

    for line in lines:
        if line.startswith("## Agent Name:"):
            title = line.replace("## Agent Name:", "").strip()
        elif line.startswith("**Persona:**"):
            persona = line.replace("**Persona:**", "").strip()
        elif line.startswith("**Role:**"):
            role = line.replace("**Role:**", "").strip()

    description = persona or role
    if not description:
        for line in lines:
            line = line.strip()
            if line and not line.startswith("#") and not line.startswith("---"):
                description = line
                break

    try:
        rel_path = agent_file.relative_to(ws_root).as_posix()
    except Exception:
        rel_path = str(agent_file)

    return {
        "name": agent_file.stem,
        "title": title,
        "category": category,
        "role": role,
        "persona": persona[:200] if persona else "",
        "description": description[:200] if description else "",
        "path": rel_path,
        "use_cases": extract_use_cases(agent_file, f"{title} {role} {persona}"),
    }


def scan_agents_directory(agents_root: Path, ws_root: Path) -> list[dict]:
    if not agents_root.exists():
        return []

    agents = []
    # 1. Root level agent files (e.g. Agent-Orchestrator.md)
    for f in agents_root.glob("*.md"):
        if f.is_file() and not f.name.endswith("_INDEX.md"):
            agents.append(extract_agent_metadata(f, ws_root, agents_root))

    # 2. Subagents under .agents/agents/**
    sub_agents_dir = agents_root / "agents"
    if sub_agents_dir.exists():
        for f in sub_agents_dir.rglob("*.md"):
            if f.is_file() and not f.name.endswith("_INDEX.md"):
                agents.append(extract_agent_metadata(f, ws_root, agents_root))

    return agents


def generate_skills_and_plugins_markdown(skills: list[dict], plugins: list[dict]) -> str:
    md = [
        "# Skills & Plugins Index",
        "",
        "> Master directory of all skills and plugins registered in the Agent OS ecosystem.",
        "",
        "## Plugins (`.skills/plugins/`)",
        "",
        "| Plugin Name | Description | Path |",
        "| :--- | :--- | :--- |",
    ]
    if not plugins:
        md.append("| *(None currently installed)* | — | — |")
    else:
        for p in plugins:
            name = p.get("display_name") or p.get("name")
            desc = p.get("short_description") or p.get("description", "")
            desc_clean = desc.replace("\n", " ")[:120]
            path = p["path"]
            md.append(f"| **`{name}`** | {desc_clean} | [`{path}`]({path.removeprefix('.skills/')}) |")

    md.extend([
        "",
        "## Skills (`.skills/skills/`)",
        "",
        "| Skill Name | Bundle / Category | Description | Path |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for s in skills:
        name = s.get("name")
        bundle = s.get("bundle", "Standalone")
        desc = s.get("description", "")
        desc_clean = desc.replace("\n", " ")[:100]
        path = s["path"]
        md.append(f"| **`{name}`** | {bundle} | {desc_clean} | [`{path}`]({path.removeprefix('.skills/')}) |")

    return "\n".join(md) + "\n"


def generate_agents_markdown(agents: list[dict]) -> str:
    md = [
        "# Agent OS Subagents Index",
        "",
        "> Master directory of all autonomous specialist personas registered in `.agents/agents/`.",
        "",
        "| Agent Name | Domain Category | Role & Specialty | File Path |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for a in sorted(agents, key=lambda x: (x.get("category", ""), x.get("name", ""))):
        title = a.get("title") or a.get("name")
        category = a.get("category", "General")
        role = a.get("role") or a.get("description", "")
        role_clean = role.replace("\n", " ")[:120]
        path = a.get("path")
        md.append(f"| **{title}** | `{category}` | {role_clean} | [`{a['name']}`]({path.removeprefix('.agents/')}) |")

    return "\n".join(md) + "\n"


def main():
    ws_root = get_workspace_root()
    skills_root = get_skills_root(ws_root)
    agents_root = ws_root / ".agents"

    print(f"Indexing Workspace: {ws_root}")
    print(f"Skills Root:        {skills_root}")
    print(f"Agents Root:        {agents_root}")

    skills = scan_skills_directory(skills_root / "skills", ws_root)
    plugins = scan_plugins_directory(skills_root / "plugins", ws_root)
    agents = scan_agents_directory(agents_root, ws_root)

    # 1. Write skills_and_plugins_index.json
    skills_and_plugins_index = {
        "version": "2.0.0",
        "total_skills": len(skills),
        "total_plugins": len(plugins),
        "skills": skills,
        "plugins": plugins,
    }
    index_json_path = skills_root / "skills_and_plugins_index.json"
    index_json_path.write_text(json.dumps(skills_and_plugins_index, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Wrote {len(skills)} skills and {len(plugins)} plugins -> {index_json_path}")

    # 2. Write SKILLS_AND_PLUGINS_INDEX.md
    skills_md_path = skills_root / "SKILLS_AND_PLUGINS_INDEX.md"
    skills_md_content = generate_skills_and_plugins_markdown(skills, plugins)
    skills_md_path.write_text(skills_md_content, encoding="utf-8")
    print(f"[OK] Wrote Markdown index -> {skills_md_path}")

    # 3. Write agents_index.json in .agents/
    agents_index = {
        "version": "2.0.0",
        "total_agents": len(agents),
        "agents": agents,
    }
    agents_json_path = agents_root / "agents_index.json"
    agents_json_path.write_text(json.dumps(agents_index, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Wrote {len(agents)} agents -> {agents_json_path}")

    # 4. Write AGENTS_INDEX.md in .agents/
    agents_md_path = agents_root / "AGENTS_INDEX.md"
    agents_md_content = generate_agents_markdown(agents)
    agents_md_path.write_text(agents_md_content, encoding="utf-8")
    print(f"[OK] Wrote Markdown subagent index -> {agents_md_path}")


if __name__ == "__main__":
    main()
