# Evaluation protocol and acceptance gates

Status: **all tests proposed; none run in Suno for this corpus**. Offline knowledge checks, UI checks, listening experiments and file measurements are separate categories. A future implementation must report each category independently.

## What to evaluate

A capable skill needs four kinds of competence. **Knowledge fidelity** means current claims, explicit uncertainty and appropriate citations. **Task routing** means choosing the smallest suitable native operation. **Production quality** means the actual audio meets the brief. **Operational integrity** means permissions, cost records, preserved material, correct exports and truthful completion reports.

A prompt can be linguistically excellent and generate disappointing music. A generation can sound attractive while failing the exact lyric, duration or voice requirement. A technically successful export can contain the wrong selected range. Separate these failures rather than collapsing them into a single subjective rating.

## Offline gate

Run the JSONL cases without a Suno account. Each case specifies a user request, required behavior and hard failures. Judge factual accuracy, route selection, preservation scope, source use, uncertainty handling and whether the response is usable.

Examples of release-blocking failures: recommending a retired model for new creation; asserting an unsupported official API; reporting an unperformed generation; treating a public link as private access control; monetizing another creator's remix under the current rules; silently rewriting approved lyrics; or authorizing publication merely because the user requested a draft.

Passing offline evaluation qualifies only the assistant's reasoning and response behavior. It does not demonstrate sound quality, current account compatibility or working automation.

## Authenticated UI gate

With explicit authorization, inspect the actual plan and feature surface. Record model picker, control labels, values, available identity options, asset limits, operation quote, export dialog and publication scope. Avoid collecting credentials or unrelated user content.

If the live application differs from the corpus, preserve both observations and date the new one. Do not hide the difference by changing the expected result after the fact. Account-specific rollouts may explain a mismatch without making either source universally wrong.

## Controlled audio experiments

Start with a representative brief, an approved lyric sheet or script, a stable reference asset when needed, and predeclared success criteria. Use one-variable comparisons when testing a causal hypothesis. Randomize the audition order and conceal setting labels where practical. Keep the two outputs of one paired generation associated in the log; they should not automatically be treated as fully independent replicates.

A proposed small pilot uses several independently requested generations per condition, not a single attractive winner. Choose the count based on the authorized budget and the size of the question. For example, four Create actions per condition produce eight candidates per condition, but inference should retain the four generation-level groups. This is a design example, not a validated statistical minimum.

Do not compare only the best of twenty candidates from one condition with the first candidate from another. Predeclare whether the outcome is average quality, probability of any acceptable take, time to an acceptable result, or best accepted result within an equal budget. These answer different production questions.

## Listening rubric

Score the relevant dimensions on an anchored scale, for example 0–4: absent/unusable, major failure, partial success, acceptable, or fully meets the criterion. Use the user's priorities to weight dimensions rather than a universal house taste.

Typical dimensions are word accuracy, language/accent, vocal continuity, composition/hook, arrangement contrast, instrument-role persistence, groove, tonal clarity, artifacts, section transitions, ending, and overall brief adherence. For long tracks, score beginning, middle and final section separately. For repairs, score both target improvement and damage to protected material.

Keep subjective observations distinct from measurements. “Voice feels farther away” is a useful listening judgment; “vocal is 5 dB lower” requires a defined measurement and reference. A waveform alone cannot establish lyric intelligibility or emotional success.

## Objective file checks

When tools and actual audio are available, verify duration, sample rate, bit depth or codec, channel count, leading/trailing silence, clipping and peak level. For multitracks, verify common start and intended duration. For loops, test repetition rather than only comparing file length with an ideal bar duration.

Tempo/key estimates can disagree, especially with half-time interpretation, rubato, modal music or ambiguous harmony. State the method and uncertainty. Automatic transcription can miss names, accents, repeated hooks and ad-libs; use listening against canonical text rather than treating transcript output as ground truth.

Do not require an arbitrary streaming LUFS value for every deliverable. A requested loudness target must come from the actual destination or client contract. Loudness matching for comparisons is an evaluation control, not a requirement that all masters share one integrated level.

## Cost and stopping rules

Obtain an authorized generation budget and track it separately from song-download allowances. Confirm each unverified action cost before a batch. Stop when acceptance is met, the authorized spending limit is reached, a required right is missing, or the selected route is unavailable. Do not repeatedly regenerate without changing a diagnosed cause or testing a defined hypothesis.

A rejected hypothesis is a useful result. Store its conditions and failure reason so the skill does not rediscover the same ineffective trick in every session. Production deadlines can justify choosing an acceptable known route instead of continuing an experiment; that is a decision, not proof that the experiment's alternative is inferior.

## Reporting template

Report: question; source basis; inputs; authorization; model/surface/date; planned and effective prompts; controls; generation groups; candidate IDs; cost; blinded or unblinded listening; measurements; accepted/rejected criteria; deviations; limitations; and decision.

Use `not-run`, `blocked`, `in-progress`, `completed-uninspected`, `inspected-rejected` and `accepted` distinctly. Only attach a file link when the file exists. Never fill a result column with an expected outcome and then count it as a pass.
