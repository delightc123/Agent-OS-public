---
title: "PPA Framework & CLI SDK Rules"
description: "Governs modifications, extensions, and additions to the Plugin Project Architecture (`.framework/PPA/`) in `Agents-OS`."
date: "2026-12-08"
category: "guide"
status: "draft"
tags: ["agents", "workspace", "governance"]
author: "Agent OS maintainers"
---

# PPA Framework & CLI SDK Rules

> **Scope**: Governs modifications, extensions, and additions to the Plugin Project Architecture (`.framework/PPA/`) in `Agents-OS`.

---

Open these rules when editing the PPA framework distributed in the Agent OS source repository. Run the examples from that repository root.

## 1. Domain Invariants (Hard Constraints)

1. **Mandatory Entry Point Protocol**: Any agent or developer updating, creating, moving, or deleting documents in `.framework/PPA/` MUST inspect `.framework/PPA/agent.md` first.
2. **Hub-and-Spoke Concept**: The framework architecture strictly branches from `plugin_project_architecture.md` (the Root) into Hub concerns (CLI/TUI, agentic extensions, batch engines, deployment) and Spoke concerns (`plugins/<name>/` SDK).
3. **Mandatory Navigation Block**: Every document in `.framework/PPA/` must start with the standard blockquote navigation block directly after its title/intro:
   - `> **PPA Framework**: <layer> — <one-line role>`
   - `> **Upstream (Root)**: [plugin_project_architecture.md](plugin_project_architecture.md)`
   - `> **Related**: <sibling links>`
4. **Relative Links Only**: Links between framework documents must use clean, relative Markdown links (e.g. `[doc.md](doc.md)`). Never use absolute `file:///` paths or stale paths.
5. **Bidirectional Link Invariant**: If document A references document B, then B must reference document A. One-directional links break the tree.
6. **Synchronized Tree Map**: The tree map in `.framework/PPA/agent.md` (Section 1) and in `plugin_project_architecture.md` (Framework Document Map) must match at all times. Update both or neither.

---

## 2. Approved Implementation Patterns

### Standard Navigation Header Block
```markdown
# CLI Architecture Specification

> **PPA Framework**: Hub — Universal CLI/TUI standard (visual, autocomplete, packaging)
> **Upstream (Root)**: [plugin_project_architecture.md](plugin_project_architecture.md)
> **Related**: [agentic_cli_architecture.md](agentic_cli_architecture.md), [deployment_architecture.md](deployment_architecture.md)
> **Framework Map & Maintenance Protocol**: [agent.md](agent.md)
```

### Relative Link Integrity Check Command
```powershell
Select-String -Path ".framework/PPA/*.md" -Pattern '\]\(([^)#]+\.md)\)' | ForEach-Object {
  $dir = Split-Path $_.Path; $target = $_.Matches[0].Groups[1].Value
  if ($target -notmatch '^https?://' -and -not (Test-Path (Join-Path $dir $target))) { "BROKEN: $($_.Path) -> $target" }
}
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| Absolute paths in `.framework/PPA/*.md` | Breaks repository portability | Use relative Markdown links |
| Unregistered framework documents | Leaves orphan files disconnected from the tree | Add to `agent.md` registry and root map |
| Duplicating specifications across files | Causes specification drift | Link to canonical document |

---

## 4. Verification Checklist

- [ ] Was `.framework/PPA/agent.md` read before editing?
- [ ] Does every document have the mandatory blockquote navigation header?
- [ ] Do all relative links resolve cleanly without 404s?
- [ ] Is the framework tree map synchronized between `agent.md` and `plugin_project_architecture.md`?
