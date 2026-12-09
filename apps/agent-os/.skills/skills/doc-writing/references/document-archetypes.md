# Document Archetypes & Structural Anatomies

An exhaustive guide to structural anatomies for engineering documents. Every document category follows a tailored, high-signal layout optimized for fast executive review and rigorous engineering evaluation.

---

## 1. Overview of Archetypes

| Category | Primary Objective | Typical Length | Mandatory Visual Elements |
| :--- | :--- | :---: | :--- |
| **`research`** | Evaluate technology, library, benchmark, or approach. | 50–200 lines | Benchmarks Table, Architecture Flowchart |
| **`spec`** | Define feature RFC, system architecture, API contracts. | 100–350 lines | ERD, Sequence Diagram, Rollout Timeline |
| **`adr`** | Record a permanent architectural decision and tradeoffs. | 40–120 lines | Options Comparison Matrix, State Diagram |
| **`audit`** | Assess security posture, code health, test gaps. | 80–250 lines | KPI Scorecard, Severity Matrix |
| **`guide`** | Onboard engineers, provide runbooks and operational steps.| 50–150 lines | ASCII Directory Tree, GFM Task Checklist |
| **`post-mortem`**| Dissect incident, root cause, timeline, remediation. | 60–180 lines | Incident Sequence / Timeline, Action Items |

---

## 2. Research Note Anatomy (`category: research`)

1. **YAML Frontmatter**: Standard metadata with `category: research`.
2. **H1 Title & Breadcrumbs**: `# 🔬 Research: [Topic]` with breadcrumbs.
3. **⚡ Executive Summary (TL;DR)**:
   - High-contrast verdict: `[🟢 Highly Recommended | 🟡 Viable with Caveats | 🔴 Strongly Deprecated]`.
   - Core finding in 2–3 sentences.
4. **🎯 Goals & Hypotheses**: Bulleted checklist of what was tested.
5. **🏛️ Topology / Concept Flow**: Flowchart (`flowchart LR`) showing before vs after or candidate architecture.
6. **📊 Quantitative Benchmarks**: High-density table with numeric metrics (p99 latency, throughput, memory).
7. **🔍 Deep Dive**: Strengths vs Gotchas (with `> [!WARNING]` callouts).
8. **💡 Recommendation & Next Steps**: Concrete numbered rollout stages.
9. **📚 References & Prior Art**: External documentation links.

---

## 3. Technical Specification Anatomy (`category: spec`)

1. **YAML Frontmatter**: Standard metadata with `category: spec`, `related_documents`.
2. **H1 Title & Breadcrumbs**: `# 🚀 RFC: [Feature Name]`.
3. **⚡ Executive Summary**: Background and problem statement.
4. **🗄️ Data Model & ERD**: Mandatory `erDiagram` showing schema changes, types, and foreign keys.
5. **🔄 Sequence Interaction Flow**: Mandatory `sequenceDiagram` showing client-gateway-service-database handshakes.
6. **🛡️ Security Boundaries & RLS**: Policies, auth tokens, input sanitization rules.
7. **🚀 Rollout & Migration Plan**: `timeline` or phased milestone checklist.
8. **🏁 Verification Checklist**: Automated tests, stress tests, and acceptance criteria.

---

## 4. Architecture Decision Record Anatomy (`category: adr`)

1. **YAML Frontmatter**: Standard metadata with `category: adr`.
2. **H1 Title & Breadcrumbs**: `# 🏛️ ADR: [Decision Title]`.
3. **⚡ Context & Problem Statement**: The exact constraint or challenge triggering the decision.
4. **⚖️ Options Evaluated**: Comprehensive Markdown table comparing Option 1, 2, and 3 with Pros, Cons, and Verdict.
5. **🎯 Decision & Rationale**: Highlighted `> [!IMPORTANT]` block detailing why the winning option was chosen.
6. **🔄 System Impact & State Changes**: `stateDiagram-v2` or `flowchart` showing migration transitions.
7. **⚠️ Consequences & Accepted Tradeoffs**: Both positive benefits and accepted downsides/limitations.

---

## 5. Audit Report Anatomy (`category: audit`)

1. **YAML Frontmatter**: Standard metadata with `category: audit`.
2. **H1 Title & Breadcrumbs**: `# 🛡️ Audit Report: [Target System]`.
3. **⚡ Executive Scorecard**: Notion-style 4-column KPI table showing Health Score, Criticals, Highs, and Verdict.
4. **🎯 Audit Scope & Boundaries**: Directory tree showing audited packages and boundaries.
5. **🔍 Detailed Findings**: Severity matrix (`P0 Critical`, `P1 High`, `P2 Medium`, `P3 Low`).
6. **🛠️ Remediation Deep Dive**: Code-level diffs, SQL patches, and step-by-step corrections.
7. **🏁 Verification & Signoff**: Signoff checklist with required stakeholder approvals.

---

## 6. Project README Anatomy (No YAML Frontmatter)

> [!IMPORTANT]
> Never include YAML frontmatter in `README.md` or `.readme/*.readme.md` files. Start directly with a centered hero header (`<h1 align="center">`).

1. **Centered Hero & Logo**: `<h1 align="center">` with inline logo `<img ... width="40" height="40" align="absmiddle">` (using a public HTTPS URL for npm/PyPI packages in private repos) + centered one-line summary (`<p align="center">`).
2. **Centered Status Badges**: Shields for version, runtime, build, or license inside `<p align="center">`.
3. **⚡ Executive Quickstart**: Prerequisites table + exact copy-pasteable install/run commands (`pnpm` / `npm` / CLI).
4. **🏛️ System Topology / Workflow**: High-level Mermaid flowchart showing architecture or workflow stages.
5. **✨ Feature Cards & Commands**: Key capabilities, CLI/script table, and configuration or runtime requirements.
6. **📂 Repository Layout**: ASCII directory tree (for monorepos or multi-component repos).
7. **🛠️ Developer & Maintenance Workflows**: Build, test, update, and documentation links.

---

## 7. API Reference Anatomy (`category: spec`)

1. **YAML Frontmatter**: Standard metadata with `category: spec`, `tags: [api, rest | graphql]`.
2. **H1 Title & Version Breadcrumbs**: `# 🔌 API Reference: [Service Name]`.
3. **⚡ Global API Conventions**: Base URL, JWT auth headers, rate limits, error status conventions.
4. **🔄 Sequence Flow**: `sequenceDiagram` showing the client-gateway-auth-database handshake.
5. **📡 Endpoints Deep Dive**:
   - HTTP Method + Route (`POST /v1/...`).
   - Request Headers table (Auth, Idempotency-Key).
   - Request Body Parameters table (type, required, constraints).
   - Collapsible request payload in `<details><summary>`.
   - Response status codes table (200/201, 400, 401, 409).
   - Collapsible response payload in `<details><summary>`.

---

## 8. Collaborative Co-Authoring & Subagent Blind-Testing Protocol

When collaborating interactively with a user or team to author high-stakes documentation (e.g. major RFC, whitepaper, core ADR), follow this 3-stage lifecycle:

```mermaid
flowchart LR
    Stage1["Stage 1: Context Gathering\n(5 Meta-Questions)"] --> Stage2["Stage 2: Structured Drafting\n(Archetype + Visuals)"]
    Stage2 --> Stage3["Stage 3: Subagent Blind Review\n(Zero-Context Read Test)"]
    Stage3 --> Production["Ready for Signoff & Merge"]
```

### Stage 1: Meta-Context Gathering (Interview)
Ask the user the 5 meta-context questions before writing:
1. **Document Archetype**: Is this an RFC, Research Note, ADR, Audit, or API spec?
2. **Primary Audience**: Backend engineers, frontend developers, leadership, or external clients?
3. **Desired Impact**: What specific decision, architectural change, or approval should result?
4. **Hard Constraints**: Are there strict timelines, backwards-compatibility requirements, or budget limits?
5. **Known Tradeoffs**: What alternatives were already considered and rejected?

### Stage 2: Structured Drafting
Select the matching template from `assets/templates/`, inject YAML metadata frontmatter, build at least one Mermaid visual schema, and format using the Notion-tier toolkit.

### Stage 3: Subagent Blind Review (Readability Verification)
Before finalizing, dispatch a fresh subagent with **zero prior conversation history** to read the drafted document and verify:
- Can an engineer implement the feature using *only* this document?
- Are any prerequisites, schemas, or error states missing?
- Are all Mermaid diagrams and code blocks syntactically valid?
Fix any ambiguities identified by the blind reviewer before delivering the document to the user.

