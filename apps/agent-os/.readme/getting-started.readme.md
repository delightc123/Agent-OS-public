<h1 align="center">Getting started</h1>

[Agent OS workspace overview](../README.md)

## Install from a local build

From the source repository root, run the following commands with the project's Node.js and pnpm versions.

```sh
pnpm pack:cli /tmp
pnpm --package /tmp/auscera-agent-os-0.1.0.tgz dlx agent-os install
```

The installer creates `~/.agent-os` for the current user. It refuses to replace an existing file or directory at that path.

For repeated package builds, choose an empty output directory and use its archive path in the install command.

## Install after the npm release

The planned npm package is `@auscera/agent-os`. After the first version is published, use either one-line installer.

```sh
npx --yes @auscera/agent-os install
pnpm dlx @auscera/agent-os install
```

To keep the CLI on your PATH, use one of these commands and then run `agent-os install`.

```sh
npm install -g @auscera/agent-os
pnpm add -g @auscera/agent-os
```

## Configure the workspace

| Add or change | Workspace location |
| --- | --- |
| Shared agent instructions | `AGENTS.md` and `.rules/` |
| Reusable rule profiles | `.agents.md/` |
| Subagent definitions | `.agents/agents/` |
| Skills or plugin bundles | `.skills/skills/` or `.skills/plugins/` |
| Reusable prompts | `global_workflows/` |
| MCP server catalog | Local `mcp.json` |
| Workspace settings | `settings.json` |

The installer creates the MCP catalog from `mcp.example.json`. In a source checkout, use the example to create a local catalog. Keep credentials in the environment or your tool's secret store.

A skill is a folder containing `SKILL.md` and optional reference files or scripts. To use one, open its `SKILL.md` or ask your assistant to load it from the workspace. Consult your tool's documentation to set up native discovery. Tool integrations and config synchronization require a separate setup.

The CleoEdits, Design Labs, and Logo Design Labs skills use their own project CLIs. Follow the relevant skill's setup instructions before running its commands.
