# BWA Routing

Resolves natural phrases and legacy skill names to the consolidated subsystem.

## Aliases

| User says | Subsystem | Path |
| :--- | :--- | :--- |
| use your agent system skill, agent system, organize AGENTS.md, rules reference map | agent-system-architecture | [SKILL.md](../skills/agent-system-architecture/SKILL.md) |
| use your memory skill, memory system, log decision, sessions.memory | memory-system-architecture | [SKILL.md](../skills/memory-system-architecture/SKILL.md) |
| use your design skill, design system, tokens, components, revamp | design-system-architecture | [SKILL.md](../skills/design-system-architecture/SKILL.md) |
| use your design lab skill, design lab architecture, compare versions, local UI version lab, landing version archive, version playground | design-lab-architecture | [SKILL.md](../skills/design-lab-architecture/SKILL.md) |
| use your readme skill, readme system, organize README.md, documentation directory, harvest root docs | readme-system-architecture | [SKILL.md](../skills/readme-system-architecture/SKILL.md) |
| BWA, building with AI | this hub | [SKILL.md](../SKILL.md) |

## Rules

- Load only the matched subsystem SKILL.md plus its own references. Never load all four at once.
- Old standalone paths are shims pointing here. Canonical source is `.skills/skills/BWA/skills/<subsystem>/SKILL.md`.
- Philosophy lives in `.framework/BWA/`. Coding rules live in `.agents.md/BWA (Coding)/AGENTS.md`.
