# Remotion workflows

Install the \`remotion\` profile. The runner executes from \`generators/remotion/\`.

\`\`\`sh
cleoedits run remotion -- compositions src/index.ts
cleoedits run remotion -- studio src/index.ts
cleoedits run remotion -- render src/index.ts CleoEditsStarter ../../pipeline/exports/starter.mp4
\`\`\`

Create compositions under \`src/\` and register them with unique IDs. Drive animation with \`useCurrentFrame()\`, \`interpolate()\`, and \`spring()\` using the composition FPS. Wait for any media and font assets to load before rendering. Use the \`Caption\` type from \`@remotion/captions\` for aligned words, with times in milliseconds.

For UI walkthroughs, pass the capture's \`zoom_cues.json\` as props and interpolate crop, scale, and focus toward the captured bounding boxes. Use a short preview to confirm timing before rendering the full sequence.
