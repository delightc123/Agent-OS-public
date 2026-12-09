# HyperFrames workflows

Install the \`hyperframes\` profile and use the starter in \`generators/hyperframes/index.html\`. Use the engine CLI argument help for available formats and render options.

\`\`\`sh
cleoedits run hyperframes -- check --json
cleoedits run hyperframes -- preview
cleoedits run hyperframes -- render . --format mov -o ../../pipeline/work/overlay.mov
\`\`\`

The runner executes from \`generators/hyperframes/\`. Put additional compositions in subfolders and give the engine a relative path to that composition. MOV output supports transparent ProRes overlays. Inspect the rendered alpha channel before compositing.

Declare a root composition ID, canvas dimensions, and duration. Give timed items the \`clip\` class and start and duration attributes. Register a paused GSAP timeline under the matching ID in \`window.__timelines\`. Animate inner elements using transforms or opacity, use deterministic frame timing, and keep media paths relative to the composition. Use \`snapshot --review\` for a quick visual check.
