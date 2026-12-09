---
title: Design workflow
description: Logo discovery, treatment generation, inspection and provenance.
date: 2026-11-16
category: guide
tags: [logo-production, treatments, workspace]
author: "Logo Design Labs"
status: active
---

# Design workflow

## Discover before drawing

Read the source project's applicable `AGENTS.md`, design rules and actual palette. Inspect supplied sketches or selected renders. Verify what the product does, who uses it and which visual surfaces actually exist. Do not describe a scaffold as an implemented website. Treat researched facts separately from proposed symbolism.

For an open brief, develop distinct ideas tied to the product's job, not only material/color variants of the same generic mark. Give each a name, rationale and comparison criteria. Give each concept the Flat and 3D treatments by default, or use the set the user requests. The [treatment guide](treatments.md) explains the available choices and their uses. A selected direction can acquire color or material treatments while retaining its original master.

## Choose a route

**Editable vector:** author closed Bézier paths or use a vector editor. Render and inspect proportions, negative space, termini, weight and small-size clarity. Keep the source SVG. Decorative gradients can suggest depth but do not create a 3D scene.

**Image-generated study:** use an available native image tool. For reference edits, inspect and attach the selected image; lock the silhouette, terminals, proportions and framing, then change only requested attributes. Request real transparency when appropriate. Save the full returned source and exact prompt under that treatment. Avoid a contact sheet as the master; use separate masters and assemble the review page from them.

After generation, inspect on light/dark and checkerboard surfaces. Alpha range alone does not prove a clean cutout. Examine spill, disconnected pixels, fringe and counter transparency. A bounded cleanup retry can be useful; preserve earlier studies and stop claiming improvements if inspection does not support them. Generated edits can drift and may need reconstruction for exact geometry.

**Faithful render exports:** resize/encode the selected PNG to preserve its appearance. An SVG embedding that PNG is a raster-backed wrapper, not editable vector geometry or a new resolution-independent master.

**True 3D:** when requested and tools exist, derive an editable scene from approved geometry, retaining the mesh/curves, material, camera and lighting. Do not claim an image-generated PNG contains an editable 3D object.

## Record provenance

For generated work, `prompt.txt` contains the actual prompt and reference identity. For authored vectors, it contains the design brief and construction method. For old assets whose prompt is unavailable, explicitly call it a provenance summary. Never invent an exact historical prompt. Preserve original approved files and selected-vs-alternative states.

Use image generation for image edits when that tool is available and required by the active tool policy. Export resizing and encoding are ordinary production operations; do not silently substitute recoloring or geometry edits for a requested generation workflow.

When an editable interpretation and a selected render differ, preserve the render as the recorded selection. Keep exact historical prompts and artwork inside their treatment folders.

```mermaid
flowchart LR
    Evidence[Verified project and visual sources] --> Idea[Distinct design idea]
    Idea --> Treatment[Requested treatments]
    Treatment --> Route{Production route}
    Route --> Vector[Editable paths]
    Route --> Render[Generated material study]
    Route --> Scene[Editable 3D scene]
    Vector --> Inspect[Inspect shape and small sizes]
    Render --> Inspect
    Scene --> Inspect
    Inspect --> Record[Preserve master and provenance]
```
