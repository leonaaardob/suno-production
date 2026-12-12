# Studio: arrangement, recording and contextual Chat

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

## Access and environment

Studio 2.0 is a Premier feature. Suno recommends Chrome; Safari does not expose the documented Web MIDI workflow. The overview specifies a desktop/laptop/tablet environment, at least 768 pixels of screen width, 4 GB RAM and a CPU with SIMD support. It does not support conventional VST/Audio Units hosting or direct DAW synchronization. [studio-overview](source-register.md#studio-overview)

A phone app that can create songs is not proof that the complete Studio environment runs on a phone. Account-specific browser behavior and audio permissions still need inspection. Keep ordinary creation, mobile listening and Studio production distinct.

## A production session is a graph, not one song file

The proposed session model contains source assets, audio and MIDI tracks, clip ranges, candidate takes, committed decisions, effects, automation, arrangement versions and exports. A song page is only one possible output from that graph. Store accepted source material before experimenting with generated replacements.

Before creating parts, set the musical frame: intended tempo, meter, key if meaningful, section markers, reference role and delivery duration. Identify what is allowed to drift. A looser live groove and a tightly looped dance stem require different acceptance criteria.

## Contextual Chat

Studio Chat can use selected tracks/clips and project context to generate audio or MIDI, edit arrangements, work on effects and navigate the project. It maintains project conversation history; changes can be auditioned and undone. Enter opens the ask flow and `1` toggles the Chat view. Its beta status requires checking the result rather than treating a verbal acknowledgement as success. [studio-chat](source-register.md#studio-chat)

Proposed request structure:

`Target → requested action → musical constraints → preserved elements → audition/commit instruction.`

Example: “On the selected bass clip only, make an alternative with shorter notes that leave room for the kick. Keep the current section length and chord roots. Leave the vocal and drums untouched. Put the result in a take lane for audition.”

This is a request, not a transactional guarantee. After an action, inspect which tracks changed. If the selection is unclear, resolve it first. “Fix the mix” is too broad to audit; “reduce the guitar's competition with the lead in the second verse” identifies a useful scope.

## Take lanes and comping

Take Lanes present generated alternatives underneath a track. They support previewing, switching, feedback and committing a chosen take. Replacement can retain the original as an alternative. Use the lane system to compare before committing instead of overwriting the only accepted version. [studio-takes](source-register.md#studio-takes)

Proposed audition method: compare a common short loop containing the musical event at issue, then listen to the whole section. A candidate can win in solo and fail in context. Keep rejected takes long enough to understand why the selected one won. Avoid building a comp entirely from isolated “best moments” without checking timbre, ambience and phrasing across joins.

## Audio clip editing

The clip editor exposes operations including looping, reverse, stretching/warp markers, quantization, pitch, formant, speed and level. Timeline splitting permits local arrangement work. A waveform's visible transients are useful anchors but not necessarily the musical beat; a consonant, pickup or reverberant onset can mislead. [studio-clips](source-register.md#studio-clips)

Proposed repair order for a timing defect: establish the intended grid, audition with a metronome, identify whether the whole clip is offset or internally drifting, move a uniformly offset clip, and use local warping only when necessary. Avoid stretching an entire vocal to fix one syllable. Compare before/after consonants and held notes for artifacts.

Changing a clip's pitch or formant is not the same as a full individual-note pitch correction system. Do not claim capabilities that were not documented or exposed. Use MIDI editing for genuinely editable note data, or describe an external production boundary when the native audio operation cannot meet the requirement.

## Timing, meter and the transport

The Studio overview relocates transport, tempo and time-signature controls above the timeline and acknowledges possible generation timing errors. The older tempo-drift guide uses a manual BPM workflow, but its specific control locations are archived. [studio-overview](source-register.md#studio-overview) [tempo-drift-archive](source-register.md#tempo-drift-archive)

Proposed checks: listen against the metronome at the beginning, middle and end; separate constant offset from cumulative drift; confirm downbeat placement; check whether a detected tempo is half or double the intended pulse; and verify exported stems against the same grid. A label reading 120 BPM does not prove that every transient follows it.

## Recording audio and MIDI

The recording guide covers track arming, input selection, recording, one/two/four-bar count-in or pre-roll, and latency calibration. Use `Shift R` to record and Space to stop. Audio and MIDI can both enter the generative workflow. [studio-recording](source-register.md#studio-recording)

Proposed recording preflight: select the intended hardware input, obtain browser microphone permission, confirm the track is armed, check safe input level, choose headphone monitoring to reduce feedback, and record a short test. Check the captured onset against the grid before recording a long take. The correct operating-system device does not guarantee the browser selected that device.

Keep the raw performance and the generated interpretation separate. “Improve this demo” can mean arrangement, timing, instrument realization or vocal replacement; explicitly identify which original contribution must remain.

## Library in the project

The Studio library offers search and categories such as songs, likes, stems, uploads, workspaces and projects. Assets can be auditioned, inspected and dragged into the timeline or used as Chat context. The library's player can run alongside the arrangement, which is useful but can also make an accidental double playback sound like a mix problem. [studio-library](source-register.md#studio-library)

Proposed naming convention: semantic project name, musical role, source identity and version. Avoid names like “final-final-new” with no traceable parent. A candidate's name should not imply approval merely because it was generated last.

## Shortcuts worth internalizing

For Mac use Command; the documented Windows equivalents use Control where shown. [studio-shortcuts](source-register.md#studio-shortcuts)

| Action | Shortcut |
|---|---|
| Play/pause | Space |
| Record | Shift R |
| Metronome | Shift C |
| Add track | Shift T |
| Loop | Command/Control L |
| Musical typing | Command/Control K |
| Split selection | Command/Control E |
| Quantize selected notes/markers | Shift Q |
| Automation | Shift A |
| Chat / bottom panel / takes / library | 1 / 2 / 3 / 4 |
| Undo / duplicate | Command/Control Z / D |
| Solo / mute focused main track | Shift S / Shift M |
| Shortcut help | Shift ? or Shift / |

Shortcuts are focus-sensitive. The same key can affect an arrangement, a note selection or text entry. The future skill should never send a destructive shortcut without establishing focus and selection.
