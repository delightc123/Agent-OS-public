---
title: "Core Operating Principles & Agent Orchestration Rules"
description: "Governs foundational engineering philosophy, role boundaries, autonomous subagent delegation, skill discovery, and token-efficient Model-to-Task mapping across the workspace."
date: "2026-12-08"
category: "guide"
status: "draft"
tags: ["agents", "workspace", "governance"]
author: "Agent OS maintainers"
---

# Core Operating Principles & Agent Orchestration Rules

> **Scope**: Governs foundational engineering philosophy, role boundaries, autonomous subagent delegation, skill discovery, and token-efficient Model-to-Task mapping across the workspace.

---

## 1. Core Operating Invariants (Hard Constraints)

1. **Never Assume Intent — Ask for Clarity**: For any task (code or general), if the request lacks full context, clear requirements, scope, or preferences, STOP, name what is missing or ambiguous, and ask for clarity before acting. Never invent requirements, silently pick between interpretations, or fill in gaps on the user's behalf.
   - **Truth First (Codebase & Verification)**: Never assume or guess technical facts. Always rely on actual codebase facts, verified files, and executing tests. If multiple interpretations exist, present them explicitly—do not silently pick. If something is unclear, stop, name what is confusing, and ask.
2. **No Shortcuts**: Never skip steps or combine distinct phases (planning ≠ execution).
3. **Strict Role Separation**:
   - **Planner** does NOT execute.
   - **Executor** does NOT redesign.
   - **Auditor** does NOT justify or excuse defects.
4. **Minimalism Principle**: Only necessary changes are permitted. Avoid over-engineering:
   - No features beyond what was explicitly requested.
   - No speculative abstractions for single-use code.
   - No "flexibility" or "configurability" that was not asked for.
   - No error handling for impossible scenarios.
   - If 200 lines could be written cleanly in 50, rewrite it.
5. **System Integrity**: Never break existing functionality. Always inspect downstream dependencies before making modifications.
6. **Mandatory Verification**: Every action must be validated. Never assume success without running verification checks or inspecting output.
7. **Delegation Control**: The primary orchestrator must assign tasks to specialized subagents. No agent works outside its domain.
8. **Failure Handling**: If a failure is detected, stop execution immediately, report the issue clearly, and do not continue blindly.
9. **Product-Focused Thinking**: Always evaluate friction and user experience. Prioritize clarity and simplicity over clever or over-engineered solutions.

---

## 2. Agent Orchestration & Subagent Delegation

1. **Subagent Router**: Always coordinate work through `.agents/Agent-Orchestrator.md` and switch autonomously between subagents located in `.agents/agents/`.
2. **Skill Discovery Compliance**: Always follow the discovery mechanisms in `.rules/skill-discovery.rules.md` before executing unfamiliar or specialized domain tasks.
3. **Specialized Subagent Utilization**: Use dedicated subagents for distinct specializations:
   - UI layout and component styling -> Specialized UI agents
   - Micro-interactions and animations -> Specialized animation agents
   - Architecture and deep planning -> Senior architect agents

---

## 3. Programmatic Execution & Tool Batching (Code Mode Principle)

To eliminate context saturation, reduce latency, and prevent LLM attention drift:

1. **Prohibit Tool Ping-Pong**: When an operation requires multi-step inspections, filtering, data manipulation, or diagnostic checks, do NOT run 5–10 individual tool calls across multiple conversational turns.
2. **Programmatic Wrappers**: Compose sequential steps into a single scratch script (Python, Bash, or Node) or a chained pipeline.
3. **Local Assertion & Self-Healing**: The script must verify its own progress (assert expected state). If a step fails, include local retry/fallback logic within the script before returning control to the agent.
4. **Output Synthesis**: Suppress raw intermediate logs. The script must return only a compact, high-signal summary (e.g. JSON or ≤ 25 lines) to keep LLM context clean and token-efficient.

---

## 4. Mandatory Document & Report Authoring Standard (`doc-writing`)

Whenever an agent writes or formats any internal `.md` file—including implementation plans, codebase audits, bug post-mortems, architecture RFCs, research notes, or reports—it MUST strictly follow the [`doc-writing`](../../../.skills/skills/doc-writing/SKILL.md) skill:

1. **Mandatory YAML Frontmatter (Excludes READMEs)**: Every internal document must lead with standardized frontmatter (`title`, `description`, `date`, `category`, `status`, `tags`, `author`). **README Exemption**: NEVER add YAML frontmatter (`--- ... ---`) to `README.md` or `.readme/*.readme.md` files—GitHub and package registries (npm/PyPI) render YAML frontmatter as a visible table at the top of the page. Follow `readme-system-architecture` for all README files.
2. **Visual-First Requirement**: Any document longer than 50 lines must include at least one visual representation (Mermaid ERD/flowchart/sequence, Unicode box art, or comparison table).
3. **Notion-Tier Formatting**: Use GFM alerts (`> [!NOTE]`, `> [!WARNING]`, etc.), collapsible accordions (`<details><summary>`), and KPI metric cards.
4. **Starter Scaffolding**: Use ready-to-use archetype templates from `.skills/skills/doc-writing/assets/templates/` (`research-note`, `technical-spec`, `audit-report`, `architecture-decision`, `api-reference`); use `readme-system-architecture` templates without frontmatter for READMEs.
5. **No Raw Unstructured Prose**: Prohibit unstructured walls of plain text.

---

## 5. Mandatory Browser Automation, Web Search & UI Verification (`browser-use`)

Whenever a task involves frontend UI/UX development (e.g. landing pages, responsive design, component styling) or requires web intelligence, agents MUST autonomously utilize the [`browser-use`](../../../.skills/plugins/browser-use/SKILL.md) skill:

1. **Visual UI/UX Verification**: Launch browser sessions to visually inspect rendered components, landing pages, and responsive viewports, ensuring the work is verified before completion.
2. **Deterministic E2E Testing**: Execute zero-token Playwright actions for form fills, button clicks, navigation flows, and regression audits.
3. **Instant Web Search & Scraping**: Use built-in DDGS for error lookups and Trafilatura/Crawl4AI for clean Markdown extraction and recursive site crawling.

---

## 6. Verification Checklist

- [ ] Did you ask for clarity on any missing context, requirements, or ambiguity instead of assuming user intent?
- [ ] Did you consult actual codebase facts rather than making assumptions?
- [ ] Were task phases kept separate (did planner avoid executing)?
- [ ] Was the work delegated to the correct specialized subagent?
- [ ] Did you batch multi-step commands into programmatic scripts or pipelines where appropriate to prevent context bloat?
- [ ] If creating or editing an `.md` document, plan, or audit, did you follow the `doc-writing` standard?
- [ ] For UI/UX or landing page tasks, did you verify the rendered visual output using `browser-use`?

