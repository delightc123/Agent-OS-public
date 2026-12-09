---
name: design-labs
description: Manage multi-project design explorations globally with the dlabs CLI, snapshot Next.js frontends, run workspace previews on port 9000, annotate UI elements, duplicate versions, select production, and transfer approved source.
---

# Design Labs

Use the Design Labs CLI and its configured workspace for this workflow.

## Global Installation & CLI Hub (`dlabs`)

Design Labs is a unified global platform and workspace hub. Install once globally with `pnpm add -g @auscera/design-labs` (or `npm install -g @auscera/design-labs`), then run `dlabs --setup`. If pnpm reports `ERR_PNPM_GLOBAL_BIN_DIR_NOT_IN_PATH`, run `pnpm setup`, open a new terminal and install again. Global configuration lives in `~/.dlabsrc`, pointing by default to `~/.design-labs`. If the configured workspace no longer exists, setup repoints `~/.dlabsrc` at `~/.design-labs` and keeps the previous file as `~/.dlabsrc.bak`.

Launch the interactive OpenCode-parity TUI or run scriptable headless commands:
```bash
dlabs          # Launch interactive TUI session with autocomplete and history
dlabs /start   # Launch workspace dev server on localhost:9000 and auto-open browser
dlabs /doctor  # 5-point environment, directory, port, and project registry diagnostics
dlabs project  # Inspect registered projects in the active workspace
```

## Setup and multi-project version workflow

Design Labs manages multiple projects from a single workspace. Snapshot any Next.js frontend into Design Labs:
```bash
dlabs /snapshot <source_dir> <project_id> [category] [version_slug]
```
For example:
`dlabs /snapshot /path/to/frontend website landing production`

New snapshots are stored under `versions/<project>/<category>/<version>/source`. Existing versions continue to use their registered source paths.

Deterministic commands are executable via the `dlabs` CLI or direct `node scripts/lab.mjs`:
- `dlabs /diff <key>`: Deterministic diff comparing snapshot against its project origin.
- `dlabs /apply <key> <review-token>`: Reconciles approved changes back into project origin.
- `dlabs /duplicate <key> <new_name>`: Duplicates a version for parallel design explorations.
- `dlabs /production <key>`: Marks an approved version as production.
- `dlabs /doctor`: Runs environment and workspace health checks.

Port 9000 is the standard workspace port (`http://localhost:9000`). Previews and workspace run in isolated Next.js runtime configurations.

## Responsive review, annotations & website URLs

Compare panes provide independent responsive sizing, iframe refresh (`RotateCw`), project switching, and element annotations:
- **Project Switcher & Filter**: Each pane features a project dropdown on the left. In "All Projects" mode, an animated Filter icon button appears in the action bar, allowing the user to select/deselect specific projects to display.
- **Website URL Previews & Annotations**: URL panes display an HTML document for comparison and annotation. The loopback workspace fetches public HTML without credentials and renders it in a separate opaque sandbox per pane. Same-origin links and fragment jumps work inside the pane. The workspace can include a bounded set of same-origin stylesheets and raster images. Document and asset requests from multiple panes share a per-tab queue. The inspection document retains safe page and body styles and classes. Open in new tab takes you to the current website page for scripts, forms, sign-in, and the complete site. To preview a specific local HTTP server, start the workspace with `DESIGN_LABS_URL_PREVIEW_LOCAL_PORTS=3000` (comma-separated ports if needed). Only explicitly approved loopback ports are eligible.
- **Annotation Persistence**: Stored annotations live in `annotations/<sha256>.json`, keyed by either version key (`project/category/version`) or URL key (`url:<normalized_url>`). Comments include target selector, bounded geometry, sanitized HTML snippet, and computed styles. New URL notes also retain the final document address for Locate and pin placement. Saved notes remain reviewable when the inspector is unavailable. Users can add pins, edit comments, view all notes, copy markdown, download reviews, and delete items.

## Production and source transfer

Production selection changes approval metadata only. Before transferring source back to an external project, run `dlabs /diff <key>`, review changed files and origin drift, then run `dlabs /apply <key> <review-token>`. A rollback checkpoint is created automatically in `.lab-state/checkpoints`.

## Maintenance and updates

The product repository maintains the canonical skill at `.skills/design-labs/`. The installer includes it and reviewed updates deliver newer versions. Run `dlabs /update` for the workspace diff and drift report, review the changes, then use `dlabs /update apply <token>`. Use `dlabs /update rollback <backup>` to restore the reviewed platform files.
