<h1 align="center">Workspace maintenance</h1>

[Agent OS workspace overview](../README.md)

## Skill and agent changes

- Check for duplicates before adding a skill, plugin, or subagent.
- Keep each skill in its own directory with a `SKILL.md` file. Keep each specialist subagent in its own file under `.agents/agents/`.
- Record changes that affect users in the [changelog](changelog.readme.md). Update the skill catalog after adding, renaming, or removing published entries.

## Documentation and packaging

- Update discovery guidance when agents or skills move, and check relative links from the workspace.
- Build the CLI archive from the monorepo root using `pnpm pack:cli`. Review the exact package contents, then install that archive in a clean environment and verify library paths.
- Use the source repository to edit the framework and landing files. Confirm they are omitted from the installer archive.
- Review MCP and settings changes for machine-specific values, credentials, and unintended local state before including any files in a release.
