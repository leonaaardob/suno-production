# Tips, techniques and myths

This catalogue deliberately distinguishes **documented levers** from **proposed techniques** and **unverified reports**. No item is a universal best setting. Detailed feature facts and source limits live in the linked knowledge chapters; this catalogue concentrates on the production decision.

## Documented levers worth remembering

| Technique | Why it matters | Source |
|---|---|---|
| Inspect the effective style, not only the typed style | Variety may transform the prompt | [v6-faq](source-register.md#v6-faq) |
| Use Exclude for unwanted elements | A dedicated input is clearer than scattered negative prose | [exclude](source-register.md#exclude) |
| Choose the model deliberately and record it | The picker can retain the previous selection | [model-picker](source-register.md#model-picker) |
| Use a local edit for a local lyrical defect | Avoid sacrificing the entire accepted composition | [replace-section](source-register.md#replace-section) |
| Use the continuation boundary intentionally | Extend changes the continuation, not simply total duration | [extend](source-register.md#extend) |
| Save a whole-song assembly after choosing an extension | A candidate continuation is not the final assembled result | [extend](source-register.md#extend) |
| Compare Remaster variation strength | The edit has its own variation control | [remaster](source-register.md#remaster) |
| Keep the original in take-based work | Audition before replacing accepted material | [studio-takes](source-register.md#studio-takes) |
| Confirm track focus before asking Chat | The selected context determines the intended target | [studio-chat](source-register.md#studio-chat) |
| Separate a part rather than blindly changing the full mix | A targeted stem can reveal the real defect | [advanced-stems](source-register.md#advanced-stems) |
| Check whether a parameter is automated | A lane may be driving the knob | [studio-automation](source-register.md#studio-automation) |
| Calibrate recording timing | Capture latency can masquerade as musical drift | [studio-recording](source-register.md#studio-recording) |
| Learn the split, loop, solo and undo shortcuts | Frequent small auditions become easier | [studio-shortcuts](source-register.md#studio-shortcuts) |
| Use MIDI when exact note editing is needed | Notes are editable data rather than implied audio content | [studio-midi](source-register.md#studio-midi) |
| Capture raw voice material before styling it | A clean reference supports a clearer identity test | [voice-tips](source-register.md#voice-tips) |
| Keep album publishing separate from draft assembly | Included private tracks become public on publication | [album-add-songs](source-register.md#album-add-songs) |
| Distinguish one song from multiple file formats | Download accounting is per song under the documented rule | [download-counting](source-register.md#download-counting) |
| Keep Workspace organization separate from public release | Production containers and publication are different tasks | [workspaces](source-register.md#workspaces) |

## Proposed prompting techniques

**Give instruments verbs.** Instead of “powerful guitars,” specify whether they sustain harmony, answer the singer, carry a repeating riff or enter only at transitions. This creates an audible test and reduces arbitrary interpretation.

**Design the chorus contrast.** Choose a change in register, density, harmony, backing voices or drum activity. Do not demand a “huge chorus” without choosing what becomes larger.

**Make the opening and ending intentional.** Decide whether the voice starts immediately, whether an intro establishes a motif, and whether the ending resolves, fades or stops. For a strict delivery limit, keep an editorial fallback.

**Use a single lead concept.** One principal genre and one meaningful contrast often produce a more diagnosable brief than many overlapping labels. This is a clarity heuristic, not a model restriction on genre count.

**Place the voice in the arrangement.** “A close, intelligible lead over a restrained verse backing” gives a more testable intention than “professional vocals.” If the generated performance is good but distant, consider mix/edit routes before rewriting all lyrics.

**Scope adjectives to the intended instrument.** Grit for a guitar does not necessarily mean rasp for a singer. Make ownership of texture explicit and evaluate whether it remains local.

**Mirror only essential section cues.** A short matching cue in style and lyrics can be tested for reinforcement. Do not duplicate a full production paragraph in every section; that can overwhelm the words and create contradictions.

**Reserve complex tags for an experiment.** Establish a plain-label baseline first. Add one cue and listen for the actual intended effect. Record failures as well as successes.

**Keep administrative text out of performance fields.** Approval notes, copyright notices and explanations belong in the production package, not accidentally in the sung script.

**Avoid prompt praise as a proxy for engineering.** Adjectives such as “pristine” can describe an intention, but only listening and measurement can establish intelligibility, clipping or a delivery format.

## Proposed lyric and performance techniques

**Test the hardest line early.** A proper noun, acronym, long word or rhythmic run is a useful diagnostic phrase. Fix it before spending many attempts on the full structure.

**Cut repeated explanation before the central image.** Short-format songs need semantic compression, not merely faster singing. Protect the hook and narrative turn.

**Write room for breath.** Rest and phrase boundaries are compositional decisions. Equal word counts do not guarantee equal performance density.

**Keep canonical and performance copies.** A phonetic workaround must not corrupt the approved lyrics or later subtitles. Record which version was used to generate each take.

**Use recurring lines intentionally.** A repeated hook can establish identity; repeated filler can consume the duration budget. Count actual planned appearances.

**Treat backing vocals as an arrangement layer.** Determine when they enter, what they sing and whether they answer or double the lead. Do not use “duet” when the intended result is one lead plus harmonies.

**Separate accent from language.** The language, regional pronunciation and vocal character are different constraints. Evaluate them independently.

**Compare melody and wording separately after repair.** Correct words with a worse phrase are not an unqualified success. Preserve both in the acceptance test.

## Proposed reference and identity techniques

**Assign one role to each reference.** A drum guide should not silently dictate the singer. A vocal identity clip should not accidentally impose its original genre.

**Trim for relevance, not arbitrary brevity.** Keep enough context to communicate the musical event, but remove irrelevant starts and endings. Retain the original.

**Establish one-reference success before mixing references.** This isolates which input causes a failure. Multi-input creativity is useful only when its roles are understandable.

**Keep a reference holdout.** Evaluate identity on a fresh short lyric or groove rather than only on familiar source material. This tests transfer rather than repetition.

**Disable personalization for a prompt benchmark.** Keep it deliberately active for ordinary taste-driven work. Record the difference rather than declaring either state always correct.

**Listen for identity drift late in the track.** A convincing first phrase does not establish whole-song consistency. Compare equivalent passages across the arrangement.

**Treat old-model identity as a migration test.** Preserve the accepted older audio and evaluate a new candidate. Do not overwrite the only usable version in order to “upgrade” it.

## Proposed Studio, mix and delivery techniques

**Mute the original when stems replace it.** Duplicate playback can make a weak extraction seem fuller and obscure phase problems.

**Solo to diagnose, mix to decide.** A beautiful isolated part can be too busy in the song. The final decision belongs in context.

**Correct constant offset before using many warp markers.** A clip that is simply late does not need complex stretching. Preserve groove where possible.

**Use fewer automation points with clearer intent.** Establish the desired phrase or transition before drawing intricate curves. Inspect boundaries for jumps.

**Level-match before judging an effect.** Loudness bias can make unnecessary processing seem superior. Compare at a similar perceived level.

**Extract and repair the problematic role.** If only a background texture shimmers, do not heavily low-pass the whole mix by default. Verify that the defect is truly local.

**Check loops across repeated seams.** One pass can hide a click, double attack or missing beat. Repeat the audio and listen without looking at the waveform.

**Leave technical margin for strict runtimes.** Compose below the maximum when a tail, count-in or held note could exceed it. Final duration is a measured deliverable.

**Reopen the exported file.** Correct playback inside the app is not proof that the intended tracks, range and format reached the export.

**Store the accepted version and why it won.** A best-take decision without criteria becomes hard to reproduce or improve later.

## First-person observations: useful leads, not rules

A public skill author reports a small set of v6 observations including effective-prompt rewrites, long endings on short lyric sheets and voice/arrangement variation. Its document openly labels small samples and confounds. Use it to design tests, not as proof that every voice or genre behaves the same. [band-manager-strategies](source-register.md#band-manager-strategies)

A beatbox user reports worse adherence to their guide after migrating to v6. Another author reports late-song deterioration even after trying Max Mode, but did not publish the tested audio. A separate user reports a useful surprise after clearing Styles. These are three different hypotheses, not a general verdict on the model. [community-beatbox](source-register.md#community-beatbox) [community-longform](source-register.md#community-longform) [community-empty-style](source-register.md#community-empty-style)

## Myths the future skill must not teach

| Unsupported shortcut | Better rule |
|---|---|
| One numeric slider combination is always best | Calibrate for the task and record the test condition. |
| More tags always give more control | Add only cues with a clear purpose and an audible test. |
| All negative prose is necessarily ignored | Prefer the native exclusion field; test the actual claim. |
| A BPM or key string makes a deterministic transport setting | Verify the audio or use editable note/timeline controls. |
| `[End]` guarantees a precise ending | Measure, then trim or arrange when necessary. |
| Remaster preserves every word and note exactly | Audition it as a generative variation. |
| Converting MP3 to WAV improves the original fidelity | It changes representation, not lost source information. |
| A private Voice means every released derivative is private | Inspect song sharing and remix consequences. |
| A paid plan clears any uploaded sample or another creator's remix | Check provenance and applicable rights separately. |
| A download utility in a community directory is authorized | Review current terms, security and entitlement before use. |
| A successful first chorus proves long-form consistency | Evaluate the beginning, middle and ending. |
| A saved prompt recreates an older retired model | Preserve the old render and qualify the new model. |
| A generated plugin is a reviewed professional processor | Test audio behavior, output level, stability and bypass. |
| AI transcription is the definitive lyric sheet | Compare against the approved text and actual performance. |
| A popular guide reveals the model's internal parser | Treat unverified mechanics as hypotheses. |
| A knowledge skill automatically has execution access | Require a real authorized integration before claiming actions. |
