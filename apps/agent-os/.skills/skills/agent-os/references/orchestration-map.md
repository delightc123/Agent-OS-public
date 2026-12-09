# Agent OS Orchestration & Routing Map

| Domain / Intent | Target Skill | CLI / Script Entrypoint | Primary Target Directory |
| :--- | :--- | :--- | :--- |
| **Create a standard skill** | `skill-and-plugin-creator` | `init_skill.py <name>` | `.skills/skills/<name>/` |
| **Create a plugin bundle** | `skill-and-plugin-creator` | `init_skill.py <name> --plugin` | `.skills/plugins/<name>/` |
| **Search skills, plugins, or agents** | `skill-and-plugin-finder` | `search_index.py "<query>"` | `skills_and_plugins_index.json` |
| **Install external skill / plugin** | `skill-and-plugin-installer` | `install-skill-from-github.py` | `.skills/skills/` or `.skills/plugins/` |
| **Update / sync skill or plugin** | `skill-and-plugin-updater` | `update_skill.py <name>` | `.skills/skills/` or `.skills/plugins/` |
| **Create new subagent persona** | `subagent-creator` | `init_agent.py <name> --domain "<D>"` | `.agents/agents/<Domain>/` |
| **Find subagent by role/task** | `subagent-finder` | `find_agent.py "<query>"` | `.agents/agents/` |
| **Import external agent** | `subagent-installer` | `install_agent.py --source <src>` | `.agents/agents/<Domain>/` |
| **Audit / update subagent** | `subagent-updater` | `update_agent.py <name>` | `.agents/agents/<Domain>/` |
| **Rebuild full index registry** | `skill-and-plugin-finder` | `generate_index.py` | `.skills/skills_and_plugins_index.json` |
