---
name: design-lab-architecture
description: Route Design Labs installation, frontend snapshots, version iteration, production handoff and platform updates to the maintained Design-Labs project skill and tools.
---

# Design Labs workflow router

Design Labs maintains its skill and tooling in the project repository. This BWA entry points to those resources.

## Source of truth

Read `.skills/design-labs/SKILL.md` inside the Design Labs checkout or the workspace installed by the Design Labs CLI.

```mermaid
flowchart LR
    BWA[BWA workflow pointer] --> Skill[Design-Labs project skill]
    Skill --> Tools[Project installer and lifecycle tools]
    Tools --> Installed[Installed workspace and agent bundle]
```

## Execution

Follow the project skill for installation, snapshot setup, version duplication, production selection, reviewed transfer, update/fix and rollback. Use its scripts rather than creating local implementations here.

Installation entry point:

```bash
node <Design-Labs-checkout>/scripts/install.mjs <target-project>
```

This installs an empty workspace. Adding a landing/dashboard snapshot is a separate requested operation. Existing installations use the project's reviewed update workflow; do not overwrite their versions.

## Maintenance boundary

- Application code lives in the Design-Labs project; do not add `assets/platform` or installer scripts to BWA.
- Develop changes in Design-Labs first, then distribute them through its tools.
- The product installer distributes the project skill with its runtime and agent bundle.
