---
title: Workspace contract
description: File layout, brief fields and migration rules for concepts and treatments.
date: 2026-11-16
category: guide
tags: [logo-production, treatments, workspace]
author: "Logo Design Labs"
status: active
---

# Workspace contract

```text
Logo-Design-Labs/
  index.html                         Generated project dashboard
  projects.json                      Generated navigation registry
  assets/{studio.css,studio.js}       Generated shared UI assets
  projects/<Project>/
    index.html                       Generated review page
    brief.json                       Editable source of truth
    validation.json                  Checks and current input digest
    comparison.png                   Captured for multiple concepts
    concepts/<concept-id>/
      treatments/<treatment-id>/
        master/                      Preserved PNG and any native source
        prompt.txt                   Exact prompt, authored brief or provenance
        exports/
          manifest.json
          favicon/                   ICO, native icons, touch/PWA icons and web manifest
          png/                       16–1024 px
          webp/                      Lossless 16–1024 px
          svg/                       Editable vector or raster-backed wrapper
  .skills/logo-production/
    SKILL.md
    agents/openai.yaml
    references/
    scripts/
    assets/templates/
```

Use `projects/` for brands, `concepts/` for distinct visual directions, and `treatments/` for the available presentations of each direction. A same-mark iteration keeps its own treatment ID and files. A distinct visual direction gets a separate concept. Keep project-wide files at the project root and historical shared code and proofs in the skill’s `references/session-history/`.

## Brief fields

`brief.json` is embedded in the generated page, avoiding fetch restrictions when opened via `file://`.

| Field | Meaning |
| --- | --- |
| `name`, `purpose`, `summary` | Human-facing brand identity and actual job |
| `eyebrow`, `headline` | Short theme line and exactly two headline strings |
| `voice` | Concise brand character terms backed by the brief |
| `accent`, `accent_dark`, `palette` | Six-digit hex colors from verified brand context or clearly provisional exploration |
| `source`, `evidence` | Source project and factual basis for the direction |
| `notes` | Current selections, constraints and known limitations |
| `spotlight` | Existing concept ID shown first; not an approval |
| `concepts` | Ordered array of the live concepts |

| Record | Fields |
| --- | --- |
| Concept | `id`, `name`, `status`, `description`, `tag`, `default_treatment`, `treatments` |
| Treatment | `id`, `kind`, `name`, `status`, `description`, `tag`, `master`, `svg`, `svg_type` |

`default_treatment` names one of the concept's treatment IDs. The builder supplies the folder path at runtime. Artwork paths are relative to the project and point into `concepts/<id>/treatments/<treatment-id>/master/` and `exports/svg/`. `svg_type` is `vector` or `raster-backed`. See the [treatment guide](treatments.md) for supported kinds and defaults.

Optional treatment `downloads` entries use `name` and a project-relative `path` under that treatment’s `exports/`. Use them for files such as ASCII text or animation. Migrated records retain a `legacy_id` so older review anchors and folder links can resolve.

A project may have at most one `selected` concept, which must contain exactly one `selected` treatment. Other treatments keep their individual statuses, including `alternative` for preserved fallbacks. `exploring` means open to review. `starter` means a provisional workspace identity. Spotlight and the default treatment control preview behavior.

No project inherits another project’s brand. `new-project` supplies a provisional palette. The dashboard accents are generated from the LogoDesignLabs brief. All page backgrounds, panel/card surfaces, borders and body text stay on the fixed neutral tokens in `design.md`. Brand surface overrides (`theme`) are rejected by the builder.

The generated `projects.json` contains navigation metadata, concept and treatment counts, the spotlight image and whether the project has a selection. Add a project with `new-project`, or add its brief and run `build`. Both dashboard registration and page generation happen together; never maintain separate handwritten dashboard cards.

## Migration invariants

The builder can preview older concepts using an Original treatment. Adding a treatment to an older concept moves its existing files to `treatments/original/` and preserves its recorded status and default artwork.

Inventory artwork hashes before a migration. Move existing files rather than redesigning or recompressing masters. Keep only relevant project-wide materials at the project root and concept-specific materials with their concept. Group legacy studies only where their geometry and provenance support the same concept. Keep distinct studies separate. Normalize export layouts without losing their originals. Update active links, source pointers and any current instructions. Verify original hash preservation, generated pages and registered concepts. Historical pages may document obsolete paths; they are not the navigational interface.

Record official choices and alternatives in each project’s own brief.

```mermaid
flowchart TD
    Workspace[Workspace dashboard] --> Projects[projects]
    Projects --> Brand[Project brief and review]
    Brand --> Concepts[concepts: every live option]
    Concepts --> Treatments[Available treatments]
    Treatments --> Source[master and prompt]
    Treatments --> Files[exports and manifest]
```
