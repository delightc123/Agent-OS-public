---
name: bwa
description: "BWA Building With AI hub for implementing agent, memory, design, design-lab, and readme system architectures when building software with AI. Use when: BWA, building with AI, use your agent system skill, use your memory skill, use your design skill, use your design lab skill, use your readme skill, agent-system-architecture, memory-system-architecture, design-system-architecture, design-lab-architecture, readme-system-architecture, AGENTS.md rules, memory.md system, design system lockdown, local UI version comparison, README.md architecture."
---

# BWA

BWA (Building With AI) hub. Routes to the system-architecture workflows below. Design Labs is maintained in its standalone project; its BWA entry is a pointer to that project skill and tools.

> [!NOTE]
> Folder is `BWA` in caps to match the framework name. Frontmatter `name: bwa` stays lowercase to pass `quick_validate.py` (`^[a-z0-9-]+$`). Display title remains BWA.

## Subsystems

| Say this | Read this |
| :--- | :--- |
| use your agent system skill, organize AGENTS.md, compact rules, monorepo router | [skills/agent-system-architecture/SKILL.md](skills/agent-system-architecture/SKILL.md) |
| use your memory skill, log decision, compact memory.md, sessions log | [skills/memory-system-architecture/SKILL.md](skills/memory-system-architecture/SKILL.md) |
| use your design skill, lock design system, tokens, components, revamp sync | [skills/design-system-architecture/SKILL.md](skills/design-system-architecture/SKILL.md) |
| use your design lab skill, compare landing versions, create local UI version lab, archive a design iteration | [skills/design-lab-architecture/SKILL.md](skills/design-lab-architecture/SKILL.md) |
| use your readme skill, organize README.md, documentation directory, harvest root docs | [skills/readme-system-architecture/SKILL.md](skills/readme-system-architecture/SKILL.md) |

Full alias and trigger map: [references/bwa-routing.md](references/bwa-routing.md)

## Workflow

1. Match the user request to one row in Subsystems above.
2. Read that subsystem `SKILL.md` only. Do not load all four.
3. Follow its Step-by-Step Workflow and its own Reference Map.
4. For philosophy context (not workflow), browse `.framework/BWA/` in the Agent OS source repository.
5. For coding rules, see `.agents.md/BWA (Coding)/AGENTS.md`.

## Reference Map

| File | When to read |
| :--- | :--- |
| [references/bwa-routing.md](references/bwa-routing.md) | Resolving old skill names and natural phrases to the correct subsystem |
| [skills/agent-system-architecture/SKILL.md](skills/agent-system-architecture/SKILL.md) | AGENTS.md and .rules work |
| [skills/memory-system-architecture/SKILL.md](skills/memory-system-architecture/SKILL.md) | memory.md and .memory work |
| [skills/design-system-architecture/SKILL.md](skills/design-system-architecture/SKILL.md) | design.md and .design work |
| [skills/design-lab-architecture/SKILL.md](skills/design-lab-architecture/SKILL.md) | Local versioned UI/UX previews, comparison labs, and landing-version promotion |
| [skills/readme-system-architecture/SKILL.md](skills/readme-system-architecture/SKILL.md) | README.md and .readme work |
