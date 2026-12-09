---
title: Review system
description: Project dashboard, treatment navigation and shared preview behavior.
date: 2026-11-16
category: guide
tags: [logo-production, treatments, workspace]
author: "Logo Design Labs"
status: active
---

# Review system

Use the shared review structure across projects. Run `ldlabs build` to generate the dashboard, project pages and shared assets.

Every dashboard and project page uses the same fixed black/charcoal canvas (`#121212`), panel (`#181818`), art surface (`#1e1e1e`), border (`#3c3c3c`), body text (`#eeeeee`) and muted text (`#a3a3a3`). These are invariants, not project overrides. The type stack is Arial/Helvetica/system sans for prose/headlines and system monospace for labels. Responsive rules, card geometry and interaction patterns stay shared. Only accent text, controls, artwork and palette swatches express project colors. Project accents, palette, imagery, brand voice and narrative come from its own brief. The root dashboard takes only its accents from the LogoDesignLabs brief, currently Ink & Amber. Never tint its page or card backgrounds to match a brand. Shared CSS has neutral fallback accents, and scaffolding creates neutral provisional projects. Never copy one project’s brand colors into global defaults. A selected identity is data, not a different page template.

## Dashboard

Show project previews, names, actual purpose, concept and treatment counts and selected/exploring state. Search and status filters must work, including an empty state. Every project card goes directly to its review page. The dashboard uses the LogoDesignLabs starter mark, stored in its own project, rather than reusing a client project's mark.

## Project page

Use a brand headline and spotlight image, concise purpose/voice, side-by-side concept cards, color/evidence section and source/delivery notes. Each concept has one card. Its default treatment appears first. Cards with multiple treatments show previous and next arrows and a current treatment label. The preview, treatment status, actual 16/32/48 px samples, Master PNG, accurate SVG label, favicon, manifest and sized downloads follow the visible treatment. Cards with a single treatment show its label without navigation arrows.

Project and concept cards offer Open folder and Copy path. Concept-card folder actions target the treatment on display. Native links use the local `ldl-folder` handler. If clipboard access is denied, the page displays the selected path for manual copying.

Background controls switch concept surfaces between the fixed neutral dark art surface, light and transparency grid. Spotlight previews the visible treatment in the hero and updates its download and favicon link. Switching the treatment on a spotlighted card also updates that preview. Neither action changes recorded approval. Keep project and dashboard navigation clear. Preserve reduced-motion behavior, semantic headings, labeled controls, pressed states and visible keyboard focus.

A single-concept project uses the same page pattern and a single card, without creating a redundant comparison image. A new empty project gets a clear empty state. Multiple-concept projects require `comparison.png`, captured with the default treatments from the actual `#directions` region in the browser.

Pages embed JSON at build time and use relative paths, so the normal interface works both through local HTTP and by opening `index.html` directly. No external fonts, runtime API, installed server, hosted publication or build framework is necessary.

```mermaid
flowchart LR
    Briefs[Editable project briefs] --> Builder[workspace.py build]
    Templates[Shared page CSS and JS templates] --> Builder
    Builder --> Dashboard[Root project navigation]
    Builder --> Reviews[Consistent brand review pages]
    Reviews --> Capture[Browser comparison capture]
```
