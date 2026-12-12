# Sounds, Speech and non-song audio

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

## Sounds is a distinct task surface

The Sounds feature is described as experimental and intended for sound effects, instrumental samples and ambience. It offers **One Shot** and **Loop**, with optional BPM/key direction, and produces two candidates. Precise prompts about an audible object or event are preferable to vague scenic words that may turn into music. Duration, isolation and loop behavior remain things to check. [sounds](source-register.md#sounds)

A proposed one-shot brief contains source/material, action, attack, decay, environment and exclusions. Example: “One dry wooden block strike, firm attack, short natural decay, close perspective.” A loop brief contains pulse, role, texture and continuity. Example: “A restrained shaker pattern on a steady pulse, consistent timbre, small variations, suitable for repetition.” These are hypotheses to audition, not guaranteed isolated stems.

## Sample quality criteria

For a one-shot, check leading silence, attack definition, intended tail, absence of unrelated events and playback level. For a loop, check actual tempo, bar length, downbeat, continuity, stereo behavior and whether the end contains an obvious ending gesture. Measure the file and test the seam. BPM in a prompt is not a guarantee that the loop is grid-locked.

For ambience, describe constituent sounds rather than only a place name. Specify whether any speech should be intelligible; when privacy matters, avoid supplying private conversations as references. An environmental recording used as input needs the same permissions review as music.

When the task requires a truly isolated part, distinguish a generated sample from a part extracted from an existing mix. Use the appropriate separation workflow instead of assuming the model will omit every surrounding instrument.

## Speech beta

Speech was announced on October 1 as a public beta producing spoken material together with original musical accompaniment. Suno describes use cases such as poems, stories, meditations and dramatic readings, and explicitly warns about accent drift and exaggerated pauses. [speech-launch](source-register.md#speech-launch)

The public Speech application endpoint redirected to a sign-in page during this research. Consequently, this corpus does **not** certify the exact script character cap, duration cap, voice selector, background-music toggle, credit tariff, available export formats or identity-feature compatibility in an authenticated account. Third-party reports are not promoted to verified UI contracts. [speech-ui](source-register.md#speech-ui)

## Proposed Speech workflow

Separate the **canonical script**, **delivery direction**, **music direction** and **timing requirement**. Use prose intended for speech rather than a song lyric sheet full of chorus labels. Place required names, numbers and disclaimers in the script itself. If the active UI offers separate script and style fields, populate them according to their displayed purpose; do not infer unavailable fields.

Start with a short representative passage containing the hardest pronunciation and the intended emotional range. Listen for exact words, language, accent, cadence, breaths, long pauses and music masking. Only after the short passage is acceptable should the longer script be attempted. For exact duration, plan an editorial finishing pass rather than relying on a descriptive request alone.

## Boundary between spoken music and Speech

A rap verse, spoken-word musical performance, chant, narration over a score and dry voiceover are different deliverables. Choose based on the required result. For a song with a small spoken introduction, the music workflow may be sufficient. For a script-first narration, Speech is the relevant starting point. A deliberately musical spoken-word piece can reasonably be compared across both, with the intended rhythm and word accuracy scored separately.

Do not promise precise two-person dialogue routing, SSML support, phoneme tags, voice cloning or speech-only export without a verified feature surface. The future skill should support an “inspect current Speech controls” branch and clearly distinguish unsupported requests from unverified ones.

## Adjacent deliverables

The same planning method can serve jingles, sonic logos, podcast beds, transitions, game cues, alert sounds, trailers, meditations, karaoke backing and instrumental studies. These are **production use cases**, not claims that Suno has a dedicated button for each one. Select the smallest suitable native operation and define an objective acceptance test for the file.
