# Short Form workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## jingle

**Goal:** Create a short brand jingle.

**Inputs:** Original brand wording, pronunciation, target duration and required final phrase.

**Procedure:** Compose one memorable motif, minimal setup and a deliberate ending; leave margin for delivery timing.

**Acceptance:** Brand name is exact, hook is recognizable, final file meets duration and rights requirements.

**Fallback:** Replace only the name phrase or make a deterministic final edit.

**Sources:** [own-lyrics](source-register.md#own-lyrics), [crop](source-register.md#crop).

## cinematic-cue

**Goal:** Build a cue around picture events.

**Inputs:** Owned/authorized picture or a timecoded event list, emotional arc and hit points.

**Procedure:** Use v6 visual input for broad inspiration; use Studio arrangement for exact starts, transitions and endings.

**Acceptance:** Musical changes serve the actual events and do not merely resemble the picture's mood.

**Fallback:** Generate separate sections and align them editorially; do not promise prompt-locked timecodes.

**Sources:** [v6-launch](source-register.md#v6-launch), [studio-clips](source-register.md#studio-clips).

## sonic-logo

**Goal:** Design a sonic logo.

**Inputs:** Brand attributes, intended length, tonal versus noise-based identity and delivery variants.

**Procedure:** Create a short motif or sound gesture, then edit the attack/tail. Compare at ordinary device volume.

**Acceptance:** Recognizable shape, clean ending, no unintended extra musical section.

**Fallback:** Use a One Shot or MIDI motif with controlled synthesis instead of a full-song generation.

**Sources:** [sounds](source-register.md#sounds), [studio-midi](source-register.md#studio-midi), [studio-wavetable](source-register.md#studio-wavetable).

## ambience

**Goal:** Generate an environmental sound bed.

**Inputs:** Audible events, perspective, density, whether speech/music is allowed and required continuity.

**Procedure:** Describe constituent sounds in Sounds, audition for accidental musical content, and build a longer bed through careful arrangement if needed.

**Acceptance:** Believable continuity, no unwanted intelligible speech and no conspicuous repeated event.

**Fallback:** Use smaller event layers and arrange them rather than requesting an entire scene at once.

**Sources:** [sounds](source-register.md#sounds), [studio-clips](source-register.md#studio-clips).

## seamless-loop

**Goal:** Make a loop suitable for repeated playback.

**Inputs:** Pulse, intended bar count, role, key if relevant and seam tolerance.

**Procedure:** Generate in Loop mode; verify actual tempo and length; trim and test repeated playback in a project.

**Acceptance:** At least three joins are free of clicks, double attacks, dropped beats or ending gestures.

**Fallback:** Rebuild the seam or generate a simpler pattern with less terminal variation.

**Sources:** [sounds](source-register.md#sounds), [studio-clips](source-register.md#studio-clips).

## one-shot

**Goal:** Create an isolated sound event.

**Inputs:** Material/source, attack, decay, perspective and unwanted additional events.

**Procedure:** Use One Shot with a concise event description; preserve the best candidate and trim only unintended silence.

**Acceptance:** One intended event, useful onset and tail, safe level and no unrelated backing.

**Fallback:** Simplify the source description or extract a usable event from a longer candidate.

**Sources:** [sounds](source-register.md#sounds).
