---
name: subagent-finder
description: >
  Discover and match existing subagent personas in .agents/agents/. Use when routing tasks, deciding which specialist agent to invoke, finding personas by capability, or checking if an agent already exists. Triggers include "which agent handles", "find agent for", "who is the frontend agent", "find subagent", "list agents for domain", "agent finder".
---

# Subagent Finder

Discovers and routes to specialized subagent personas across the 8 domain categories in `.agents/agents/`.

## When to Use

- "Which agent handles Next.js App Router and atomic design?" $\rightarrow$ `Frontend.md`
- "Find the agent for database schemas and migrations" $\rightarrow$ `Database_Architect.md`
- "Who handles Stripe and checkout webhooks?" $\rightarrow$ `Billing_Payments_Agent.md`
- "Show me all QA agents" $\rightarrow$ `QA_Automation_Engineer.md`, `Error_Observability_Agent.md`

## CLI Query

```bash
# Query by role, technology, or keywords
python scripts/find_agent.py "payments"
python scripts/find_agent.py "accessibility"
python scripts/find_agent.py "database"

# Filter by domain category
python scripts/find_agent.py "engineer" --domain "Backend & Infrastructure"
```

## Agent Domain Map

| Domain | Key Specialists |
| :--- | :--- |
| **`Frontend Development`** | `Frontend`, `Mobile_App_Architect`, `Performance_Engineer` |
| **`Backend & Infrastructure`** | `Backend`, `Database_Architect`, `Billing_Payments_Agent`, `Security_Engineer` |
| **`UI-UX-Design`** | `UI`, `UX`, `Design_System_Architect`, `Motion_Director`, `Whimsy_Injector` |
| **`AI & Machine Learning`** | `LLM_Integration_Engineer`, `ML_Pipeline_Engineer`, `AI_Product_Engineer` |
| **`QA & Reliability`** | `QA_Automation_Engineer`, `Error_Observability_Agent` |
| **`Product Strategy`** | `Product_Manager`, `SaaS_Architect`, `Sprint_priotizer` |
