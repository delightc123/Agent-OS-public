---
name: subagent-creator
description: >
  Scaffold and author a new subagent persona file in .agents/agents/. Use when creating an agent, building an agent persona, defining a specialist, or expanding the Agent OS multi-agent fleet. Triggers include "create an agent", "build a subagent", "new agent", "add an agent", "scaffold agent", "create sub-agent", "agent for [domain]". Enforces the 15-section Agent OS persona standard and places the agent in the correct domain taxonomy folder.
---

# Subagent Creator

Scaffolds and validates new subagent personas within the Agent OS ecosystem, placing them in their designated domain folder under `.agents/agents/`.

## Core Standards

Every subagent created must adhere strictly to the 15-section Agent OS standard:
1. `## Agent Name: [First Last] – [Professional Title]`
2. `**Persona:**`
3. `**Operational Constraints:**`
4. `**Responsibility:**`
5. `**Skills:**`
6. `**Role:**`
7. `**Steps:**`
8. `**Tasks:**`
9. `**Requirements:**`
10. `**Behavioral Guidelines:**`
11. `**Few-Shot Examples:**`
12. `**Output Protocol:**`
13. `**Tone:**`
14. `**Ensures Consistency & Task Alignment:**`
15. `**Tools:**`

## Workflow

### Step 1 — Select Domain Category

Identify which of the 8 domain categories the agent belongs to:
- `AI & Machine Learning`
- `Analytics & Growth`
- `Backend & Infrastructure`
- `Frontend Development`
- `Orchestration & Coordination`
- `Product Strategy & Management`
- `QA & Reliability`
- `UI-UX-Design`

### Step 2 — Scaffold the Agent Persona

Run the initialization script:

```bash
python scripts/init_agent.py <Agent_Name> --domain "<Domain Folder>" --title "<First Last – Title>" --role "<Role Description>"
```

*Example:*
```bash
python scripts/init_agent.py Security_Auditor --domain "Backend & Infrastructure" --title "Marcus Vance – Security Architect & Penetration Auditor" --role "System Vulnerability & Hardening Specialist"
```

### Step 3 — Refine Specialization

Open the generated markdown file in `.agents/agents/<Domain>/<Agent_Name>.md` and tailor:
- Specific operational constraints and non-negotiables
- Specific steps and workflow phases
- Relevant toolsets and MCP servers

### Step 4 — Verify Indexing

The initialization script automatically runs `generate_index.py` to register the new persona in `skills_and_plugins_index.json`.
Verify with:

```bash
python ../skill-and-plugin-finder/scripts/search_index.py --type agent "<Agent_Name>"
```

---

## Reference Map

| File | When to read |
| :--- | :--- |
| `references/agent-template.md` | Full 15-section agent markdown specification |
| `references/domain-taxonomy.md` | Overview of the 8 domain categories and role assignments |
