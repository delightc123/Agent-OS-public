# BWA Framework

Building With AI (BWA) describes how to organize agent instructions, memory, and design standards for software and creative projects.

```mermaid
flowchart LR
  FW[BWA Framework<br/>.framework/BWA] --> SKILL[BWA Skill<br/>.skills/skills/BWA/SKILL.md]
  FW --> AGENT[BWA Agent System<br/>.agents.md/BWA Coding profile]
  SKILL --> A[agent-system]
  SKILL --> M[memory-system]
  SKILL --> D[design-system]
```

## Layers

| Layer | Role | Path |
| :--- | :--- | :--- |
| Framework | Philosophy to be implemented | `.framework/BWA/` (here) |
| Skill | Implementation workflows delivered with the BWA skill bundle | `../../.skills/skills/BWA/SKILL.md` |
| Agent system | Global coding rules for any AI-built project | [BWA coding profile](<../../.agents.md/BWA (Coding)/AGENTS.md>) |

## Domains

| Domain | Status | Pointer |
| :--- | :--- | :--- |
| Coding | Stub index live, folder reserved | [coding/philosophy-index.md](coding/philosophy-index.md) |
| Video / Image-gen | Not started | Reserved for future domain folder |
| Design | Covered via design-system skill | `../../.skills/skills/BWA/skills/design-system-architecture/SKILL.md` |
