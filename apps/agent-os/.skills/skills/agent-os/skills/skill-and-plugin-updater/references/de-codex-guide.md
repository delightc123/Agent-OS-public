# De-Codexing Checklist

When updating a skill that originated from Codex or contains Codex-specific commands, apply this checklist before the skill goes live.

## What to Find and Replace

| Find | Replace with |
|------|-------------|
| `codex mcp add <name>` | Generic MCP config instructions (see below) |
| `$CODEX_HOME/skills` | `.skills/skills/` |
| `$CODEX_HOME` | The tool's default skills directory |
| `~/.codex/skills/` | `.skills/skills/` |
| `codex --enable rmcp_client` | The tool's equivalent MCP enable command |
| "Restart Codex" | "Restart your AI tool" |
| Agent-specific prompts mentioning "Codex" | Generic "agent" language |

## Generic MCP Config Instruction

When you see `codex mcp add <name>`, replace with:

```markdown
**MCP Configuration:** Add this skill's MCP server to your tool's MCP config.
Refer to your tool's documentation for the exact steps to add an MCP server.
```

## File Extensions to Check

After copying, run a grep sweep across the skill folder:

```bash
grep -ri "codex\|CODEX_HOME\|codex --enable" .
```

Files to check specifically:
- `SKILL.md` (body and frontmatter)
- `references/*.md`
- `scripts/*.sh`, `scripts/*.py`, `scripts/*.mjs`
- `agents/*.yaml`

## Preserving vs Replacing

**Always preserve:**
- Actual OpenAI product names (gpt-5.3-codex, etc.)
- References to the OpenAI Codex manual (it's a public document)
- Skill names that start with `codex-` (they are workspace skill identifiers, not tool commands)

**Always replace:**
- Commands to configure the Codex tool
- Paths referencing Codex's internal directory structure
- Instructions that require restarting Codex specifically

## After De-Codexing

1. Run `scripts/quick_validate.py` on the updated skill
2. Verify no tool-specific commands remain in SKILL.md
3. Log the de-Codex pass in CHANGELOG.md under the skill's update entry