# Output contract

Use the smallest output shape that completes the request. These are original
skill procedures, not Suno API schemas. All field names and technical directions
are English. Keep lyrics/scripts/titles in the user's requested creative language.
Keep conversational explanations in the user's language.

## New song or instrumental

Return the usable material before commentary. A normal answer contains:

**Title** — original title in the requested language.

**Styles** — one copy-ready block describing genre, groove, instrument roles,
lead delivery, section contrast, texture and ending. Include numeric tempo/key
only as desired musical targets, not a guarantee. Do not mix mutually exclusive
requests such as a dry solo lead and a huge chorus choir without section scope.

**Lyrics** — one copy-ready block with the approved or requested text. Short
section labels are soft cues, not a programming language. Keep explanations,
slider values and instructions that should not be sung outside this block.
For an instrumental, omit sung lyrics and make the instrumental intention clear.

**Exclude** — a small, relevant set of unwanted audible elements when supported.
Do not repeat the positive style paragraph as a negative prompt. Exclusion does
not prove that unwanted material is absent in the final recording.

**Settings** — only task-relevant controls supported by current evidence or the
inspected UI. Mark suggested experiments as suggestions. Leave unknown settings
unset rather than inventing optimal values. Do not paste an entire settings table
when the user asked only for lyrics.

**Checks** — only the few decisive listening or delivery criteria, such as exact
name pronunciation, absence of unrequested voices, approved chorus and ending.

Example task: "Prepare a restrained instrumental cue for a quiet scene."
A useful response contains Title, Styles and Exclude; it does not invent a singer,
write unnecessary lyrics, request payment details or claim a render exists.

## Revision or diagnosis

State the approved baseline, allowed change and protected scope. Supply either
replacement text, the selected native operation, or an exact patch. Identify the
one main suspected cause and the observation that would distinguish alternatives.
Do not regenerate a whole song to fix transcript spelling. Do not claim that
changing subtitle text changes the recording.

For "the chorus lacks impact," distinguish composition, arrangement, performance
and mix. Recommend one next intervention, not simultaneous changes to all of them.
When audio is not inspectable, label the diagnosis a hypothesis rather than
inventing frequency, timing, clipping or lyric observations.

## Studio or arrangement request

Identify project, selected track(s), passage, tempo/meter when relevant, what must
stay intact and the requested transformation. Return a focused Chat instruction
or a manual sequence tied to the actual surface. Keep arrangement instructions
separate from effect settings and export steps. Do not assume a generated audio
clip is editable MIDI or a custom effect is a third-party VST.

## Delivery, rights or release

Provide actual filenames/IDs, export identity, format, measured duration and
alignment results when available. Mark all unknown measurements as unknown.
Record entitlement and input provenance separately from copyrightability or
legal exclusivity. Publishing, sharing, allowing remixes and exporting are
independent actions with independent scope.

## Research or feature explanation

Explain the result first, then give a concise dated source citation and the
relevant limitation. Do not rerun the entire corpus research. For disputed claims,
show the current specific rule and the superseded/limited clause, or keep the
question unresolved. A plan-dependent capability is not automatically available
on the user's account.

## Compact execution status

Use plain-language status backed by records:
- `drafted`: creative inputs prepared, nothing submitted.
- `submitted`: a real tool returned an operation ID, completion unresolved.
- `completed-uninspected`: technical completion observed, content not evaluated.
- `inspected-rejected`: result evaluated and failed one or more criteria.
- `accepted`: all required checks passed or explicit waivers are recorded.

An output must not be called "final" merely because the render or export finished.
Templates live in assets/templates; do not expose empty machine-record fields in
ordinary user answers.
