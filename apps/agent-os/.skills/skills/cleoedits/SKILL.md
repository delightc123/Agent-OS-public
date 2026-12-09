---
name: cleoedits
description: Edit, caption, render, or assemble video with the CleoEdits CLI and its local workspace, including talking-head cuts, product demos, motion graphics, audio cleanup, and Kdenlive timelines.
---

# CleoEdits

Use the CleoEdits CLI and its workspace for this workflow.

In an installed workspace, use `cleoedits workspace` to find the workspace. In a development checkout, work from the repository root and run the bundled helpers under `.agents/skills/cleoedits/scripts/` with the checkout's tool environments. Read the active workspace's `AGENTS.md` for input and output locations. Use `cleoedits tools` to pick a profile, `cleoedits doctor <profile>` to check readiness, and `cleoedits install <profile>` when the user selects that workflow. Run `cleoedits run <tool> -- --help` before invoking an unfamiliar tool.

## Choose the editing workflow

| Task | Reference |
| --- | --- |
| Rough cuts, color grades, transitions, and compositing | [FFmpeg and reel effects](references/ffmpeg-and-reels.md) |
| Noise reduction, offline narration, and cloud voice | [Audio workflows](references/audio-clearervoice-elevenlabs.md) |
| Code-generated product demos and React motion graphics | [Remotion workflows](references/remotion-workflows.md) |
| Kinetic typography, HTML animation, and alpha overlays | [HyperFrames workflows](references/hyperframes-workflows.md) |
| Capture a product walkthrough and time zooms | [Playwright capture](references/playwright-demo-capture.md) |
| Choose easing, staging, and overlay animation | [Motion design](references/motion-design-pipeline.md), [motion timing](references/motion-taste-emil.md) |
| Break down a reference edit | [Reference video analysis](references/ffmpeg-and-reels.md#reference-video-analysis) |
| Editable multitrack timelines and headless preview renders | [Kdenlive workflows](references/kdenlive-cli-and-mcp.md) |

## Prepare, render, and verify

1. Identify the requested output, input media, target aspect ratio, and any caption or timing needs. Probe the source with `cleoedits run ffprobe -- <arguments>`. Keep original paths intact.
2. Create a job folder under `pipeline/work/` for intermediates. Use FFmpeg for routine trimming and mixing, Auto-Editor for silence cuts, or WhisperX for word-aligned timing. Choose a generator only when the edit needs code-built visuals.
3. Use `cleoedits run skill-script -- <relative-script-path> <arguments>` for bundled skill helpers. Pass paths within the skill's `scripts/` directory. Render overlays with alpha when the next stage needs transparency.
4. Use `pipeline/exports/` for final renders. Check duration, resolution, audio, title-safe positioning, and frames at cuts or transitions. When delivering a Kdenlive project, preserve its linked media and any existing timeline edits.

Keep media local by default. Identify the provider and check whether the user has authorized the upload and any paid generation before calling a cloud service.
