# Editable Kdenlive timelines

Install the \`kdenlive\` profile and place the graded video, alpha overlays, and music in stable locations. Build a timeline from the workspace and open it in Kdenlive.

\`\`\`sh
cleoedits run skill-script -- kdenlive_builder.py --aroll pipeline/work/cut.mp4 --out pipeline/work/edit.kdenlive
cleoedits run kdenlive -- pipeline/work/edit.kdenlive
\`\`\`

Add \`--overlay\`, \`--music\`, and vertical dimensions such as \`--width 1080 --height 1920\` as needed. Repeat \`--aroll\` to assemble multiple clips. Projects retain absolute paths to the input media. Save a separate project file for any agent-generated revision to preserve manual edits.

On Linux, \`cleoedits doctor kdenlive-appimage\` checks the optional AppImage renderer. Set \`KDENLIVE_APPIMAGE\` if needed and run \`cleoedits run melt -- --check\` before rendering. Specify the exact inclusive output frame range and verify the first and last frames with FFmpeg. Elsewhere, use Kdenlive's Render dialog.
