---
name: logo-production
description: Design and refine standalone icon logos, preserve selected artwork, and manage concept treatments, project briefs, review pages and export kits in the local Logo Design Labs workspace. Use for icon logo projects and workspace maintenance; publishing and integration into source applications require separate instructions.
---

# Logo Design & Production

Use the Logo Design Labs CLI and its workspace for this workflow. Project-only utilities described in the references require the Logo Design Labs source checkout.

Maintain one navigable workspace for every project's identity. Use `projects/<Project>/brief.json` as the current authority for concepts and selections; generated pages are not the source of truth.

## Read only what the task needs

| Task | Reference |
| --- | --- |
| New project, concept, treatment or folder migration | [Workspace contract](references/workspace.md) |
| Brand discovery, sketch interpretation, themed edits or production choice | [Design workflow](references/design-workflow.md) |
| Treatment choice, generation defaults and use cases | [Treatment guide](references/treatments.md) |
| Project/dashboard content, typography, controls or templates | [Review system](references/review-system.md) |
| Sizes, format honesty, validation and handoff | [Exports and validation](references/exports-validation.md) |

## Essential decisions

- Design standalone icon artwork for Logo Design Labs. Use the brand name as brief context and the concept name as an external review label. A requested concept count is the number of distinct visual ideas. By default generate Flat and 3D for each idea. Honor a requested subset, additional treatments, or a treatment-only request.
- Keep brand themes independent: take accent colors and palette swatches from its own brief. All pages use fixed black/charcoal backgrounds, neutral panels/borders/body text and the shared font/layout system. Never apply brand colors to page or card surfaces. The dashboard uses the LogoDesignLabs brief. New projects use a provisional palette. Set deliberate brand accents in the brief.
- Every brand lives under `projects/`. Every live concept lives under that project's `concepts/`, even if there is only one. Keep presentation variations and earlier versions of the same recognizable mark under the concept's `treatments/` directory. Give substantially different visual ideas their own concept. Keep essential project-wide files at the project root.
- Each treatment has `master/`, `prompt.txt` and `exports/{favicon,png,svg,webp}/` with `exports/manifest.json`. Keep exact generation prompts when available; identify historical provenance summaries honestly.
- Each project has `index.html`, `brief.json`, `validation.json`, `concepts/`, and a browser-captured `comparison.png` when it has multiple concepts.
- Preserve approved master bytes. A new material, color, or version of the same mark gets a separate treatment ID. Compare reference-based treatments to the original silhouette before grouping them.
- `selected`, `alternative`, `exploring` and `starter` are distinct states. Spotlight is only a preview; it never approves a logo. Record selection only from the user's instruction. A project may have one selected concept and that concept must identify exactly one selected treatment.
- Rendered PNGs, raster-backed SVGs, editable vector paths and actual 3D scenes are different deliverables. Label them accurately. Do not silently replace a selected render with an approximate vector.

```mermaid
flowchart LR
    Brief[Discover brand and read brief] --> Design[Develop or refine concepts]
    Design --> Treatments[Choose requested treatments]
    Treatments --> Master[Preserve masters and prompts]
    Master --> Exports[Export and inspect]
    Exports --> Build[Build shared pages and dashboard]
    Build --> Review[Browser checks and comparison capture]
    Review --> Check[Validate files and report limits]
```

## Use the maintained tools

Run the installed `ldlabs` commands against your active workspace. `--root <path>` lets you select an isolated workspace.

```sh
ldlabs new-project NewProject --name "New Project"
ldlabs new-concept NewProject 01-first-study --name "First Study" --treatment flat --source /path/to/flat.png
ldlabs new-treatment NewProject 01-first-study --treatment 3d --source /path/to/3d.png
ldlabs build
```

Complete the actual brief, rationale and prompt after import. `new-concept` creates a concept with the supplied treatment (Flat by default). `new-treatment` adds another treatment from its own PNG. Use `--treatment-id` for another version of the same type. These tools import artwork and produce exports. The generation defaults apply to the creative request, and approval requires the owner’s explicit decision.

`build` regenerates root/project HTML, the registry and shared assets from the local templates. Run it after adding projects, editing briefs, changing concept assets or modifying templates. It marks verification pending when inputs change. Do not hand-edit generated HTML or the generated registry.

In the source repository, use `scripts/review.cjs` to exercise the browser and capture comparisons, then run `workspace.py check`. These two helpers are repository tools. See the validation reference for environment flags and dependencies. Record the checks actually performed.

## Preserve scope

Operate on the requested logo workspace. Reading the source project's rules, design tokens and code is useful for discovery; changing that project's application files, dependencies, branding or deployment is a separate task. Keep shared UI consistent through the templates rather than forking project-page implementations.
