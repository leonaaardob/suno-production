# Audio references, remixing and local editing

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

## Prepare a reference by function

A proposed preparation pass identifies what the reference is supposed to supply: rhythm, melody, harmonic movement, vocal identity, sound design or arrangement. Trim irrelevant lead-in, choose a representative passage, avoid clipping, and retain the unmodified original. Do not normalize, denoise and compress by reflex; each process can alter the characteristic you want to preserve.

The current pricing comparison advertises upload capacities of **8 minutes for Free and 30 minutes for Pro/Premier**. The older upload guide gives smaller limits. These are upload caps, not generation length or Voices-enrollment limits. Use the live upload dialog to confirm the format and selected operation. [pricing](source-register.md#pricing) [audio-uploads-legacy](source-register.md#audio-uploads-legacy)

The older upload guide remains useful for the basic idea: uploaded or recorded audio becomes a library asset that can be developed with operations such as Extend and Cover. Do not carry forward its stale numeric caps. [audio-uploads-legacy](source-register.md#audio-uploads-legacy)

## Choose the operation from the desired invariant

| Desired result | Primary route | Main risk to evaluate |
|---|---|---|
| Continue after an accepted point | Extend, then assemble the chosen continuation | Seam, repeated lyrics, drift in singer or arrangement |
| Remove excess intro or ending | Crop or timeline trim | Cutting a pickup, final consonant or decay |
| Fix a limited passage | Local lyric edit / Replace Section | New pronunciation or transition problems |
| Reinterpret style around an existing musical idea | Cover or v6 natural-language transformation | Melody, rhythm or identity drift |
| Refine an existing render | Remaster | Unwanted generative performance changes |
| Put vocals onto an instrumental | Add Vocals | Backing altered, singer not placed correctly |
| Add backing around a vocal idea | Add Instrumentals where exposed, or a Studio arrangement | Original vocal not preserved exactly |
| Change mix without changing composition | Stems plus timeline/effects work | Separation artifacts and accidental duplication |
| Combine multiple source ideas | v6 multi-input request; Studio for controlled assembly | Conflicting references or rights constraints |

Sources: [extend](source-register.md#extend) [crop](source-register.md#crop) [replace-section](source-register.md#replace-section) [v6-launch](source-register.md#v6-launch) [remaster](source-register.md#remaster) [add-vocals](source-register.md#add-vocals) [pricing](source-register.md#pricing) [advanced-stems](source-register.md#advanced-stems)

## Extend and assembly

The official workflow lets the creator choose a continuation start point, supply new lyrics/style, audition results and use **Get Whole Song** to assemble an accepted continuation. Choose the boundary for musical context, not simply because it is the end of a visible waveform. Preserve enough context to judge the handoff. [extend](source-register.md#extend)

Proposed checks: listen across the join at ordinary volume; compare the last original phrase with the first new phrase; check singer identity, tempo feel, bass continuity and room sound. If the continuation repeats already sung words, inspect the supplied text and boundary before increasing randomness. Repeated extensions can compound drift; keep the last accepted full version as a separate lineage node.

## Local correction rather than full reroll

Replace Section is documented for paid users and generates alternatives for a chosen range. The v6 launch additionally advertises word- or line-level lyric changes. These capabilities do not make changing a lyric **display field** the same thing as regenerating sung audio. [replace-section](source-register.md#replace-section) [v6-launch](source-register.md#v6-launch)

For one incorrect word, mark the exact occurrence and time range. Retain adjacent syllables and enough musical context for a natural phrase. Audition the revised passage and both boundaries. Confirm the rest of the accepted song is still appropriate; do not claim bit-identical preservation unless actual file comparison supports it. A repair that fixes text but destroys the melody is not automatically an improvement.

## Song Editor versus Studio

The older Song Editor guide documents moving sections, adding a section with a beat count, replacing, extending, splitting, removing, cropping, transitions and fades. Those concepts remain useful, but the precise control positions are inherited UI knowledge. Studio is a different surface with clips, tracks, MIDI and effects, not merely a larger version of the same editor. [song-editor](source-register.md#song-editor)

## Cover, Reuse and Remaster are different

A Cover is a musical reinterpretation; the original cover article is historical and its launch permissions/promotions should not be treated as current policy. Reuse Prompt creates another attempt from textual settings; it is not guaranteed melody retention. The old voice/lyrics page describes this reuse behavior but predates current local editing. [covers-legacy](source-register.md#covers-legacy) [change-voice-legacy](source-register.md#change-voice-legacy)

Remaster offers **Subtle, Normal and High** variation. Suno describes it as a way to make variations affecting sound, balance and details while staying near the source. It is not equivalent to applying a deterministic mastering chain to unchanged samples. Listen for altered words, timbre and performance as well as apparent clarity. [remaster](source-register.md#remaster)

## Add Vocals and Add Instrumentals

The Add Vocals guide describes adding lyrics and voice to an uploaded or generated instrumental, with audio strength influencing the relationship to the backing. Its beta/plan wording is inherited. Keep the whole musical context in the direction rather than describing only a singer. [add-vocals](source-register.md#add-vocals)

Add Instrumentals is advertised on current pricing. A fully verified current click-path and operation-specific controls were not established here. The skill should inspect the active interface rather than inventing menu names. An alternative production design is to retain the vocal as an audio track in Studio and build accompaniment around it, checking alignment and masking. [pricing](source-register.md#pricing) [studio-chat](source-register.md#studio-chat)

## Mashups, sampling and multimodal material

The v6 launch describes multi-source mashups, sampling/isolation and text, audio, image and video inputs. Assign each asset one role in the brief. A film still can suggest atmosphere; it does not specify an exact chord progression. A reference song can communicate arrangement; it does not automatically grant permission to reuse the recording or melody. [v6-launch](source-register.md#v6-launch)

When sources conflict, remove one and establish a baseline. Add the second only after the first role works. To preserve an exact sample, use actual audio placement rather than expecting text-conditioned generation to reproduce it. Keep provenance for each source and each accepted transformation.
