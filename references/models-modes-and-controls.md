# Models, creation modes and controls

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

Use this chapter for new generations and controlled comparisons. Values below are descriptions or explicitly labeled test starting points; no numeric setting is claimed to be optimal for all music.

## Selecting a route

**Simple mode in v6** accepts more than an ordinary genre sentence. The official FAQ describes combining text with songs, playlists, uploaded audio, images and video, with the system selecting an appropriate creation workflow. Use it for natural-language intent and multi-input exploration. A complex input is not proof that every requested transformation will be isolated or exact. [v6-faq](source-register.md#v6-faq)

**Custom/Advanced creation** separates the musical direction from supplied lyrics and exposes additional controls. Older documentation calls this Custom; current screens and tutorials may use Advanced. Do not invent a second product simply because labels differ. For a carefully specified song package, separate fields reduce ambiguity and make revision easier. [own-lyrics](source-register.md#own-lyrics) [simple-mode](source-register.md#simple-mode)

**Studio** is the route when the deliverable is a project: multiple parts, editable notes, recording, time-based effects or controlled arrangement. A rendered music track is not equivalent to the editable project that produced an arrangement. [studio-overview](source-register.md#studio-overview)

Proposed model selection: start with a mini sketch when access or exploration cost dominates; use v6 as the first controlled candidate on a paid plan; compare v6-wild for a deliberately exploratory alternative. Keep the musical brief unchanged for a model comparison. Do not simultaneously change model, lyrics and sliders and then attribute the result to the model.

## Controls that must not be conflated

| Control | Documented role | Production interpretation |
|---|---|---|
| Variety | Can rewrite the style prompt before generation; zero is the documented route for retaining control of supplied tags | A prompt-transformation variable, not simply audio randomness. Preserve the effective text where visible. |
| Weirdness | Moves between safer and more chaotic behavior; the original guide calls 50% normal | An exploration parameter. “Normal” is not a calibrated quality optimum for every v6 task. |
| Style Influence | Adjusts adherence to the style description | Compare only after resolving contradictions inside that description. |
| Audio Influence | Appears in audio-conditioned creation | Retention of a reference and successful transformation can compete; listen for both. |
| Max Mode | Uses additional compute/credits to improve consistency; highlighted for longer songs, faithful covers and style transfer | A paid experiment, not a guarantee and not a post-generation quality switch. |
| Duration | A target-duration control announced in the application | A request constraint whose current range and behavior should be inspected in the active UI. |
| Remaster Variation | Subtle, Normal or High | A separate edit-strength choice, not Variety and not Weirdness. |

Sources for the table: [v6-faq](source-register.md#v6-faq) [creative-sliders](source-register.md#creative-sliders) [release-notes](source-register.md#release-notes) [remaster](source-register.md#remaster)

There is no verified universal v6 recipe such as “Weirdness 20, Style 90, Audio 70.” For a controlled test, record the displayed defaults, keep them fixed, and change one meaningful control. With sliders that expose a 0–100 range, a coarse low/middle/high comparison can be more informative than guessing a one-point optimum. Use actual available values and capture any interaction with references or identity tools.

The exact Max Mode price multiplier was **not established from the primary pages reviewed**. A community reference states a multiplier, but that does not replace the action dialog or a current official tariff. Likewise, this corpus does not hard-code community-reported style/lyrics character caps as authoritative v6 limits. [band-manager-strategies](source-register.md#band-manager-strategies)

## Exclude and positive direction

Use the native Exclude field for unwanted style elements, instruments or vocal characteristics. Put the desired alternative in the main direction: a single dry lead rather than an elaborate paragraph repeatedly naming unwanted choirs. This reduces ambiguity. The stronger folklore claim that Suno always ignores every negation in a style prompt is not established here. [exclude](source-register.md#exclude)

A useful proposed allocation is: **Styles says what to make; Lyrics says what to sing; Exclude says what to avoid; references say what to retain; native controls govern the current operation.** Do not place administrative instructions, source notes or evaluation criteria in the lyrics field unless they are intentionally part of the performance.

## Duration and structure

All three current music variants are documented as capable of generating **up to eight minutes in one generation**. This is a ceiling, not a default length, an exact-duration contract, or the maximum length of an uploaded reference. Extend is a separate route for continuing a song. [song-duration](source-register.md#song-duration)

For a hard delivery limit, compose with margin and perform the final timing check on the actual audio. A written ending tag cannot substitute for a measured file duration. A longer file is not fixed by deleting visible lyric text after generation.

Proposed planning calculation for steady meter:

`duration_seconds = bars × beats_per_bar × 60 / BPM`

At 92 BPM in 4/4, 64 bars occupy about 167 seconds. This is arithmetic for a planned arrangement, not a prediction that Suno will produce exactly 64 bars. A 4-bar intro, two 12-bar verses, three 8-bar choruses, an 8-bar bridge and a 4-bar outro total 64 bars. Include any count-in, pickup, held ending or reverb tail in delivery QA. Beat units matter in compound meter; specify whether tempo counts quarter notes or dotted quarters.

## Repeatability without an exposed seed

Do not promise identical regeneration from identical text. No supported deterministic seed-setting interface was verified in this research. Capture model, date, full inputs, reference IDs, native controls, personalization and effective prompt, then compare a small batch. “Same settings” gives a reproducible **test condition**, not an identical waveform.

For a creative exploration, keep a primary interpretation and one deliberately different interpretation. For a diagnostic test, keep only the intended experimental variable different. The two workflows answer different questions and should not be mixed.
