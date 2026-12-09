---
title: "Reusable Agent Systems Catalog Rules"
description: "Governs the creation, maintenance, modularity, and cross-tool export of reusable agent systems cataloged in `.agents.md/`."
date: "2026-12-08"
category: "guide"
status: "draft"
tags: ["agents", "workspace", "governance"]
author: "Agent OS maintainers"
---

# Reusable Agent Systems Catalog Rules

> **Scope**: Governs the creation, maintenance, modularity, and cross-tool export of reusable agent systems cataloged in `.agents.md/`.

---

## 1. Domain Invariants (Hard Constraints)

1. **Portable Domain Isolation**: Reusable agent systems live under `.agents.md/<System-Name>/`. Each system represents an independent, project-agnostic operational persona or engineering standard (e.g., `BWA (Coding)` for fullstack web apps, `Mobile-App-Dev` for React Native/Flutter, `Data-Scraping` for batch engines).
2. **Standard System Encapsulation**: Every system in `.agents.md/<System-Name>/` MUST contain:
   - `AGENTS.md`: The system entry point and core rules router.
   - `.rules/`: (Optional/Recommended) The domain rule clusters for that specific engineering discipline.
   - `README.md`: Explaining when, why, and how to apply this system to an external codebase.
3. **Zero Cross-Contamination**: A reusable agent system must never contain hardcoded project-specific state, credentials, or ephemeral paths. It must remain strictly portable.
4. **Cross-Tool Interoperability**: Rule systems in `.agents.md/` must be structured so they can be symlinked, copied, or referenced by:
   - Antigravity / Gemini CLI (`AGENTS.md`)
   - Claude Code / OpenClaude (`CLAUDE.md` or `Agents.md`)
   - Codex / Cursor (`.cursorrules` or `AGENTS.md`)
   - ZCode Studio (`settings.json` project binding)
5. **No Monolithic Rule Files**: Reusable agent systems exceeding 150 lines MUST follow the `agent-system-architecture` skill by splitting into `.rules/` domain clusters.

---

## 2. Approved Implementation Patterns

### Reusable System Directory Structure
```text
.agents.md/
├── BWA (Coding)/
│   ├── AGENTS.md                  # Web application engineering rules router
│   ├── README.md                  # Usage guide for new web projects
│   └── .rules/                    # Domain rule clusters
│       ├── core-orchestration.rules.md
│       ├── frontend-architecture.rules.md
│       ├── backend-supabase.rules.md
│       ├── data-fetching-realtime.rules.md
│       ├── security-threat-mitigation.rules.md
│       └── workspace-engineering.rules.md
└── [Next-System]/
    ├── AGENTS.md
    └── README.md
```

### Applying an Agent System to a Target Codebase
```bash
# Sibling project links to the central reusable agent system
# In target project AGENTS.md:
Read and apply "<agent-os-workspace>/.agents.md/BWA (Coding)/AGENTS.md".
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| Overwriting root `AGENTS.md` with domain rules | Confuses Agents-OS identity with child project rules | Keep root `AGENTS.md` dedicated to Agents-OS; put domain systems in `.agents.md/` |
| Hardcoding local project paths in reusable systems | Breaks portability to other projects/machines | Use relative or standard placeholder paths |
| Unstructured rule dumps without `.rules/` | Causes LLM attention drift | Partition systems > 150 lines into `.rules/` |

---

## 4. Verification Checklist

- [ ] Does `.agents.md/<System-Name>/` have a valid `AGENTS.md`?
- [ ] Are all domain rules in `.rules/` verified and self-contained?
- [ ] Is `README.md` present explaining the system's purpose and usage?
- [ ] Does it maintain tool-agnostic syntax without vendor lock-in?
