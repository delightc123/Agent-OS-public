---
title: Logo treatment guide
description: Standard treatment choices, artwork requirements and recommended uses for Logo Design Labs.
date: 2026-11-27
category: guide
status: active
tags: [logo-production, concepts, treatments]
author: Codex
---

# Logo treatment guide

A concept is the recognizable artwork direction. A treatment applies a different presentation to that direction, such as a change of depth, material, color, or medium. Judge the silhouette, negative space, and distinctive details before putting two studies on the same card.

## Choose treatments for the brief

Use **Flat** and **3D** as the standard pair for new generation requests. A request for five concepts means five distinct visual directions, each with that pair unless the user chooses a different set. If the user asks for just one treatment, a different combination, or a treatment for an existing concept, follow that scope. Keep existing projects faithful to their available artwork and preserve any recorded selections.

| Treatment | What it changes | Where it helps |
| --- | --- | --- |
| **Flat** (`flat`) | Simplified shape with solid colors or restrained gradients | App icons, favicons, interface marks, print and everyday use |
| **3D** (`3d`) | Depth, materials, lighting, bevels or reflections | Launch graphics, splash screens, large artwork and promotional use |
| **Monochrome** (`monochrome`) | A one-color version, such as black, white or a brand color | Small icons, engraving, stamps and limited-color print |
| **ASCII** (`ascii`) | The mark interpreted through plain text characters | CLIs, terminals, README files and developer branding |
| **Outline** (`outline`) | The mark drawn with strokes and open space | Interface icons, diagrams and lighter brand accents |
| **Animated** (`animated`) | The mark transforms or moves over time | Product intros, motion graphics, video and splash screens |
| **Textured** (`textured`) | Grain, ink, chalk, stipple or other surface finishes | Posters, campaigns and expressive brand artwork |
| **Illustrated** (`illustrated`) | A more pictorial or hand-rendered presentation | Editorial artwork, campaigns and larger placements |
| **Other** (`other`) | A named finish outside the standard types | Special briefs and older studies whose type is unclear |

## Prepare each treatment

- Give each treatment its own folder at `concepts/<concept-id>/treatments/<treatment-id>/`. Put preserved artwork in `master/`, exact prompt or provenance in `prompt.txt`, and delivery files in `exports/`.
- Use a transparent PNG for the shared preview and standard exports. Keep meaningful native assets alongside it, such as the actual ASCII text, animation or editable scene, when those files exist. Make delivery assets discoverable in the treatment folder and manifest.
- Distinguish a 3D-looking raster render from an editable 3D scene. Label SVG exports according to whether they contain editable vector paths or embed raster artwork.
- If you revisit a material or color, keep the previous master and assign a new treatment ID, such as `3d-blush`. Use a new concept if the underlying idea or shape changes substantially. A generated study can drift from its reference, so describe any meaningful differences.
- Import only artwork you have. A command that imports an existing PNG produces that treatment's kit. It does not synthesize missing artwork.

```text
One logo idea
  ├── Flat → master, prompt, exports
  └── 3D   → master, prompt, exports
```
