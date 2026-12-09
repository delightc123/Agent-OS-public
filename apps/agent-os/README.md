# Agent OS workspace

The workspace holds the local system for sharing rules, subagents, skills, plugins, MCP servers, and workflow prompts across AI tools.

| Path | Purpose |
| --- | --- |
| `AGENTS.md` and `.rules/` | Root agent instructions and governance for the workspace. |
| `.agents/agents/` | Specialist subagent definitions. |
| `.agents.md/` | Reusable rules by domain. The supplied `BWA (Coding)` profile provides coding rules. You can add profiles for finance, knowledge work, or another domain. |
| `.skills/skills/` and `.skills/plugins/` | The shared skill library and plugin bundles. |
| `global_workflows/` | Reusable workflow prompts. |
| `memory.md` and `.memory/` | The working memory index, decision history, and session history. |
| `README.md` and `.readme/` | The documentation index and focused guides. |
| `CONTEXT.md` | The workspace purpose and operating context. |
| `mcp.json` | Local MCP server catalog. The installer creates it from `mcp.example.json`. In a source checkout, use the example to create your own local catalog. |
| `settings.json` | Portable starter settings. |

Read the [getting-started guide](.readme/getting-started.readme.md) for setup, the [FAQ](.readme/faq.readme.md) for common questions, and the [maintenance guide](.readme/maintenance.readme.md) for workspace changes.
