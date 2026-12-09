# FFmpeg edits, rough cuts, and reel effects

Probe inputs and decide on the output aspect ratio and delivery format before cutting. Use \`cleoedits run skill-script -- ffmpeg/probe.py --help\` and the same form for the other bundled FFmpeg helpers. For cut, fit, color, captions, loudness, and contact sheets see \`cut.py\`, \`fit.py\`, \`color.py\`, \`caption.py\`, \`loudness.py\`, and \`look.py\`. JSON format presets are in \`../assets/ffmpeg_templates/\`.

| Workflow | Profile and runner |
| --- | --- |
| Fast silence cuts | \`quick-cuts\`, then \`cleoedits run auto-editor -- --help\` |
| Transcript | \`transcription\`, then \`cleoedits run skill-script -- reel_effects/words.py pipeline/raw_footage/take.mp4\` |
| Aligned word timestamps and retake cuts | \`word-captions\`, then \`cleoedits run whisperx -- --help\` and \`cleoedits run whisper-cut -- --help\` |
| Talking-head effects | \`reel-effects\`, then \`cleoedits run skill-script -- reel_effects/fx.py --list\` |
| Face tracking effect | Install \`reel-effects\` and \`reel-tracking\` |

For speech-timed effects, select \`transcription\` and correct the generated words JSON before the effect pass. Preview representative frames with the effects runner's \`--still\` option.

Use \`ffmpeg -encoders\` to check the available output codecs. If \`libx264\` is missing, check for \`libopenh264\` or install an FFmpeg build with the required encoder. For stabilization, measure drift on a downscaled sample and use the \`vidstabdetect\` then \`vidstabtransform\` passes when available. Match colors by comparing equivalent regions between the reference and source.

## Reference video analysis

Use a local reference or media you have permission to download. Create a contact sheet and use the scene and audio timing estimates to draft a storyboard.

```sh
cleoedits run skill-script -- ffmpeg/scenes.py pipeline/references/reference.mp4 --sheet pipeline/work/reference-scenes.png
```

Check the detected cuts against the sheet and note where graphics, sound cues, motion, and color shifts occur. Use your own material for the proposed edit. In a development checkout, run the same helper from `.agents/skills/cleoedits/scripts/ffmpeg/scenes.py`.
