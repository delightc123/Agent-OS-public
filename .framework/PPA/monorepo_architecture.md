---
title: "Monorepo Architecture: Multi-Surface Integration & Workspace Isolation 🏢📦"
description: "Defines application boundaries, packaging, and storage resolution in a PPA monorepo."
date: "2026-12-08"
category: "spec"
status: "in-review"
tags: ["ppa", "architecture", "documentation"]
author: "Agent OS"
---

# Monorepo Architecture: Multi-Surface Integration & Workspace Isolation 🏢📦

> **Document Type**: Cross-Cutting Architectural Specification  
> **Version**: 1.0.0  
> **Location**: `.framework/PPA/monorepo_architecture.md`
>
> **PPA Framework**: Cross-cutting — monorepo topology, multi-surface integration, and polyglot workspace isolation for PPA projects.  
> **Upstream (Root)**: [plugin_project_architecture.md](plugin_project_architecture.md)  
> **Related**: [Deployment Architecture](deployment_architecture.md) — dual-mode storage & path resolution in monorepo workspaces · [CLI/TUI Hub Architecture](cli_architecture.md) — packaging inside `apps/` · [Plugin SDK Specification](plugin_sdk_specification.md) — spoke isolation · [agent.md](agent.md) — framework map

---

## 1. Executive Summary

While the core **PPA (Plugin Project Architecture)** framework governs the internal **Hub-and-Spoke** engine pattern (the CLI orchestrator, spoke plugins, data collection, and batch resilience), modern commercial tools often require **multiple operational surfaces**—such as a public web marketing landing page, an administrative dashboard, a customer portal, or API microservices.

The **PPA Monorepo Architecture** defines the formal standard for housing a PPA application alongside external web surfaces within a unified repository without compromising PPA's strict invariants:

1. **Macro Container vs. Micro Engine**: The Monorepo orchestrates multiple applications (`apps/*`) and shared primitives (`packages/*`); PPA orchestrates the internal scraping capabilities (`plugins/*`) of its dedicated application.
2. **Zero Root Pollution**: The repository root remains strictly clean of runtime state. Neither `inputs/` nor `outputs/` are ever permitted at the monorepo root.
3. **Encapsulated Path Resolution**: Storage resolution in `storage.py` operates relative to `__file__`, guaranteeing that moving the PPA engine into an `apps/` subfolder introduces zero breaking changes.
4. **Polyglot Workspace Isolation**: Node.js/TypeScript web applications (managed via `pnpm` and `turbo`) and Python automation pipelines (managed via virtualenvs and `pip`) coexist cleanly with separate dependency boundaries.

---

## 2. Monorepo Repository Topology

The canonical PPA Monorepo structure follows a workspace-per-application layout:

```text
<project-root>/                         # Monorepo Root
├── apps/                               # All independent runtime applications
│   ├── landing/                        # Public Marketing Surface (Next.js / Astro / Tailwind)
│   │   ├── package.json
│   │   ├── src/
│   │   └── AGENTS.md                   # Scoped Agent: Marketing, Conversion, Web Performance
│   │
│   └── <ppa-app>/                      # The PPA Scraper Engine (e.g. apps/PPA or apps/cli)
│       ├── ui.py                       # Presentation Layer (Rich themes & TUI banners)
│       ├── agent.py                    # AI Core (OpenRouter model whitelist & sessions)
│       ├── handlers.py                 # Subprocess dispatch & modal routers
│       ├── batch_manager.py            # State persistence & batch checkpoints
│       ├── storage.py                  # Dual-Mode Storage Resolution Engine
│       ├── <app>_cli.py                # Master TUI Controller
│       ├── cli.py                      # Local runner shortcut
│       ├── pyproject.toml              # Global CLI packaging
│       ├── requirements.txt            # Python dependencies
│       ├── SKILL.md                    # Hub Agent Manifest
│       ├── AGENTS.md                   # Scoped Agent: PPA Invariants & Scraper Rules
│       │
│       └── plugins/                    # THE PPA SPOKES (Modular Capabilities)
│           ├── <spoke-a>/              # Spoke Plugin A (core.py, cli.py, Outputs/)
│           └── <spoke-b>/              # Spoke Plugin B (core.py, cli.py, Outputs/)
│
├── packages/                           # Shared design tokens, types, or utilities
│   └── brand/                          # Logos, SVG assets, brand color definitions
│
├── pnpm-workspace.yaml                 # Declares workspace packages ("apps/*", "packages/*")
├── turbo.json                          # Turborepo task pipeline (build, dev, lint)
├── package.json                        # Monorepo root scripts & dev dependencies
├── AGENTS.md                           # Master Monorepo Orchestration Agent (Subproject Routing)
└── README.md                           # Monorepo overview and topology guide
```

---

## 3. Path Resolution Invariance (`storage.py`)

In a standalone PPA repository, `storage.py` resides at the project root. In a PPA Monorepo, `storage.py` lives inside `apps/<ppa-app>/storage.py`.

To ensure seamless operation in both local developer mode and global production mode, `storage.py` MUST resolve all paths **relative to `__file__` (the physical module location), NEVER relative to `Path.cwd()`**:

```python
# Canonical Monorepo-Safe Path Resolution
from pathlib import Path
import os

GLOBAL_DIR_NAME = ".example-analytics"

def is_local_mode() -> bool:
    return os.environ.get("EXAMPLE_TOOL_LOCAL_MODE") == "1"

def get_package_dir() -> Path:
    """Returns the PPA application root directory (apps/<ppa-app>/)."""
    return Path(__file__).parent.resolve()

def get_root_dir() -> Path:
    """Returns active root: local apps/<ppa-app>/ or global ~/.<app>/."""
    if is_local_mode():
        return get_package_dir()
    return Path.home() / GLOBAL_DIR_NAME

def get_plugins_dir() -> Path:
    """Returns plugins directory inside the PPA app (apps/<ppa-app>/plugins)."""
    return get_package_dir() / "plugins"

def get_inputs_dir(plugin_name: str = "gmaps-scraper") -> Path:
    """Returns isolated inputs directory."""
    if is_local_mode():
        path = get_plugins_dir() / plugin_name / "inputs"
    else:
        path = Path.home() / GLOBAL_DIR_NAME / "inputs"
    path.mkdir(parents=True, exist_ok=True)
    return path
```

### Why This Prevents Monorepo Breakage:
1. Regardless of where the developer triggers commands (whether in the repo root or inside `apps/<ppa-app>/`), `Path(__file__).parent` always pins to `apps/<ppa-app>/`.
2. Spoke plugins calculating `_proj_root = Path(__file__).resolve().parent.parent` resolve accurately to `apps/<ppa-app>/`, where `storage.py` and `ui.py` are immediately importable.
3. The monorepo root is completely shielded from `inputs/`, `Outputs/`, `chats/`, and `batches/` creation.

---

## 4. Dual-Mode Packaging & Distribution in a Monorepo

The presence of a monorepo does not change how end-users or developers install the PPA CLI:

### 1. Developer Editable Mode
From the monorepo root:
```bash
pip install -e ./apps/<ppa-app>
```
Pip reads `apps/<ppa-app>/pyproject.toml` and creates an editable symlink pointing directly to the application directory. Running `example-analytics-dev` or `example-tool-dev` works globally from any terminal.

### 2. End-User Remote Install
End users installing via git or PyPI install the specific package subdirectory:
```bash
pip install "git+https://github.com/<org>/<repo>.git#subdirectory=apps/PPA"
```
For a standalone PyPI release, replace the placeholder with the published package name:
```bash
python -m pip install '<package-name>'
```

---

## 5. Polyglot Workspace Governance

A PPA Monorepo is inherently polyglot:

| Domain | Surface | Stack | Tooling |
| :--- | :--- | :--- | :--- |
| **Web Marketing / UI** | `apps/landing` | Next.js, React, Tailwind CSS | `pnpm`, `turbo` |
| **PPA Scraper Engine** | `apps/<ppa-app>` | Python 3.11+, Playwright, Rich | `venv`, `uv`, `pip` |

### Invariant Rules for Polyglot Workspaces:
1. **Tooling Segregation**:
   - `pnpm` manages JavaScript/TypeScript workspaces only (`apps/landing`, `packages/*`). Never run `npm` or `yarn`.
   - Python virtual environments (`.venv/`) live either at the monorepo root or inside `apps/<ppa-app>/`. They must never be checked into version control.
2. **Dual-Stack Git Ignore**:
   The root `.gitignore` must explicitly ignore both stacks:
   - Node: `node_modules/`, `.turbo/`, `.next/`, `dist/`, `out/`
   - Python: `.venv/`, `__pycache__/`, `*.pyc`, `*.egg-info/`, `apps/<ppa-app>/plugins/*/Outputs/*`

---

## 6. Subproject Agent Routing Pattern

In a monorepo, multiple agents must navigate without stepping on each other's domain rules. The repository implements the **Progressive Disclosure Routing Architecture**:

1. **Root `AGENTS.md`**: Acts as the Master Orchestrator, establishing global invariants (truth first, no root inputs/outputs, pnpm only) and maintaining the Subproject Routing Table.
2. **`apps/landing/AGENTS.md`**: Governs public web pages, conversion funnels, SEO, brand aesthetics, and web performance.
3. **`apps/<ppa-app>/AGENTS.md`**: Governs the scraper engine, browser runtime requirements, Canonical Schemas, and spoke isolation.

Agents dispatched to work on a specific application immediately load that app's `AGENTS.md` to lock in domain-specific rules.
