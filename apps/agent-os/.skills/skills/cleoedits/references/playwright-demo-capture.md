# Playwright product demo capture

Install the \`capture\` profile and record a walkthrough of a page you have permission to capture.

\`\`\`sh
cleoedits run record-demo -- http://localhost:3000 --out-dir pipeline/work/demo
\`\`\`

The recorder saves a browser video and timing cues in the chosen directory. Adapt the action sequence in \`pipeline/scripts/record_demo.py\` for the real walkthrough. Leave natural pauses between actions and capture at the delivery canvas size when possible. Inspect the recording before sharing and crop out any sensitive interface regions. For zoomed walkthroughs use the timestamps and bounding boxes in the output cue file.
