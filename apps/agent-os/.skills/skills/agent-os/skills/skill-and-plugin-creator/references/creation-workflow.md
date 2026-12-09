# Skill Creation Workflow — Deep Dive

This document covers the detailed protocol for each step in the skill creation workflow, with emphasis on forward-testing and quality standards.

---

## Step 1: Understanding the Use-Case

### Minimum Viable Understanding

You need three things before proceeding:
1. A concrete skill name (even rough)
2. 2–3 example prompts or requests the skill should handle
3. A destination (default: `.skills/skills/<skill-name>/`)

### Questions to Ask

**Name and scope:**
- "What would a user say that should activate this skill?"
- "Is this a one-off task or a recurring use-case?"
- "Does an existing skill already cover this?"

**Trigger refinement:**
- "Should this activate on specific keywords, file types, or intent patterns?"
- "Are there phrases that should NOT trigger it?"

**Resources:**
- "Does this need scripts, reference docs, or templates?"
- "Do you have existing scripts or documentation to bundle?"

### What "Concrete Examples" Look Like

Bad: "A skill for writing emails"
Good: `"Write a follow-up email to the client after a demo"`, `"Send a status update to stakeholders every Friday"`

Bad: "A PDF skill"
Good: `"Rotate all pages in this PDF"`, `"Extract text from this scanned document"`, `"Compress this PDF to under 500KB"`

---

## Step 2: Planning the Structure

### Decision Tree

```
Does the skill react to editor events (tool-specific hooks)?
├── YES → Use a hook-based pattern (tool-specific, not portable)
└── NO
    ├── Is it single-purpose and < 200 lines of content?
    │   ├── YES → Pattern 1: Minimal (SKILL.md only)
    │   └── NO
    ├── Does it need runnable scripts or reusable assets?
    │   ├── YES → Pattern 4: Full-suite
    │   └── NO
    │       ├── Does it benefit from annotated examples?
    │       │   ├── YES → Pattern 3: With-examples
    │       │   └── NO → Pattern 2: With-references
```

### What Goes in Each Location

| SKILL.md | reference/ | examples/ | scripts/ |
|----------|-----------|-----------|----------|
| Workflow steps | Detailed API docs | Annotated walkthroughs | Executable code |
| Trigger conditions | Schema definitions | Scenario walkthroughs | Automation scripts |
| Decision guidance | Best practices | Before/after comparisons | Deterministic utilities |
| Summary tables | Background context | — | — |

---

## Step 3: Initializing the Skill

```bash
scripts/init_skill.py <skill-name> --path <output-directory> [--resources scripts,references,assets] [--examples]
```

### Flags

| Flag | What it does |
|------|-------------|
| `--resources` | Creates specified directories. Default: all three |
| `--examples` | Creates placeholder example files |

### After Initialization

The script creates:
- `<skill-name>/SKILL.md` — template with TODOs
- `<skill-name>/scripts/` (if requested)
- `<skill-name>/references/` (if requested)
- `<skill-name>/assets/` (if requested)
- `<skill-name>/examples/` (if `--examples`)

Delete any directories you don't need. Empty directories are noise.

---

## Step 4: Implementing Resources

### Scripts

- Write scripts to be self-contained and environment-agnostic
- Use `SCRIPT_DIR` or equivalent to find their own location — never hardcode absolute paths
- Test every script by actually running it
- If you have 20 similar scripts, test a representative sample of 3–5

### References

- Each reference file should cover one topic
- Add a table of contents at the top for files > 100 lines
- Keep references one level deep from SKILL.md

### Assets

- Assets are copied, not loaded into context
- Include only files that will be used verbatim in output

---

## Step 5: Writing SKILL.md

### Frontmatter

```yaml
---
name: skill-name
description: Clear description of what the skill does AND all trigger conditions.
  Include specific phrases, topics, and use-cases that should activate it.
  All "when to use" information goes here — not in the body.
---
```

### Body Structure

```markdown
# Skill Name

> One-line description (gerund form, ≤ 64 chars)

## Triggers
Conditions that activate this skill.

## Workflow
Step-by-step. Use numbered lists for sequences, bullets for parallel options.

## Reference map
Table: File → When to read it.

## Examples  (Pattern 3+ only)
Table: Scenario → File.
```

### Line Count Rule

Keep the body under 500 lines. If you're at 400 lines and adding content, split into a reference file.

---

## Step 6: Forward-Testing Protocol

Forward-testing validates that a skill works in the hands of an agent that has no context beyond what the skill provides.

### When to Forward-Test

| Situation | Forward-test? |
|-----------|--------------|
| Simple Pattern 1 skill | Optional — basic validation suffices |
| Pattern 2+ with complex branching | Strongly recommended |
| Guardrail or enforcement skills | Mandatory |
| Skills that invoke external tools/APIs | Mandatory |
| Any skill used in production | Mandatory before relying on it |

### How to Forward-Test

**1. Launch a fresh subagent** with a realistic request that should trigger the skill.

**2. Pass only:**
- The skill path
- A realistic user prompt
- Any artifacts the skill needs to work on (files, documents)

**Do NOT pass:** your diagnosis, the intended solution, hints about what should happen.

**3. Evaluate the result** based on:
- Did the skill activate correctly?
- Was the output correct and complete?
- Were any resources (scripts, references) used correctly?
- Were there any hallucinations or missed dependencies?

### Forward-Test Prompt Template

```
Use the skill at /path/to/skill-name to [realistic task description].

[Optional: relevant artifact if the skill works on files/docs]
```

NOT:
```
Test the skill at /path/to/skill-name. The user wants to [description].
The skill should [expected behavior].
```

### Treating Results

**If the subagent succeeds without hints:** The skill is solid.

**If the subagent fails but would succeed with a hint:** The skill is missing context or clarity. Tighten the SKILL.md or add to references.

**If the subagent fails even with full context:** The skill design is wrong. Revisit Step 2.

---

## Step 7: Logging

After creation, update `.readme/changelog.readme.md` in the workspace documentation suite:

```markdown
## [Unreleased] - YYYY-MM-DD

### Added
- `skill-name` — Brief description. Source: created from scratch.
```

Format: Skill name in code ticks, one line per skill, source noted.

---

## Quality Checklist

Before marking a skill complete, verify:

- [ ] Name is lowercase, hyphenated, ≤ 64 chars
- [ ] Description includes all trigger conditions
- [ ] SKILL.md body ≤ 500 lines
- [ ] All reference files linked from SKILL.md
- [ ] All scripts tested and working
- [ ] Unused directories deleted
- [ ] `.readme/changelog.readme.md` updated
- [ ] Forward-tested (if applicable)