# Studio workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## targeted-stem

**Goal:** Extract a useful isolated part.

**Inputs:** Source mix, audible target instrument and intended edit.

**Procedure:** Choose the appropriate separation mode and confirm its cost; audition target, complement and reconstructed context.

**Acceptance:** Part is usable with acceptable bleed and preserved attacks.

**Fallback:** Use a different target/mode or keep the mix if separation damages the musical role.

**Sources:** [advanced-stems](source-register.md#advanced-stems).

## replace-instrument

**Goal:** Replace one instrument while preserving the song.

**Inputs:** Accepted arrangement, target part and new instrumental role.

**Procedure:** Separate or select the part, keep other tracks fixed, and generate an alternate in a take lane.

**Acceptance:** Timing, harmony and arrangement remain compatible; no original-plus-replacement duplication.

**Fallback:** Reduce transformation scope or manually arrange a generated phrase.

**Sources:** [advanced-stems](source-register.md#advanced-stems), [studio-chat](source-register.md#studio-chat), [studio-takes](source-register.md#studio-takes).

## audio-to-midi

**Goal:** Transcribe a musical idea to editable notes.

**Inputs:** Authorized audio, intended melody/chord role and accuracy requirement.

**Procedure:** Use the documented audio-to-MIDI route, inspect the piano roll and correct against the source before reusing it.

**Acceptance:** Correct octave, onset, duration, note count and harmony.

**Fallback:** Use a cleaner monophonic guide or manually compose uncertain notes.

**Sources:** [studio-overview](source-register.md#studio-overview), [studio-midi](source-register.md#studio-midi).

## midi-to-audio

**Goal:** Realize edited notes as generated audio.

**Inputs:** Verified MIDI phrase, instrument/style direction and preservation tolerance.

**Procedure:** Generate an audio interpretation through the current Chat/generation workflow; retain MIDI as the canonical musical intention.

**Acceptance:** Important pitches, rhythm and section length survive the realization.

**Fallback:** Simplify the phrase or use the built-in instrument playback when exactness dominates.

**Sources:** [studio-overview](source-register.md#studio-overview), [studio-chat](source-register.md#studio-chat).

## wavetable-patch

**Goal:** Design a reusable synth sound.

**Inputs:** Audible role, envelope, movement, register and stereo requirement.

**Procedure:** Build in stages from source waveform through filter/envelope/modulation; save an accepted patch.

**Acceptance:** Useful tone across the intended range, controlled level and intentional note-to-note variation.

**Fallback:** Remove unnecessary modulation and rebuild from a simpler source.

**Sources:** [studio-wavetable](source-register.md#studio-wavetable).

## custom-effect

**Goal:** Build a native custom effect.

**Inputs:** Desired processing behavior, exposed controls, restrained defaults and output-safety requirement.

**Procedure:** Request the effect in Chat, test on a duplicate/low-level clip, compare bypass and save only after acceptance.

**Acceptance:** Stable playback, useful controls, safe peaks and a level-matched benefit.

**Fallback:** Use a native factory effect or simplify the requested processor.

**Sources:** [studio-effects](source-register.md#studio-effects).

## vocal-mix

**Goal:** Make an accepted vocal intelligible.

**Inputs:** Approved performance, problem time ranges and competing instrument roles.

**Procedure:** Diagnose level, masking and space; make small level/EQ/dynamics changes before regenerating performance.

**Acceptance:** Words remain clear in the full mix at normal listening volume.

**Fallback:** Repair a localized performance defect separately from the mix.

**Sources:** [eq-guide](source-register.md#eq-guide), [compression-guide](source-register.md#compression-guide), [studio-automation](source-register.md#studio-automation).

## sidechain-groove

**Goal:** Create deliberate rhythmic ducking.

**Inputs:** Detector source, target track, groove and desired subtle or obvious pumping.

**Procedure:** Configure the available sidechain processor and adjust response while listening to the intended beat relationship.

**Acceptance:** Detector actually controls the target; groove is useful without unexpected level collapse.

**Fallback:** Use volume automation for a controlled pattern if routing is unclear.

**Sources:** [compression-guide](source-register.md#compression-guide), [studio-automation](source-register.md#studio-automation).

## section-automation

**Goal:** Create a controlled section lift.

**Inputs:** Accepted arrangement, target parameter and start/end boundaries.

**Procedure:** Draw a small number of purposeful automation changes and audition the surrounding section.

**Acceptance:** Lift is audible without clicks, unintended jumps or loss of vocal clarity.

**Fallback:** Simplify the curve or adjust the arrangement instead of automating every parameter.

**Sources:** [studio-automation](source-register.md#studio-automation).

## timing-repair

**Goal:** Correct drift or offset.

**Inputs:** Known intended pulse, selected clip and accepted performance character.

**Procedure:** Determine constant offset versus internal drift; move first, warp only necessary points, then compare across the song.

**Acceptance:** Alignment improves without damaging groove, consonants or transients.

**Fallback:** Regenerate the problematic part against stronger context or use a shorter phrase.

**Sources:** [studio-clips](source-register.md#studio-clips), [tempo-drift-archive](source-register.md#tempo-drift-archive).
