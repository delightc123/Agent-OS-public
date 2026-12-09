# Source Handlers

Per-source strategies for fetching, merging, and validating skill updates.

---

## GitHub

### Fetch Strategy

```bash
# Shallow clone to minimize download
git clone --depth=1 --branch <branch> https://github.com/user/repo.git /tmp/skill-src

# If the skill is in a subdirectory
SKILL_SUBDIR=$(find /tmp/skill-src -name "SKILL.md" -not -path "*/node_modules/*" | head -1 | xargs dirname)
cp -r "$SKILL_SUBDIR"/* .skills/skills/<skill-name>/
```

### Merge Strategy

- **Full replace**: If the remote version is a clean upgrade, replace the local copy entirely
- **Selective merge**: If local customizations exist (custom scripts, assets), compare file-by-file and preserve local-only files
- **Conflict detection**: Any file that exists locally but not in the remote is preserved; any file in the remote overwrites local

### Validation

```bash
scripts/quick_validate.py .skills/skills/<skill-name>/
git -C /tmp/skill-src log --oneline -3  # Note the commit hash for CHANGELOG
```

---

## URL (Raw File or Archive)

### Fetch Strategy

```bash
# Detect content type from URL extension
curl -Ls https://example.com/skill.tar.gz -o /tmp/skill.tar.gz
file /tmp/skill.tar.gz

# Extract based on type
tar -xzf /tmp/skill.tar.gz -C /tmp/skill-extracted/
# or
unzip -q /tmp/skill.tar.gz -d /tmp/skill-extracted/
```

### Merge Strategy

Same as GitHub. Extract to temp, compare, merge.

### Validation

Check that SKILL.md is present and frontmatter is valid after extraction.

---

## Local .system / codex-* Folders

### Fetch Strategy

```bash
# .system/ is workspace-local
cp -r .system/<skill-name>/. .skills/skills/<skill-name>/

# codex-* prefixed skills from .skills/skills/
cp -r .skills/skills/codex-<skill-name>/. .skills/skills/<skill-name>/
```

### Merge Strategy

**Always de-Codex first**, then merge. The local destination already has a history; apply the incoming files as updates.

### Validation

Grep for remaining Codex references after copy:
```bash
grep -ri "codex mcp add\|CODEX_HOME\|codex --enable" .skills/skills/<skill-name>/
```

---

## Cloud Storage (S3 / GCS / Azure)

### Fetch Strategy

```bash
# rclone (works with S3, GCS, Azure, and many others)
rclone copy remote:bucket/skills/<skill-name> /tmp/skill-cloud/
cp -r /tmp/skill-cloud/* .skills/skills/<skill-name>/
```

### Merge Strategy

Same as GitHub — compare file-by-file, preserve local-only files.

### Validation

Run quick_validate.py after copying.

---

## Kimi

### Fetch Strategy

Kimi skills may be exported as `.skill` bundles (zip archives). Use Kimi's export API or download link, then:

```bash
unzip -q /path/to/downloaded.skill -d /tmp/kimi-skill/
cp -r /tmp/kimi-skill/* .skills/skills/<skill-name>/
```

### Merge Strategy

Kimi's structure maps to the standard pattern (SKILL.md at root). Direct copy usually works.

### Validation

Watch for Kimi-specific references (Kimi's MCP config, Kimi-specific prompts) and replace with generic equivalents.

---

## General Merge Rule

When in doubt about a file:
- **Local only, not in source**: Keep it (preserve customizations)
- **In source, not local**: Add it (new improvement)
- **In both**: Ask the user if they want to keep local or accept the source version