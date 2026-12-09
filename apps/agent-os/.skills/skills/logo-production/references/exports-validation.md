---
title: Exports and validation
description: Treatment exports, browser checks and file verification.
date: 2026-11-16
category: guide
tags: [logo-production, treatments, workspace]
author: "Logo Design Labs"
status: active
---

# Exports and validation

## Export tools

`export_logo.py` requires Pillow. It preserves source bytes, adds transparent square padding when needed, and encodes resized PNG/lossless WebP at 16, 24, 32, 48, 64, 128, 180, 192, 256, 512 and 1024 px. It also writes a 16/32/48 px ICO, touch/PWA icons, a web manifest, a raster-backed SVG and a source-hashed export manifest.

```sh
python .skills/logo-production/scripts/export_logo.py --source projects/Brand/concepts/01-study/treatments/flat/master/logo.png --out projects/Brand/concepts/01-study/treatments/flat/exports --name "Brand"
```

A real vector companion may be supplied with `--vector-source <master.svg>`; the helper copies it to `exports/svg/logo.svg` and rejects embedded image elements. Set the treatment's `svg` path and `svg_type` accordingly. This does not prove visual correspondence: inspect the vector beside the PNG. Never advertise upscaled pixels as new detail. Do not regenerate approved artwork just to satisfy naming conventions.

`manifest.json` records source hash/dimensions, processing, SVG type, sizes and files. Each treatment owns its complete export kit. Keep the original art and any editable source in `master/`. Retain additional deliverables such as ASCII text or animation in the relevant treatment and include them in its file inventory when distributed. `brief.json` describes the brand and decisions. `validation.json` records what was actually checked. None of them is a replacement for the master or for visual judgment.

## Validation order

1. Complete exports and briefs; run `workspace.py build`.
2. Run the browser helper to exercise controls and capture comparisons. It requires an existing Playwright package/browser; it does not install or download them.
3. Run `workspace.py check` to verify the registry, folder layout, dimensions, decodes, SVGs, ICO sizes, master hashes, manifests and active page assets.
4. Inspect the dashboard and comparison screenshots visually. Check the native-size samples, edge finish, selected labels and whether the design idea is recognizable.

```sh
node .skills/logo-production/scripts/review.cjs --root /absolute/path/to/Logo-Design-Labs --playwright /path/to/installed/playwright --browser /path/to/chrome
python .skills/logo-production/scripts/workspace.py check
```

If Playwright is locally resolvable, omit `--playwright`. If its browser is installed in the normal location, omit `--browser`. Python's file checker needs Pillow; scaffold/build use only the standard library. PySide6 is an optional SVG renderer used in the historical workflow and starter production, not needed to browse the workspace. Install nothing globally without authorization.

The browser helper tests dashboard search/filtering and project navigation; image decoding; background, treatment navigation, spotlight, favicon-link and size controls; independent brand accents and fixed neutral page/panel/text tokens; rendered links; 1440/768/390 px layout; and JavaScript/console errors. It captures multiple-concept comparison PNGs, and `dashboard.png`. These tests check favicon URL changes, not browser-chrome rendering of the actual icon. Review native-size samples separately.

`build` sets verification pending when the page, shared assets, master or export manifest changes. Do not reuse an earlier passed record as proof of a changed page. Browser results identify their viewport/check scope and timestamp; do not invent pass statuses when checks were skipped. A passing decode or alpha range does not mean a generated cutout is clean.

Keep all logo masters and user selections unchanged during validation. No ZIPs by default. Publishing or applying these logos to the source applications is outside this local preparation workflow.

```mermaid
flowchart LR
    Files[Master and exports] --> Build[Generate pages]
    Build --> Browser[Controls and responsive checks]
    Browser --> Capture[Comparison PNG and screenshots]
    Capture --> Check[File and registry validation]
    Check --> Human[Visual review and honest handoff]
```
