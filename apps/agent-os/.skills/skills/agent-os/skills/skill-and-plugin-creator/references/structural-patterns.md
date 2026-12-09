# Skill Structural Patterns

Every skill in this workspace follows one of five structural patterns. Pick the simplest pattern that fits the skill's scope — complexity should match the skill's purpose, not exceed it.

---

## Pattern 1 — Minimal

**Structure:**

```
skill-name/
└── SKILL.md
```

**When to use:** Single-purpose skills that are fully self-contained. The SKILL.md body contains everything: trigger conditions, workflow, reference inline.

**When NOT to use:** If you find yourself repeating a section across multiple skills, that section belongs in a shared reference.

**Rules:**

- SKILL.md ≤ 500 lines
- All content is trigger-to-completion in one file
- No external dependencies beyond what the agent already has

**Examples in this workspace:** `pdf-official`, `codex-pdf`

---

## Pattern 2 — With References

**Structure:**

```
skill-name/
├── SKILL.md
└── reference/
    ├── overview.md
    ├── api.md
    └── patterns.md
```

**When to use:** Skills with multiple workflow branches, complex APIs, or nuanced decision logic that would make SKILL.md unreadable if fully expanded.

**When NOT to use:** If the skill has runnable code examples that users need to execute.

**Rules:**

- SKILL.md ≤ 500 lines; reads reference files on demand
- `reference/` contains non-executable documentation only
- Reference files are loaded lazily (not bundled with SKILL.md)
- Use `## Reference map` section in SKILL.md to list available reference files and when to read each

**Loading strategy:** Agent reads SKILL.md on trigger, then opens specific reference files only when their corresponding section is reached.

**Examples in this workspace:** `notion-knowledge-capture`, `notion-meeting-intelligence`, `notion-research-documentation`, `notion-spec-to-implementation`, `codex-openai-docs`

---

## Pattern 3 — With Examples

**Structure:**

```
skill-name/
├── SKILL.md
├── reference/
│   └── overview.md
└── examples/
    ├── example-1.md
    └── example-2.md
```

**When to use:** Skills that teach a behavior or process — examples show the skill in action across different scenarios.

**When NOT to use:** If the examples are executable code (use Pattern 4 instead).

**Rules:**

- SKILL.md ≤ 500 lines
- `examples/` contains annotated scenario walkthroughs, not runnable scripts
- Examples are illustrative, not testable
- Use `## Examples` section in SKILL.md with a table mapping scenarios to example files

**Examples in this workspace:** All 4 Notion skills have `examples/` directories

---

## Pattern 4 — Full Suites / Complex Scripts / Plugin Bundle / Plugin SDK

**Structure:**

````markdown
## Pattern 4 — Full Suites / Complex Scripts / Plugin Bundle

**Structure:**
```text
plugin-or-skill-name/
├── plugin.json              # Optional manifest (required when packaged as a deployable/universal plugin)
├── SKILL.md                 # Required: Agent workflow, triggers & parameter discovery
├── README.md                # Optional: Human setup guide & CLI reference
├── requirements.txt         # Optional: Isolated dependency footprint
├── core.py                  # Required (for SDKs): Pure Logic, returning data structures
├── cli.py                   # Required (for SDKs): Local CLI Wrapper (argparse, interactive wizards)
├── run_batch.py             # Optional: Utility CLI Scripts for bulk processing
├── references/              # Optional: Deep documentation & API specifications
├── examples/                # Optional: Scenario walkthroughs
├── assets/                  # Optional: Templates, icons, boilerplate
├── run_logs/                # Optional (Required for Scrapers): User run parameter logs & audit history
│   └── runs.csv             # Structured history of user inputs, targets, and config parameters
└── Outputs/                 # Optional: Local isolated output storage (categorized by type)
    ├── <category_1>/
    └── <category_2>/
```

**When to use:**

- Complex skills that ship executable code (Python, Bash, etc.) for deterministic execution without LLM token hallucination.
- Standalone plugin bundles that need isolated dependencies (`requirements.txt`), client tool configs (`.mcp.json`), or automated data output caches.
- Multi-tool suites combining runnable scripts, reference documentation, and template assets.

**Hybrid Composition (Pattern 4 Flexibility):**
Pattern 4 is modular and composite—it does not require every optional folder. It dynamically adopts sub-patterns as needed:

- **Minimal Plugin (Pattern 4 + Pattern 1)**: `plugin.json` + `SKILL.md` + standalone scripts + `requirements.txt` + `Outputs/` folder.
- **Plugin with References (Pattern 4 + Pattern 2)**: Adds `references/` for lazy-loaded complex API specs.
- **Plugin with Examples (Pattern 4 + Pattern 3)**: Adds `examples/` for teaching multi-scenario workflows.
- **Full Suite**: Ships scripts, `references/`, `examples/`, `assets/`, `requirements.txt`, and manifests.

**Plugin SDK Best Practices (Default for Python Scripts):**

- **SDK Separation**: Any plugin involving Python scripts MUST follow the SDK approach, cleanly separating `core.py` (pure logic returning dictionaries/dataclasses, NO `print()` or `sys.exit()`) from `cli.py` (the terminal wrapper).
- **Outputs Folder Structure**: The `<data_folder>` is standardized as `Outputs/`. All generated data must remain isolated inside this directory. If the plugin has different types of outputs, they MUST be categorized into subfolders (e.g., `Outputs/live_outputs/`, `Outputs/videos/`). Folders should use snake_case.
- **Run Logs Folder Structure**: For scraping or configurable plugins, `run_logs/` records user parameter inputs (`runs.csv`) prior to run execution, recording selected catalogs, filters, targets, and modes for auditability and intelligent re-run optimization.
- **Dependencies & Docs**: Plugins should maintain their own `requirements.txt` and `README.md`. Root projects that consume the plugin will link to these rather than duplicating them.
````

**When to use:**

- Complex skills that ship executable code (Python, Bash, etc.) for deterministic execution without LLM token hallucination.
- Standalone plugin bundles that need isolated dependencies (
  equirements.txt), client tool configs (.mcp.json), or automated data output caches.
- Multi-tool suites combining runnable scripts, reference documentation, and template assets.

**Hybrid Composition (Pattern 4 Flexibility):**
Pattern 4 is modular and composite—it does not require every optional folder. It dynamically adopts sub-patterns as needed:

- **Minimal Plugin (Pattern 4 + Pattern 1)**: plugin.json + SKILL.md + standalone script (extract.py) +
  equirements.txt + data folder.
- **Plugin with References (Pattern 4 + Pattern 2)**: Adds
  eferences/ for lazy-loaded complex API specs.
- **Plugin with Examples (Pattern 4 + Pattern 3)**: Adds examples/ for teaching multi-scenario workflows.
- **Full Suite**: Ships scripts/,
  eferences/, examples/, ssets/,
  equirements.txt, and manifests.

**MCP Clarification (Server vs. Client):**

- **.mcp.json / mcp_config.json inside a plugin**: Declares **MCP Client** connections (external tool servers that this specific plugin needs to consume).
- **server.py (FastMCP Gateway)**: Turns the codebase into an **MCP Server** (exposing plugin functions as tools to outside agents).

**Rules & Best Practices:**

- SKILL.md ≤ 500 lines; heavy code stays in executable scripts, deep docs in
  eferences/.
- plugin.json (if present) must use valid semver (1.0.0), kebab-case name matching folder, and zero [TODO: ...] placeholders.
- Scripts must be self-contained and resolve paths relative to their own directory (Path(__file__).parent or $SCRIPT_DIR)—never hardcode absolute machine paths.
- All generated output data must remain isolated inside the plugin's own output directory.

**Examples in this workspace:** youtube-transcript-extractor, codex-playwright (scripts/playwright_cli.sh), codex-imagegen (scripts/remove_chroma_key.py)

---

## Pattern 5 — Hook-Based

**Structure:**

```
skill-name/
├── skill-rules.json
└── hooks/
    ├── before-edit.ts
    └── after-edit.ts
```

**When to use:** Skills that integrate with a specific agent's hook system (e.g., Claude Code's skill hook mechanism). These skills react to editor events rather than following a trigger→workflow pattern.

**When NOT to use:** For portable skills that must work across multiple AI tools. This pattern is tool-specific by nature.

**Rules:**

- `skill-rules.json` declares hook triggers, conditions, and priority
- Hooks are TypeScript files that receive event context and return instructions
- Hook-based skills have no SKILL.md workflow in the traditional sense
- Document hook event types and payload shape in `reference/hook-api.md`

**Important:** Hook-based skills are **not portable**. Only use this pattern when targeting a specific agent that supports the hook interface. For cross-tool skills, use Pattern 1–4.

**Examples in this workspace:** `skill-developer` (Claude Code hook system — merged and stripped into Pattern 2)

---

## Progressive Disclosure Summary


| Pattern           | SKILL.md | reference/ | examples/ | scripts/ | assets/ | hooks/ |
| ------------------- | ---------- | ------------ | ----------- | ---------- | --------- | -------- |
| 1 Minimal         | ✓       | —         | —        | —       | —      | —     |
| 2 With-references | ✓       | ✓         | —        | —       | —      | —     |
| 3 With-examples   | ✓       | ✓         | ✓        | —       | —      | —     |
| 4 Full-suite      | ✓       | ✓         | ✓        | ✓       | ✓      | —     |
| 5 Hook-based      | —       | ✓         | —        | —       | —      | ✓     |

---

## Choosing a Pattern

```
Does the skill need to react to editor events (hook system)?
├── YES → Pattern 5 (tool-specific, not portable)
└── NO
    ├── Is it single-purpose and < 200 lines total?
    │   ├── YES → Pattern 1 (minimal)
    │   └── NO
    ├── Does it need runnable scripts or reusable assets?
    │   ├── YES → Pattern 4 (full-suite)
    │   └── NO
    │       ├── Does it benefit from annotated examples?
    │       │   ├── YES → Pattern 3 (with-examples)
    │       │   └── NO → Pattern 2 (with-references)
```

---

## SKILL.md Naming & Metadata Rules

Regardless of pattern, every SKILL.md must include:

```markdown
# Skill Name

> One-line description of what this skill does (gerund form, ≤ 64 chars)

## Triggers
Conditions that activate this skill.

## Workflow
Step-by-step instructions the agent follows.

## Reference map   (Pattern 2+ only)
Links to reference files and when to read each.

## Examples       (Pattern 3+ only)
Table of scenarios mapped to example files.
```

## Folder Naming

- Folder name = skill name = lowercase, hyphens, gerund form
- Max 64 characters total (including hyphens)
- Examples: `notion-knowledge-capture`, `skill-creator`, `codex-playwright`

## Changelog Discipline

Every skill change — new, updated, removed — must be logged in the workspace `.readme/changelog.readme.md` with:

- Date (ISO 8601)
- Skill name
- What changed
- Source of the change
