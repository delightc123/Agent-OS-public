---
title: "Skill Discovery & Subagent Orchestration Rules"
description: "Governs autonomous skill discovery, subagent coordination, skill locking, and multi-agent workflow routing across the BWA (Building With AI) engineering ecosystem."
date: "2026-12-08"
category: "guide"
status: "draft"
tags: ["agents", "workspace", "governance"]
author: "Agent OS maintainers"
---

# Skill Discovery & Subagent Orchestration Rules

> **Scope**: Governs autonomous skill discovery, subagent coordination, skill locking, and multi-agent workflow routing across the BWA (Building With AI) engineering ecosystem.

---

## 1. Domain Invariants (Hard Constraints)

1. **Mandatory Discovery Before Execution**: Never guess workflows, library APIs, or domain architectures. For any non-trivial task, you MUST first discover and lock in the relevant skills and plugins.
2. **Authoritative Ecosystem Source**:
   - Skills & Plugins root: `<agent-os-workspace>/.skills/`.
   - Machine index: `.skills/skills_and_plugins_index.json`.
   - Subagents fleet: `<agent-os-workspace>/.agents/agents/`.
   - Subagent machine index: `<agent-os-workspace>/.agents/agents_index.json`.
3. **Mandatory Pre-Read Mandate**: Never execute code or recommend patterns from memory alone. You MUST read the target `SKILL.md` before applying its guidelines.
4. **Multi-Domain Composition**: Complex fullstack tasks rarely belong to a single domain. Combine relevant skills (e.g., `design-system-architecture` + `frontend-patterns` + `supabase`) to create cohesive implementations.
5. **Subagent Role Boundaries**: Multi-agent workflows are coordinated through `Alexander Reed` (`.agents/Agent-Orchestrator.md`). Always respect domain boundaries and handoff contracts among the 28 specialist personas in `.agents/agents/`.
6. **Mandatory Document Authoring Standard**: Anytime you write a plan, audit, report, RFC, or internal markdown document, you MUST follow the [`doc-writing`](../../../.skills/skills/doc-writing/SKILL.md) skill with YAML frontmatter, visual representations, and Notion-tier layout (**README Exemption**: NEVER add YAML frontmatter to `README.md` or `.readme/*.readme.md`; follow `readme-system-architecture` instead).
7. **Autonomous Browser Automation & Search Standard**: For UI/UX visual verification, landing page validation, web search, and permitted web extraction and crawling, always utilize the [`browser-use`](../../../.skills/plugins/browser-use/SKILL.md) skill.

---

## 2. Approved Discovery Workflows

### Step-by-Step Skill Discovery Protocol
```text
User Request
     │
     ▼
1. Extract Domain Keywords (e.g., 'auth', 'supabase', 'design-system', 'audit', 'plan')
     │
     ▼
2. Locate Matching Package in:
   • Pure Skills:   .skills/skills/<skill-name>/SKILL.md
   • Tool Plugins:  .skills/plugins/<plugin-name>/SKILL.md
   • Fast Lookup:   .skills/skills_and_plugins_index.json
     │
     ▼
3. Inspect SKILL.md with a file-reading tool (Read sections 1 & 2 for invariants and patterns)
     │
     ▼
4. Check Subagent Fleet in .agents/agents/ if delegation or specialized perspective is required
     │
     ▼
5. Lock In Required Skills & Execute with Surgical Precision
```

### Approved Discovery Commands & Scripts
```bash
# Search machine index for keywords
python -c "import json; data=json.load(open('.skills/skills_and_plugins_index.json')); print([s['name'] for s in data['skills'] + data['plugins'] if 'supabase' in s['name'] or 'supabase' in s.get('description','')])"

# Search subagent index
python -c "import json; data=json.load(open('.agents/agents_index.json')); print([a['name'] for a in data.get('agents',[])])"
```

---

## 3. Subagent Fleet Routing

Consult [`.agents/Agent-Orchestrator.md`](../../../.agents/Agent-Orchestrator.md) and dispatch to domain specialists in [`.agents/agents/`](../../../.agents/agents):

| Department | Key Personas | Primary Focus |
| :--- | :--- | :--- |
| **Product Strategy** | `Product_Manager`, `SaaS_Architect`, `Sprint_priotizer`, `Meta` | PRDs, feature breakdown, platform topology |
| **Engineering & Cloud** | `Backend`, `Database_Architect`, `Infra_Cloud_Architect`, `Security_Engineer`, `Billing_Payments_Agent` | API endpoints, Postgres schemas, Supabase, Stripe, deployment |
| **Frontend Development** | `Frontend`, `Mobile_App_Architect`, `Performance_Engineer` | Next.js, Flutter, Core Web Vitals, SSR/RSC |
| **UI-UX Design** | `Design_System_Architect`, `UI`, `UX`, `Cinematic_Motion_Director`, `Accessibility_Engineer`, `3D_Experience_Engineer`, `Whimsy_Injector` | Design systems, WCAG, micro-interactions, Three.js |
| **AI & Machine Learning** | `AI_Product_Engineer`, `LLM_Integration_Engineer`, `ML_Pipeline_Engineer` | AI features, LLM orchestration, model ops |
| **Analytics & Growth** | `Analytics_Engineer`, `Growth_Engineer` | Funnels, telemetry, conversion loops |
| **QA & Reliability** | `QA_Automation_Engineer`, `Error_Observability_Agent` | E2E testing, error monitoring, incident triage |

---

## 4. Pre-Execution Checklist

Before executing any non-trivial coding or architectural task:
- [ ] Analyzed the user request for domain keywords
- [ ] Searched `.skills/` and identified applicable skills
- [ ] Read the relevant `SKILL.md` files with a file-reading tool
- [ ] Verified subagent availability in `.agents/agents/`
- [ ] Verified applicable domain rules in `.rules/`
- [ ] Ready to apply skill and agent guidance with surgical change hygiene
