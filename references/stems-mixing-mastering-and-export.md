# Stems, mixing, mastering and exports

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

## Select the right separation task

The advanced separation guide distinguishes **Auto Split**, **Split from Mix**, and **Advanced Split**. Auto can produce up to twelve parts. Split from Mix targets a selected part plus the remaining mix; Advanced exposes a broader instrument selection. The documented access is Auto/Split from Mix on Pro and the advanced mode on Premier. The selected instrument may be absent, mislabeled or poorly isolated. [advanced-stems](source-register.md#advanced-stems)

The guide lists 50 generation credits for Auto and paired extraction pricing around 20 credits for targeted extraction; its per-stem/per-extraction wording requires checking the current confirmation dialog. Do not request a nonexistent instrument on the assumption that failure cannot cost credits. The separate budget chapter keeps those costs distinct from song-download allowances. [advanced-stems](source-register.md#advanced-stems)

Proposed separation test: audition the target alone, the complement alone and their combination. Check bleed, missing attacks, phasey texture, vocal remnants and low-frequency consistency. Keep the original mix muted when auditioning replacement stems; otherwise duplicate playback can hide defects or inflate level.

## Mixing is not prompt escalation

Once an arrangement is accepted, diagnose the signal path. If the lead is quiet, determine whether its level is low, another instrument masks it, reverb makes it distant, or the performance itself is unclear. Those causes suggest different interventions. Regenerating a good composition because of one balance problem may sacrifice more than it fixes.

A proposed minimal mix pass is: establish static levels, check mono, address obvious competition, stabilize only the necessary dynamics, add space deliberately, and automate section-specific adjustments. Compare at matched playback levels. Check headphones and a small speaker when available; document the monitoring limitation when only one device was used.

## A useful mastering boundary

A style prompt containing “mastered,” “radio-ready,” a sample rate, or a loudness number does not prove a measured mastering result. Keep composition/generation quality separate from the final technical delivery. No universally correct loudness target is specified in this corpus: use the actual destination's current requirements and the artistic objective.

Proposed final checks include peak behavior, clipping, loudness consistency, stereo/mono behavior, unwanted low-frequency energy, noisy silences, truncated tails and encode artifacts. Measure an exported file, not merely the source playback. Changing an MP3 container to WAV does not reconstruct information lost in the original encode.

## Export surfaces

The current download-format page distinguishes MP3, paid-plan WAV on web, available video downloads, separated stems where present, and Studio MIDI. Availability depends on plan and surface. [download-formats](source-register.md#download-formats)

Studio's export guide documents full arrangement, selected time range and multitrack exports, plus individual audio-clip WAV downloads and a Get MIDI operation with a documented 10-credit charge. These outputs solve different delivery problems: a stereo mix is not an aligned stem package, and MIDI is not an audio master. [studio-export](source-register.md#studio-export)

The Studio 2.0 launch advertises 32-bit/48 kHz exports and unlimited Studio multitrack/stem exports. The introduction also mentions MP3, whereas the newer Studio export help says its audio exports are WAV. Inspect the current export dialog and exported file metadata before claiming a format is available in a particular path. [studio-launch](source-register.md#studio-launch) [studio-overview](source-register.md#studio-overview) [studio-export](source-register.md#studio-export)

## Proposed export checklist

Establish the destination, selected arrangement version, range, stereo/multitrack/MIDI requirement, desired tail behavior and naming scheme. Confirm all intended tracks are enabled and unwanted source duplicates are muted. Export a candidate, reopen it, inspect file duration and format, and listen to the beginning, critical edits and ending.

For stems, use a common time origin and equal intentional range. Keep silent lead-ins needed for alignment. Include tempo, meter, key if known, role names, dry/wet status and whether effects/automation are printed. Do not call a stem “dry” merely because no additional effect was inserted: source audio may already contain reverb.

For MIDI, include notes, tempo context and an audio reference when useful. Verify transcription errors before presenting it as a composition score. For a loop, test at least three repetitions across the seam and inspect any click or double attack. For a short cue, measure the actual duration against the required tolerance.

## Export packaging and provenance

A proposed delivery folder contains the approved mix, requested alternates, requested stems/MIDI, canonical lyrics, production notes, source lineage and the permission/download record. Do not include rejected takes unless the user asks or they serve a documented handoff purpose. Do not remove provenance metadata to conceal the use of AI.

One song counts as one download under the current help: repeated formats, existing stems and redownloads of that same song do not consume additional song-download allowance, and failed/interrupted downloads are not supposed to count. Newly edited versions may have different identities; the precise identity/accounting edge case was not established here. [download-counting](source-register.md#download-counting)

Record a mismatch between policy and an account display as a support issue, not as a new universal tariff. Keep the song IDs and screenshots of the relevant action, but never record authentication secrets in the production log.
