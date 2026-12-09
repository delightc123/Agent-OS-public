<h1 align="center">Contributing</h1>

[Agent OS workspace overview](../README.md)

## Choose a contribution

| Work | Where to start |
| --- | --- |
| Improve setup or troubleshooting | [Getting started](getting-started.readme.md) and [FAQ](faq.readme.md) |
| Add a reusable skill | `.skills/skills/<name>/SKILL.md` |
| Define a specialist subagent | `.agents/agents/` |
| Add a rule profile | `.agents.md/<profile>/AGENTS.md` and its local rules |
| Update an existing prompt | `global_workflows/` |

## Contribute a skill or plugin

Choose a specific problem that comes up across projects. Use a short, descriptive name and write one sentence that explains when an assistant should load the skill. Keep the main workflow in `SKILL.md` and put supporting material in nearby references, examples, or scripts. Declare any runtime dependencies and review licenses and notices for third-party content.

Use relative links or portable workspace paths. Verify the examples with ordinary inputs and confirm the instructions work from an installed copy. Check for duplicates and update the catalog and changelog as appropriate. See [maintenance](maintenance.readme.md).

## Review your changes

- Stage only the files included in your contribution.
- Document the verified behavior, prerequisites, and any integration gaps.
- Check that the new documentation links resolve.
- Review the installed workspace when a change affects the package payload.
