<h1 align="center">Frequently asked questions</h1>

[Agent OS workspace overview](../README.md)

| Question | Answer |
| --- | --- |
| Where does the CLI put the workspace? | In `~/.agent-os`. The npm or pnpm global package installation controls where the executable itself lives. |
| What happens if Agent OS is already installed? | The installer refuses to replace an existing file or directory. Keep any local customizations in your workspace. |
| Does the CLI connect all my AI tools? | The CLI sets up the shared workspace. Tool-specific discovery and synchronization require separate integration. |
| How can I use a skill today? | Open the skill's `SKILL.md`, or have your assistant load that path. Use your tool's documented skill directory for native discovery. |
| Where do I put MCP credentials? | Use environment variables or the target tool's secret store. Use the local catalog for server definitions and references to credentials. |
| How do I create a skill? | Keep its main instructions in `SKILL.md` and add references or scripts when they are needed. Follow the [contribution guide](contributing.readme.md). |
| Where do I find the frameworks and landing app? | The source repository includes framework documentation and the landing scaffold. The CLI install focuses on the local Agent OS workspace. |

See the [getting-started guide](getting-started.readme.md) for installation and workspace paths.
