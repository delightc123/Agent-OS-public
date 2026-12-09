# Agent OS

Agent OS is a shared local workspace for managing rules, subagents, skills, plugins, MCP server definitions, and workflows across AI tools. The [workspace guide](apps/agent-os/README.md) explains the files an Agent OS user sees. [Bezalel](https://bezalel.sh/) is the cloud successor.

## Monorepo

| Path | Purpose |
| --- | --- |
| [`apps/agent-os/`](apps/agent-os/) | Canonical Agent OS workspace. Open this directory to work directly from a clone. |
| [`apps/landing/`](apps/landing/) | Blank Next.js App Router scaffold for the future landing page. |
| [`packages/cli/`](packages/cli/) | CLI package and release file list for the global installation. |
| [`.framework/`](.framework/) | BWA and PPA framework documentation for people who browse or clone the repository. |

## Develop from a clone

Use Node.js 22 or newer and install with pnpm from the monorepo root.

```sh
pnpm install
pnpm dev
```

Run `pnpm build` to build the Next.js scaffold. Run `pnpm pack:cli` to create the local npm archive. See [getting started](apps/agent-os/.readme/getting-started.readme.md) for installation and workspace setup.

## License

Agent OS is available under the [MIT License](LICENSE). Bundled third-party materials carry their own license notices.
