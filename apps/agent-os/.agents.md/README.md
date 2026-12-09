# 🤖 Reusable Agent Systems Catalog (`.agents.md/`)

> **Purpose**: This directory serves as the centralized, cross-tool repository for **reusable agent systems**. Instead of rewriting engineering standards, security rules, and state management constraints for every new repository, agent systems are modularized here and referenced across all your AI tools (Antigravity, Gemini CLI, Claude Code, OpenClaude, ZCode, Cursor, Codex).

---

## 🏛️ Catalog of Reusable Agent Systems

| System Name | Focus & Discipline | Primary Stack & Philosophy | Location |
| :--- | :--- | :--- | :--- |
| **`BWA (Coding)`** | Fullstack Web Application Architecture & Production Coding | Next.js (App Router), Supabase (RLS), TanStack Query, Zustand, Brad Frost Atomic Design, Tailwind CSS, Zero-Trust Security | [`BWA (Coding)/`](./BWA%20%28Coding%29/) |

---

## 📦 How to Apply an Agent System to an External Project

When initializing a new project or updating an existing project, point your project's root `AGENTS.md` directly to the desired system in this catalog:

### Web Development Projects (`BWA (Coding)`)
In your project’s root `AGENTS.md`, replace `<agent-os-workspace>` with your installed workspace or the `apps/agent-os/` directory in a clone:
```markdown
Read and apply the coding rules at "<agent-os-workspace>/.agents.md/BWA (Coding)/AGENTS.md".
```

---

## 🛠️ Adding a New Agent System

When creating a new specialized system (e.g., `Mobile-App-Dev`, `Data-Scraping`, `AI-ML-Pipeline`):
1. Create a dedicated folder: `.agents.md/<System-Name>/`.
2. Add a root `AGENTS.md` (< 150 lines) with a domain rules reference map.
3. Add `.rules/` for detailed constraints (if > 150 lines).
4. Register the new system in this catalog table.
