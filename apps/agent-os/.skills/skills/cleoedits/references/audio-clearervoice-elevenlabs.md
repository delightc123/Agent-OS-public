# Audio cleanup and narration

Use FFmpeg to apply a high-pass filter, suppress steady noise, and normalize dialogue. Listen to a short before-and-after sample and measure loudness on the final export.

\`\`\`sh
cleoedits run ffmpeg -- -i pipeline/work/dialogue.wav -af 'highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11' pipeline/work/clean.wav
\`\`\`

For model-based speech enhancement, select \`clearervoice\` and run a Python script with \`cleoedits run python -- --profile clearervoice path/to/script.py\`. Instantiate \`ClearVoice(task="speech_enhancement", model_names=["MossFormer2_SE_48K"])\`. Let ClearerVoice download its weights on first use.

Select \`kokoro\` for local narration. Run a Python script in that profile using \`KPipeline(lang_code="a")\` and write each generated audio segment at 24 kHz. For Edge TTS, choose \`edge-tts\` and use \`cleoedits run edge-tts -- --help\`. For ElevenLabs, choose \`elevenlabs\` and set your own \`ELEVENLABS_API_KEY\` in the environment. Use cloud services with the user's approval and confirm rights for voice cloning.
