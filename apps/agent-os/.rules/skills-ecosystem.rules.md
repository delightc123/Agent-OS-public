# Skills Ecosystem & Lifecycle Rules

> **Scope**: Governs skill package creation, validation, metadata standards, index synchronization, and changelog discipline across the `Agents-OS` skill library (`.skills/skills/`).

---

## 1. Domain Invariants (Hard Constraints)

1. **Mandatory YAML Frontmatter**: Every skill must have a root `SKILL.md` containing strictly valid YAML frontmatter with `name` (matching the folder name in kebab-case) and `description` (action-oriented summary explaining when and why to activate).
2. **Structural Pattern Compliance**: Every skill must strictly adhere to one of the 5 established architectural patterns:
   - **Pattern 1 (Minimal)**: `SKILL.md` only (simple guidelines/rules).
   - **Pattern 2 (With references)**: `SKILL.md` + `reference/` (deep domain knowledge).
   - **Pattern 3 (With references + examples)**: `SKILL.md` + `reference/` + `examples/` (multi-step workflows).
   - **Pattern 4 (Full suite)**: `SKILL.md` + `reference/` + `examples/` + `scripts/` + `assets/` (tools with executable code).
   - **Pattern 5 (Composite / System)**: Comprehensive multi-agent architecture systems.
3. **Mandatory Index Registration**: Whenever a skill or plugin is created, modified, or deleted, `.skills/skills_and_plugins_index.json` and `.skills/SKILLS_AND_PLUGINS_INDEX.md` MUST be synchronized using `python ".skills/skills/agent-os/skills/skill-and-plugin-updater/scripts/reindex_all.py"` or `skill-and-plugin-finder`.
4. **Mandatory CHANGELOG Entry**: Every skill addition, update, or deprecation MUST be documented in `.readme/changelog.readme.md` with date, category, author, and description.
5. **No Broken Scripts**: All helper scripts in `scripts/` must be self-contained or explicitly declare their dependencies.
6. **Zero Vibe-Editing**: Never edit an existing skill without first verifying its current structure and validating with `quick_validate.py`.

---

## 2. Approved Implementation Patterns

### Standard YAML Frontmatter
```markdown
---
name: doc-writing
description: "Author comprehensive, Notion-tier plans, audits, RFCs, specs, and markdown documents with YAML frontmatter, visual representations (Mermaid/ASCII/tables), and GFM alerts. Use whenever writing any .md artifact or report."
---

# Document Writing Standard
...
```

### Skill Validation Command
```bash
# Validate skill structure and frontmatter compliance
python ".skills/skills/agent-os/skills/skill-and-plugin-creator/scripts/quick_validate.py" ".skills/skills/<skill-name>"

# Re-index all skills across the repository
python ".skills/skills/agent-os/skills/skill-and-plugin-updater/scripts/reindex_all.py"
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| Missing YAML frontmatter | Prevents discovery by AI agent loaders | Always include `name` and `description` block |
| Mismatched `name` and directory | Causes agent execution failure | Directory name must match `name:` in frontmatter |
| Untracked skill additions | Creates ghost skills unknown to the index | Run `reindex_all.py` and log in `.readme/changelog.readme.md` |
| Bloated monolithic `SKILL.md` (> 500 lines) | Causes context degradation | Split into `reference/` and `examples/` (Pattern 2/3) |

---

## 4. Verification & Validation Checklist

- [ ] Does `SKILL.md` begin with valid YAML frontmatter containing `name` and `description`?
- [ ] Does the folder name exactly match `name:`?
- [ ] Does `python ".skills/skills/agent-os/skills/skill-and-plugin-creator/scripts/quick_validate.py" "<skill_dir>"` return 0 errors?
- [ ] Is the skill logged in `.readme/changelog.readme.md`?
- [ ] Has `.skills/skills_and_plugins_index.json` been refreshed?
