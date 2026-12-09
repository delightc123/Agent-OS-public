# Skill Naming Conventions

## Rules (enforced by quick_validate.py)

| Rule | Example |
|------|---------|
| Lowercase only | `pdf-editor`, not `PDF-Editor` |
| Hyphens, no spaces or underscores | `skill-creator`, not `skill_creator` |
| Gerund form preferred (verb + -ing) | `processing-pdfs`, `building-docs` |
| Max 64 characters total | — |
| Folder name = skill name | `skill-name/` |

## Valid Examples

```
notion-knowledge-capture
codex-playwright
skill-creator
skill-finder
skill-updater
skill-installer
processing-pdfs
building-docs
writing-prose
```

## Invalid Examples

| Attempted name | Why invalid |
|---------------|-------------|
| `PDFEditor` | uppercase |
| `pdf_editor` | underscore |
| `pdf editor` | space |
| `creating-a-skill-that-does-x-y-and-z` | exceeds 64 chars |
| `skill` | too generic, no gerund |

## Namespace Prefixes

Use a tool prefix when the skill is tool-specific and the name alone would be ambiguous:

```
gh-address-comments    (GitHub-specific)
linear-address-issue   (Linear-specific)
codex-playwright       (Codex-specific variant of generic playwright idea)
```

Do NOT use a namespace prefix for generic skills that work across tools.

## Case Normalization

When a user provides a name with spaces, title case, or underscores:

1. Convert to hyphenated-lowercase: `"Plan Mode" → plan-mode`
2. Apply gerund form if applicable: `"Create skill"` → `creating-skill`
3. Truncate to 64 chars if needed

## Naming Edge Cases

**Acronyms**: Keep them lowercase in the skill name. `openai-docs`, not `openai-docs`.

**Numbers**: Allowed but avoid starting with a number. `v8-migration` is fine; `8-ball` is not.

**Verbs vs Gerunds**: If the skill is about doing something ongoing, gerund. If it's about a specific thing being manipulated, noun may be clearer.

| Use-case | Recommended name |
|----------|-----------------|
| Capturing knowledge to Notion | `notion-knowledge-capture` (gerund) |
| Migrating from v7 to v8 | `v8-migration` (noun + noun) |
| Working with PDF files | `pdf-operations` (noun + noun) |
| Creating skills | `skill-creator` (noun + noun) |