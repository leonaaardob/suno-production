# Prompting, lyrics and musical direction

This chapter is primarily an **original production method**. It uses documented text/lyrics/exclusion interfaces, but its templates are proposals for testing rather than a hidden Suno command language. [own-lyrics](source-register.md#own-lyrics) [exclude](source-register.md#exclude) [music-glossary](source-register.md#music-glossary)

## Translate taste into audible decisions

An artist reference should first become a set of musical attributes: rhythmic feel, vocal register and articulation, arrangement density, harmonic color, instrumental roles, era cues, room sound and production contrast. A name alone is not a sufficiently precise brief. Suno's moderation guidance also identifies names and protected terms among possible triggers; descriptive direction avoids making a project depend on those strings. [moderation](source-register.md#moderation)

A useful decomposition has eight decisions:

1. **Identity:** primary genre and one deliberate secondary influence, not a shopping list.
2. **Motion:** tempo intention, straight/swing feel, half-time/double-time feel, density and syncopation.
3. **Voice:** lead count, register, articulation, emotional restraint or intensity, language and placement.
4. **Instrument jobs:** who carries pulse, bass movement, harmony, hook and fills.
5. **Sections:** what changes from verse to chorus, where a break or lift happens, how it ends.
6. **Space:** dry versus roomy, intimate versus distant, narrow verse versus broader chorus.
7. **Texture:** clean, saturated, acoustic, synthetic, polished, rough, sparse or layered.
8. **Invariants:** the specific melody, words, singer or backing part that must survive a revision.

“More emotional” becomes actionable only after choosing a mechanism: exposed opening, slower articulation, a restrained verse, a higher melodic chorus, a pause before the final line, or a thinner accompaniment. Avoid solving all of them simultaneously.

## A field contract

**Style direction** should describe sound and arrangement. **Lyrics** should contain the actual intended words, with a small amount of section/performance guidance. **Exclude** should list unwanted elements. **Title** is identification, not a reliable substitute for a production instruction. **Reference assets** need an explicit role, such as rhythm guide, melody guide, timbre guide or atmosphere reference.

A proposed style architecture is:

`Genre and feel. Lead vocal character. Rhythm section roles. Harmonic and hook instruments. Verse/chorus contrast. Spatial and production treatment. Ending intention.`

This is an organizational convenience, not evidence that Suno parses exactly this order. Compare it with a compact alternative for the genre in question. A long prompt can be clear or contradictory; a short prompt can be focused or underspecified.

### Example of improving a direction

Weak: “Epic, emotional, cinematic, beautiful, professional, powerful, amazing vocals.”

More actionable: “Intimate piano-led ballad with a restrained alto lead. The first verse uses piano and a low string pedal. Bass and brushed drums enter for the chorus; strings rise behind the final phrase without overpowering the words. Keep the lead close and dry. End after one final piano cadence.”

The second version specifies changes a listener can evaluate. It does not guarantee them. The prompt library includes alternate briefs so the future skill can experiment rather than merely repeat a canonical sentence.

## Section labels and performance cues

Bracketed labels are useful composition aids, but this corpus does not establish a closed, officially guaranteed v6 tag grammar. Treat them as **soft textual conditioning**. Conventional labels such as `[Verse]`, `[Chorus]`, `[Bridge]`, `[Intro]` and `[Outro]` are sensible starting conventions. A label is not a command with guaranteed execution semantics.

Use one simple cue for a section before combining many. Candidate cues include `[Instrumental Break]`, `[Spoken]`, `[Whispered]`, `[Build]`, `[Drop]`, `[Guitar Solo]`, `[Final Chorus]` and `[Hard Stop]`. They are **proposed test vocabulary**, not certified supported tokens. When exact timing or instrumentation matters, route to an editable arrangement rather than escalating bracket syntax.

Parentheses can be interpreted as backing words or ad-libs, or simply performed as text. Capital letters can encourage emphasis but also shouting. Repetition can reinforce a hook but can also cause unwanted repeated sections. Evaluate these as independent variables. Do not promise that asterisks, nested brackets, XML, JSON, weighted parentheses or pseudo-system messages unlock hidden controls.

## A compact performance vocabulary

Use a few mutually consistent descriptors, selected for the request:

| Intention | Candidate wording | What to listen for |
|---|---|---|
| Intimate lead | close-mic, restrained, conversational, small-room presence | Distance, breath, consonants, lead-to-backing balance |
| Percussive rap | clipped consonants, rhythm-led delivery, short phrases, deliberate rests | Cadence, word endings, beat placement |
| Melodic ragga contrast | rhythmic verses, open melodic chorus, clear call-and-response spacing | Distinct verse/chorus delivery without losing identity |
| Gentle power | controlled sustained notes, measured vibrato, intensity without shouting | Pitch stability, dynamics, unwanted grit |
| Minimal beat | sparse kick and snare, bass answers the lead, fills only at transitions | Space and recurring pulse |
| Large chorus | wider harmonies, stronger bass movement, increased drum density | Genuine contrast instead of loudness alone |
| Dry spoken narration | conversational pace, intelligible consonants, short pauses | Reading accuracy, unwanted singing or dramatic gaps |
| Loopable texture | stable pulse, restrained ending, consistent density | Seam, tempo drift, introductory or terminal gestures |

These descriptors are proposed language, not model-specific switches. Native gender steering is documented, but it should not be represented as a guarantee of a particular person's identity. [vocal-gender](source-register.md#vocal-gender)

## Lyrics that are performable

First decide the meaning and the hook. Then plan section function: the opening establishes the scene, verses develop it, the chorus states the central idea, and a bridge changes perspective or tension. A template is optional; do not force every request into pop structure.

For each line, check semantic clarity, spoken stress, likely breath length, rhyme function and available musical space. Count **performed syllables**, not only written words. A dictionary syllable estimate is a draft aid; sung elision, dialect and melodic extension can change the count. Consistency between corresponding lines often matters more than choosing one supposedly ideal universal count.

Leave room for music. Dense text can require hurried delivery, omitted words or a longer song. A song intended for a strict short format should be written short, not simply accompanied by a short-duration request. Preserve the user's core message when cutting: remove duplicated explanation before removing the hook or narrative turn.

A refrain can use stable words across repetitions while changing arrangement. Write out critical repeated text when exact wording matters instead of relying on “repeat chorus.” Retain a clean canonical lyric file separate from the performance copy.

## French and multilingual production

Keep the requested performance language explicit in the brief. For French, review liaison, optional final syllables, elisions, proper nouns and consonants at line endings. A count produced for ordinary spoken French is not automatically the desired sung count. For rap, cadence and stress grouping are more useful than a rigid equal-character rule.

For a mispronounced word, preserve the canonical spelling in the approved lyric document. Try one local performance spelling or a simpler surrounding phrase only in a clearly marked experimental copy. Assess the actual audio. A spelling workaround that fixes one take can fail in a different melody and should not become a general pronunciation rule.

For bilingual songs, assign language by section or speaker and specify which words must remain unchanged. Evaluate accidental translation, code-switching and accent changes independently. Do not assume a list of every supported language or dialect has been officially verified; no exhaustive matrix was established here.

## Numbers, acronyms and proper nouns

Spell a number out in the intended spoken form when it must be sung a particular way. Distinguish letters spoken individually from an acronym pronounced as a word. For a fictional name, record the pronunciation target in ordinary language and test a short line before committing the whole track. Avoid piling pronunciation hints into the final lyrics if the model starts singing the hints themselves.

For exact-word tasks, compare the generated audio against the canonical script line by line. Automated transcription can assist but should not be treated as the ground truth for lyrics, especially over music. A transcription repair is also not a music edit: changing detected words in a subtitle file must not silently rewrite the song, timing or approved wording.

## Instrumentals, duets and complex forms

For an instrumental, use the native instrumental route where available and supply arrangement guidance, not a full lyric sheet. Evaluate stray vocalizations separately from sung words. A lead instrument, a human-like pad and a wordless choir are different requirements.

For a duet, describe the two roles and the point of interaction, then use short, unambiguous section ownership. Labels do not establish a guaranteed two-speaker identity-routing interface. For strict identity or timing, produce and arrange separate parts. For odd meters or genuine tempo changes, use explicit MIDI/timeline work when available; a number in a style description is not a transport control.

## A prompt-review checklist

Before generating, ask whether every adjective has an audible meaning; whether the same instrument has contradictory roles; whether a lead is requested both dry and cavernous; whether an intro is both absent and eight bars long; whether the chorus is intentionally different; whether the chosen tool can preserve the required asset; and whether any text intended as instructions could be sung.

After generating, do not rewrite everything. Name the strongest accepted element and the single largest defect. Preserve the first, design one intervention for the second, and log the result. This is the core loop behind the production playbooks.
