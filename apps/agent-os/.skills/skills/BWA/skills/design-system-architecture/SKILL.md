---
name: design-system-architecture
description: "Architect, scaffold, audit, curate, and maintain progressive-disclosure design systems (root design.md and flat .design directory). Use when: user asks to organize, structure, or lock down a design system; initializing or curating a design system inside an existing project by scanning pages, CSS, components, and harvesting legacy design markdown files; ensuring UI/UX, frontend, animation, and motion consistency across projects or monorepos; revamping components and keeping the design system updated; establishing tokens, atomic component recipes, responsive paradigms (Vaul drawers vs modals), or form consistency; or configuring design system routing so agents never drift across chat sessions."
---

# Design System Architecture

Architects, scaffolds, audits, curates, and maintains high-precision, progressive-disclosure design systems using a lean root `design.md` index and a flat `/.design/` directory.

## Overview

This skill eliminates **visual, interaction, and architectural drift** in AI-driven frontend development. In multi-agent and multi-session workflows, independent sessions frequently diverge—mixing incompatible background tones (`zinc-900` vs `slate-950` vs pure `#000000`), conflicting motion libraries (GSAP vs Framer Motion), arbitrary button styles, and broken mobile viewports.

This skill establishes the **Design System Architecture** as the essential third pillar of the multi-agent system alongside `agent-system-architecture` (`AGENTS.md`) and `memory-system-architecture` (`memory.md`):

1. **Root `design.md` (< 150–200 lines)**: Serves as the master index, aesthetic identity anchor, active visual tokens snapshot, and Design Reference Map.
2. **Flat `/.design/` Directory (Root Level)**: Holds cohesive domain design files named with lowercase kebab-case (`tokens.design.md`, `components.design.md`, `motion.design.md`, `layout.design.md`, `dashboard.design.md`).
3. **Automated Discovery & Curation**: Scans existing pages, routes, CSS/Tailwind configs, and harvests legacy markdown design context (`.context/*design*.md`) to curate a project's design system without guesswork.
4. **Living Revamp Protocol**: When a user revamps or approves a new UI styling, the system updates `/.design/components.design.md` immediately and cross-syncs with `.memory/frontend.memory.md`.
5. **Anti-Micro-File Standard**: Prevents thousands of scattered 5-line markdown files by enforcing cohesive, substantive domain clusters (100–500 lines).

---

## When to Use This Skill

- **Curating Existing Projects**: When initializing or locking down the design system inside an existing codebase (like a SaaS workspace) by analyzing its routes, pages, legacy design docs, and live components.
- **Scaffolding Greenfield Projects**: When establishing the design system architecture and directory structure for a new repository or monorepo.
- **Locking Down UI/UX Consistency**: When ensuring all subagents and chat sessions adhere strictly to the same design language, atomic components, and animation physics.
- **Component Revamping & Living Sync**: When a UI component is redesigned or newly approved by the user, updating `/.design/` so all future sessions inherit the revamp.
- **Refactoring Legacy Design Notes**: When migrating monolithic, unstructured files (such as `.context/*Design-System.md`) into a modular progressive-disclosure architecture.
- **Auditing Frontend Quality**: When verifying that live UI code complies with locked-down tokens, autofill overrides, and responsive overlay paradigms.

---

## Core Architecture Principles

1. **Single Unified System at Root (Monorepo Standard)**: In a monorepo with multiple customer-facing applications (`apps/marketing`, `apps/user`, `apps/admin`), there is strictly **one unified design system** anchored at the repository root. All apps inherit foundational tokens and component contracts to prevent fragmented styling drift.
2. **Flat Directory, Zero Archive Subfolders**: Never create `.design/archive/` or nested subdirectories. Specifications evolve via surgical in-place updates. Historical iterations live in `.memory/frontend.memory.md`.
3. **Anti-Micro-File Invariant**: Prohibit creating 10-line files for individual atoms (e.g., `button.design.md`, `badge.design.md`). Group related concerns into cohesive domain clusters of 100–500 lines.
4. **Executable Recipe Anatomy**: Every component recipe must declare its atomic tier, file path, production-ready TSX snippet, visual behavior, and explicit context boundaries (where allowed vs where forbidden).
5. **Mandatory Trigger Contract**: Frontend agents must be bound by `AGENTS.md`: *"Before writing or modifying any UI, UX, styling, or frontend components, you MUST inspect `design.md` and view the relevant `.design/*.design.md` file."*

---

## Step-by-Step Workflow

### Step 1: Automated Discovery & Legacy Context Harvesting
When initializing or curating a design system inside an existing project:
1. **Discover Routes & Surfaces**: Scan `src/app/`, `apps/`, or `pages/` to catalog all visual surfaces (public marketing, onboarding, high-density dashboards).
2. **Harvest Legacy Design Markdown**: Search for existing design documentation (e.g. `.context/*design*.md`, `docs/*design*`, `README.md`) and extract stated aesthetic principles, signature gradients, and component rules.
3. **Audit Live Styling & Components**: Inspect `globals.css` and `tailwind.config.*` to pull CSS variables, hex palettes, and autofill overrides. Catalog atomic components in `src/components/ui/` or `src/components/rareui/`.

*See [`references/project-discovery-and-curation.md`](references/project-discovery-and-curation.md) for detailed procedure.*

### Step 2: Interactive User Alignment (`ask_question`)
Clarify any ambiguous aesthetic choices before generating files:
- Confirm brand tone & canvas mode (e.g. Permanently Dark `#000000` vs. Dual Light/Dark).
- Confirm topology (Dual-Surface `landing.design.md` + `dashboard.design.md` vs Domain-First).

### Step 3: Curate Root `design.md` & Flat `/.design/`
1. **Author Lean Root `design.md` (< 150 lines)**:
   - Aesthetic identity, status, and 5–8 non-negotiables.
   - Active Visual Tokens Snapshot (canvas, brand gradients, glass surface recipes).
   - **Design Reference Map**: Structured table pairing domains to `.design/*.design.md` with action-oriented triggers.
2. **Populate Flat `/.design/` Directory**:
   - `tokens.design.md` — CSS variables, palettes, gradients, border radiuses, blur scales, z-indices.
   - `theme.design.md` — Mode invariants, surface depth tiers, ambient lighting & fluid cycles.
   - `typography.design.md` — Font stacks, tracking rules, tabular numbers, text effects.
   - `components.design.md` — Atomic design recipes (`GlassCard`, `Neumorphism3DButton`, `GlassCTA`, context boundaries).
   - `motion.design.md` — Framer Motion layout springs (`layoutId`), GSAP timelines, tactile clicks (`active:scale-95`).
   - `layout.design.md` — Responsive breakpoints, mobile bottom tab bar & Vaul drawers vs desktop sidebar & dialogs.
   - `forms-and-states.design.md` — Neutral consistency, WebKit autofill overrides, minimal empty states, skeletons.
   - `dependencies.design.md` — Lucide icon stroke/weights (`16px`/`h-4 w-4`), approved component libraries.
   - Surface files (`landing.design.md`, `dashboard.design.md`) if applicable.

### Step 4: Living Revamp Protocol (During Execution)
When working on UI/UX tasks and a component is redesigned or revamped with user approval:
1. Implement and test the revamped component in code.
2. Obtain human developer approval.
3. Surgically update the component recipe in `/.design/components.design.md`.
4. Log the architectural decision in `.memory/frontend.memory.md`.

*See [`references/living-revamp-sync-protocol.md`](references/living-revamp-sync-protocol.md) for full protocol.*

### Step 5: Verify & Audit
Run the design system audit checklist to guarantee:
- Root `design.md` is strictly under 150–200 lines.
- All `.design.md` files use lowercase kebab-case naming.
- Zero nested subfolders in `/.design/`.
- Component recipes contain explicit context gates (allowed vs forbidden).

---

## Reference Map

| File | When to Read |
| :--- | :--- |
| `references/project-discovery-and-curation.md` | Scaffolding an existing project: scanning routes, harvesting legacy `.context/` docs, asking user questions, and generating `.design/`. |
| `references/living-revamp-sync-protocol.md` | Updating component recipes in `/.design/` when a UI revamp is approved, and cross-syncing with `.memory/frontend.memory.md`. |
| `references/flat-design-architecture.md` | Designing the root `design.md`, understanding why monorepos use one unified root design system, and why nested archive subfolders are eliminated. |
| `references/domain-design-clusters.md` | Full domain taxonomy, enforcing the anti-micro-file standard, and constructing actionable trigger conditions for the Reference Map. |
| `references/design-token-and-recipe-anatomy.md` | Writing exact, executable component recipes (GlassCard, 3D buttons, Liquid Metal), autofill overrides, empty states, and Vaul drawers. |
| `references/design-lifecycle-and-maintenance.md` | Step-by-step procedures for scaffolding greenfield projects, refactoring legacy monolithic design files, and executing atomic updates. |
| `references/design-index-template.md` | Production-ready drop-in templates for root `design.md`, domain design files, and monorepo subproject pointers. |

---

## Starter Templates Map

| Template | Path | Use For |
| :--- | :--- | :--- |
| **Root design.md** | `assets/templates/root-design.template.md` | Drop-in scaffold for project root `design.md` router |
| **Domain Design File** | `assets/templates/domain-design.template.md` | Drop-in scaffold for any `.design/<domain>.design.md` cluster |
| **Monorepo Pointer** | `assets/templates/app-pointer.template.md` | Drop-in scaffold for subproject `apps/<app>/design.md` |

---

## Examples & Scenarios

| Scenario | Recommended Action |
| :--- | :--- |
| User asks to set up design system for Example | Run Step 1: Scan `apps/`, harvest `.context/AI-Dashboard-Design-System.md`, ask user alignment questions, and curate `design.md` + `/.design/`. |
| User revamps a modal CTA button and says "I love this new look" | Follow `references/living-revamp-sync-protocol.md`; update `/.design/components.design.md` with new recipe and log to `.memory/frontend.memory.md`. |
| Agent wants to create `button.design.md` for a single button atom | Prohibit micro-file; merge button recipe and context gates into `.design/components.design.md` under Atomic Atoms. |
| Monorepo team wants a different background color for the admin app | Reject arbitrary token divergence; enforce unified canvas invariant (`#000000`) across all apps via root `tokens.design.md`. |
| Mobile modals look squished on phones | Check `layout.design.md`; convert centered modal dialogs to Vaul bottom drawers with auto-height and top drag handles. |
| Browser autofill turns inputs bright yellow | Inspect `forms-and-states.design.md`; apply mandatory WebKit box-shadow autofill override to `globals.css`. |

---

## Best Practices & Common Pitfalls

- ✅ **DO keep root `design.md` under 150–200 lines**: It is an index and router, not a dumping ground for raw CSS stylesheets.
- ✅ **DO maintain one unified `/.design/` folder at the root for monorepos**: Shared brand tokens prevent visual drift.
- ✅ **DO include explicit context boundaries in component recipes**: State where components are allowed and where they are forbidden.
- ✅ **DO update `/.design/` whenever a UI revamp is approved**: Keep the design system living so future agents don't revert code.
- ❌ **DON'T create nested archive subfolders**: Keep `/.design/` completely flat for instant agent discoverability.
- ❌ **DON'T create 10-line micro-files**: Consolidate design rules into meaningful domain clusters (100–500 lines).
- ❌ **DON'T write vague prose**: Never say "make it modern"; specify exact Tailwind classes, CSS custom properties, and motion easings.
