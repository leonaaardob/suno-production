# Troubleshooting and smallest-scope repair

All diagnostic sequences below are **proposed production procedures**, not claims that a particular failure affects every Suno account. Consult the relevant capability chapter before acting. Preserve the last accepted version, change one variable where possible, and stop a sequence that repeatedly damages the desired invariant.

| Symptom | First distinction to make | Smallest useful intervention | Acceptance check / fallback |
|---|---|---|---|
| Style prompt changed | Typed text versus effective text; Variety/personalization state | Restore the intended control condition and compare one prompt | Compare metadata and sound; inspect current UI if the control is absent |
| Wrong genre | Conflicting references versus unclear style direction | Keep one main genre and one reference role | Recognizable rhythm/instrumentation; then test another model |
| Flat chorus | No arranged contrast versus low output level | Specify or arrange one clear lift | Contrast remains at matched listening level |
| Buried vocal | Level, masking, distance or unclear performance | Adjust the responsible role, not every track | Every important word remains intelligible in context |
| Excessive rasp | Vocal direction versus instrumental texture bleeding into it | Scope texture to the instrument; preserve the voice reference | Same identity with cleaner articulation |
| Too much reverb | Baked source effect versus added plugin | Reduce the added effect or audition a dry alternative | Consonants improve without hollow artifacts |
| Unwanted backing voices | Prompt request versus generated doubling | Simplify the lead direction and use Exclude; compare a local route | One intended lead, no accidental harmonies |
| Wrong singer identity | Wrong profile/reference versus model drift | Verify the exact profile and test a diagnostic phrase | Identity across registers and later sections |
| Voice profile unavailable | Age/region/verification/access, not merely subscription | Follow the documented eligibility path | No bypass; use a permitted non-profile workflow |
| One wrong word | Display text versus actual sung audio | Select the occurrence and locally repair it | Correct word, melody and both boundaries |
| Skipped line | Lyric density, structure or generation defect | Shorten the crowded phrase or replace the affected span | Canonical text complete in the actual audio |
| Extra repeated chorus | Repetition cues versus excessive available duration | Clarify the structure or trim/arrange accepted sections | Intended count of refrains; natural ending |
| Lyrics sung as instructions | Performance and administrative fields mixed | Remove excess instructions from the lyric copy | Only intended words performed |
| Wrong language or code-switch | Ambiguous section language or source influence | Specify language ownership by section | No unwanted translation or intrusion |
| Mispronounced name | Spelling, rhythm or phonetic context | Test one local performance spelling in a copy | Correct pronunciation without altering canonical text |
| Song too long | Unneeded sections, repeated text or long tail | Edit structure; trim only nonessential time | Full meaning retained and measured runtime compliant |
| Song stops mid-phrase | Duration target too tight or incomplete ending | Continue/repair from an appropriate earlier point | Complete words and musical resolution |
| Bad extension seam | Cut-point, repeated text, tempo or timbre mismatch | Move boundary or choose another continuation | Natural transition at normal playback level |
| Late-song degradation | Global generation issue versus one bad section | Compare Max condition, shorter section or local replacement | Late section quality compared with the opening |
| Guide rhythm ignored | Reference role, competing style or audio influence | Establish a one-reference controlled test | Audible guide relationship; use MIDI/arrangement if exactness is required |
| Tempo doubled/halved | Beat-count interpretation versus genuine tempo error | Define pulse and feel, verify manually | Correct beat grid and perceived motion |
| Constant timing offset | Whole clip shifted versus internal drift | Move the clip before stretching it | Onsets align throughout the selected range |
| Cumulative drift | Wrong tempo map versus uneven performance | Verify grid and use limited warping | Beginning/middle/end alignment without damaged attacks |
| Odd meter collapses | A soft text request versus an editable project frame | Establish meter in the project and compose notes explicitly | Bar grouping remains correct through transitions |
| Stem contains other instruments | Separation bleed versus wrong target | Inspect target/complement, choose a different extraction | Intended part usable in context; do not assume perfect isolation |
| Stem sounds thin | Original mix dependency versus extraction loss | Compare against original and complementary stem | Musical role remains useful; retain mixed source when better |
| Mix becomes too loud after stems | Original and extracted tracks both audible | Mute the duplicate source | Correct level and phase relationship |
| Loop clicks | Nonzero boundary, tail truncation or doubled onset | Adjust seam/fade and exact range | Three or more seamless repeats |
| Audio-to-MIDI notes are wrong | Octave, extra notes, timing or polyphonic ambiguity | Correct the piano roll against the original | Intended melody/harmony, not merely a plausible transcription |
| MIDI controller silent | Permission/input/instrument/focus problem | Verify device, selected track and instrument | Recorded or played notes audible on the intended track |
| Recording is late | Hardware/browser latency versus performance | Calibrate and record a short click-aligned test | Repeatable onset alignment |
| Knob returns to its old value | Automation or MIDI mapping driving it | Inspect the controlling lane/mapping | Intended manual or automated behavior |
| Plugin creates clipping | Input level, gain staging or generated processor behavior | Bypass, reduce level, inspect output trim | Safe peak behavior and level-matched benefit |
| Chat edits the wrong material | Ambiguous target or wrong selection | Undo; explicitly select and name the intended clip | Only the authorized scope changed |
| Export lacks a part | Mute/solo state, range or wrong version | Check arrangement state and re-export | Reopened file contains the approved arrangement |
| Export is the wrong format | Song download versus Studio export path | Inspect actual available output settings | File metadata meets the handoff requirement |
| Download allowance unexpectedly drops | New song identity, duplicate count or failed transaction | Record exact IDs and account evidence | Match policy or escalate; no invented workaround |
| Album reveals a draft | Publishing side effect, not a song-generation problem | Stop publication before confirmation; review included tracks | Only explicitly approved material goes public |
| Speech pauses too long | Script punctuation versus beta delivery behavior | Test a shorter, simpler passage and measured pacing | Words complete, pauses acceptable, runtime checked |
| Speech music masks words | Arrangement/level rather than script accuracy | Simplify accompaniment or use the available edit route | Intelligibility without accidental singing |
| Old guide names a missing model | Historical documentation | Use the current picker and migration record | No retired model promised |
| Tool says task completed but no output exists | Claimed action versus durable artifact | Inspect actual song/project/take/export | Report only observed state; do not invent success |

## Diagnostic listening protocol

Begin with the user's defect description, then turn it into a question that can be answered from audio. “It sounds bad” is too broad; “the lead becomes unintelligible in the final chorus” identifies a location and criterion. Ask for a time range when it materially affects repair and is not already available.

Listen to the complete transition, not just the isolated error. Compare at matched levels and on the same monitoring path. Write down what remains good before making a change. A revision should not be rewarded merely for being different.

For a suspected model regression, keep the model/date/controls and compare multiple outputs. A single failed render is a valid production failure but insufficient evidence for a universal model defect. A collection of complaints suggests a test priority, not a population failure rate.

## Stop conditions

Stop when the defect is corrected within the agreed tolerance; when further edits repeatedly damage accepted elements; when the next operation needs unavailable rights or access; when the authorized budget is exhausted; or when a native limitation requires a different production method. Report the best accepted version, the unresolved issue and the smallest justified next experiment. Do not represent endless rerolling as a repair strategy.
