---
title: "Deterministic commands"
date: "2026-11-23"
status: "active"
---

# Commands

Design Labs is operated globally via the `dlabs` CLI or directly through `node scripts/lab.mjs` inside the configured workspace directory (resolved via `~/.dlabsrc`, defaulting to `~/.design-labs` or a configured workspace).

## Global CLI Commands (`dlabs`)

Run in interactive TUI mode:
```bash
dlabs
```
Launches an OpenCode-parity interactive REPL with live command autocomplete, syntax styling, and persistent history in `~/.dlabs_history`.

Run headless commands directly:
```bash
dlabs /start                                             # Launch workspace on localhost:9000 & auto-open browser
dlabs /doctor                                            # Run 5-point environment & project diagnostics
dlabs /update                                            # Review workspace changes and origin drift
dlabs /update apply <token>                              # Apply a reviewed workspace update
dlabs /update rollback <backup>                          # Restore the prior platform files
dlabs project                                            # List all registered projects and version counts
dlabs /snapshot <source_dir> <project> [cat] [version]   # Snapshot external Next.js app into workspace
dlabs /diff <project/category/version>                   # Generate deterministic diff & review token
dlabs /apply <project/category/version> <token>          # Apply approved changes back to origin
dlabs /duplicate <project/category/version> <new_name>   # Duplicate a version for design exploration
dlabs /production <project/category/version>             # Mark version as approved production
dlabs /skill                                             # Emit agent skill markdown
```

## Workspace Direct Script Execution

Run from the active Lab root, usually `~/.design-labs`.

```bash
node scripts/lab.mjs snapshot /absolute/frontend website landing production
node scripts/lab.mjs snapshot /absolute/dashboard website dashboard production
node scripts/lab.mjs duplicate website/landing/production version1
node scripts/lab.mjs production website/landing/version1
node scripts/lab.mjs scan
node scripts/lab.mjs doctor
node scripts/lab.mjs diff website/landing/version1
node scripts/lab.mjs apply website/landing/version1 <review-token>
node scripts/lab.mjs dev
```

Diff prints a content-bound token plus changed file actions and origin drift. Never apply a token before reviewing those actions. Snapshots exclude environments and build output. New archives use `versions/<project>/<category>/<version>/source`. Existing entries resolve through their recorded `source` and retain their file hashes. The `adapter` metadata field may point to a separately copied frontend preview app; source remains unchanged. Runtime port is 9000 for the global workspace hub. Previews run isolated or embedded. Existing embedded snapshots retain their route paths and independent root layouts.

```mermaid
flowchart LR
 Source --> Snapshot --> Duplicate --> Compare --> SelectProduction --> Diff --> Apply
```

## Workspace keyboard controls

Project Select supports Home, End and the arrow keys. Enter or Space picks the active project. Escape or Tab closes the menu. The project filter opens on Select all or Deselect all. Tab moves into the project list, where the arrow keys and Home/End move between options and Enter/Space toggles the active project. Escape returns to the filter control.

## Preview inspection adapter & Website URLs

```bash
node scripts/prepare-preview.mjs website/landing/production
node scripts/prepare-preview.mjs refresh website/landing/production
```

Preparation and refresh preserve original source and exclude environments. Review runtime compatibility and frontend fixtures before launch. Embedded same-origin previews require neither command.

External websites can also be loaded into any preview pane. The workspace requests a JSON inspection document through `POST /api/proxy` and renders it in a sandboxed pane. Use Open in new tab to interact with the complete site. Annotations for websites are saved under key `url:<normalized_url>` in `annotations/<sha256>.json`. Annotations are persisted separately from sources and retained across version updates.
