---
title: "Domain README Clusters & Documentation Taxonomy"
description: "Taxonomy of domain documentation files in /.readme/, standard cluster boundaries, anti-micro-file standard, and Documentation Reference Map contracts."
date: "2026-10-05"
last_updated: "2026-10-05"
author: "Lead Systems Architect & Documentation Orchestrator"
category: "spec"
status: "approved"
tags: ["readme-system", "domain-clusters", "taxonomy", "anti-micro-file", "documentation"]
---

# Domain README Clusters & Documentation Taxonomy

> **Core Invariant**: Every `.readme.md` file in `/.readme/` must represent a substantive, cohesive domain cluster (**100–500 lines**). Creating 5-to-15-line micro-files for isolated paragraphs (e.g. `prerequisites.readme.md`, `env-vars.readme.md`) is strictly prohibited.

---

## 1. The Anti-Micro-File Invariant

A common failure mode when breaking down documentation is **excessive fragmentation**. When developers or agents split every single section into tiny files:
1. Contributors must open 10 tabs just to set up a local development environment.
2. Cross-cutting context (e.g. how environment variables link to Docker containers) is shattered across disconnected snippets.
3. Maintenance burden multiplies, leading to stale links and orphaned files.

### Sizing Standard:
- **Prohibited**: Micro-files (< 50 lines) dedicated to a single setup sub-step.
- **Enforced**: Cohesive domain clusters (100–500 lines) that consolidate related onboarding, operational, or architectural steps into authoritative, comprehensive guides.

```mermaid
flowchart LR
    subgraph AntiPattern [PROHIBITED: Micro-File Fragmentation]
        A1[prerequisites.readme.md]
        A2[env-vars.readme.md]
        A3[install.readme.md]
        A4[database-seed.readme.md]
    end

    subgraph ApprovedCluster [ENFORCED: Cohesive Domain Cluster]
        B1["getting-started.readme.md<br/>• Prerequisites (Node, pnpm, Docker)<br/>• Clone & Environment Setup (.env.example)<br/>• Database Migrations & Seeding<br/>• Local Verification & Health Check"]
    end
```

---

## 2. Standard Domain Taxonomy

A production-grade documentation architecture in `/.readme/` organizes project information into the following standard domain clusters:

| Domain File | Core Scope & Responsibilities | Triggers (Read when...) |
| :--- | :--- | :--- |
| `getting-started.readme.md` | Complete local onboarding: required runtime versions, `.env.example` line-by-line breakdown, database setup/seeding, first successful local run. | Onboarding a new engineer, cloning to a fresh machine, setting up local environment variables. |
| `architecture.readme.md` | Human-facing system design: service topology, data flow, component boundaries, state management model, security zones. | Understanding how modules interact, evaluating technical tradeoffs, architecting new features. |
| `commands.readme.md` | Comprehensive script cheat-sheet: all `pnpm` workspace scripts, test suites, linter commands, database migration CLI, Docker Compose flags. | Running builds, executing tests, running database migrations, checking available CLI scripts. |
| `contributing.readme.md` | Contribution protocol: Git branch naming conventions, Conventional Commits formatting (`feat:`, `fix:`), PR review requirements, testing standards. | Creating a feature branch, submitting a pull request, adhering to project commit conventions. |
| `maintenance.readme.md` | Operational runbooks: staging/production deployment checklists, database backups & restoration, secret rotation, third-party webhook testing. | Deploying updates to production, recovering from failures, rotating expired API keys. |
| `troubleshooting.readme.md` | FAQ & failure resolution: common installation errors, port collisions, hydration mismatches, Windows PowerShell execution policy quirks. | Debugging local build failures, resolving setup errors, answering common developer questions. |
| `changelog.readme.md` | Chronological release logs: major version updates, breaking changes, migration walkthroughs, deprecated APIs. | Upgrading dependencies, preparing a release, reviewing historic milestones. |
| `security.readme.md` *(Optional)* | Security policy: vulnerability disclosure email, supported version security matrix, encryption and auth overview. | Reviewing security practices, reporting a vulnerability, conducting a compliance audit. |
| `api-reference.readme.md` *(Optional)* | SDK / Library interface reference: exported functions, hook signatures, REST endpoints, parameter tables. | Building integrations against exported libraries, consuming custom SDK packages. |

---

## 3. Trigger Contract for the Documentation Reference Map

The root `README.md` must link each domain cluster using **action-oriented, goal-based trigger conditions**:

```markdown
## Documentation Directory

For deep operational runbooks, architecture diagrams, and contribution standards, consult the domain guides in `/.readme/`:

| Goal | Guide | What's Covered |
| :--- | :--- | :--- |
| **Local Setup & Environment** | [Getting Started](.readme/getting-started.readme.md) | Prerequisites, `.env.example` walkthrough, database seeding, verification |
| **System Architecture** | [Architecture Guide](.readme/architecture.readme.md) | High-level topology, data flow diagrams, module boundaries, tech stack |
| **CLI & Script Reference** | [Commands Reference](.readme/commands.readme.md) | Full cheat-sheet of all `pnpm` scripts, test runners, Docker & DB flags |
| **Submitting Changes** | [Contributing Guide](.readme/contributing.readme.md) | Branching rules, Conventional Commits, PR requirements, test gates |
| **Operations & Deployments** | [Maintenance Runbook](.readme/maintenance.readme.md) | Deployment checklists, database migrations, backup & recovery runbooks |
| **Resolving Issues** | [Troubleshooting & FAQ](.readme/troubleshooting.readme.md) | Common errors, port conflicts, hydration issues, OS-specific quirks |
| **Release History** | [Changelog](.readme/changelog.readme.md) | Version releases, breaking changes, and migration notes |
```

> [!TIP]
> **Goal-Oriented Linking**: Use descriptive phrases in the "Goal" column (e.g. `"Local Setup & Environment"`, `"CLI & Script Reference"`) rather than raw filenames so human developers and AI agents immediately find the correct guide.
