# References workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## demo-development

**Goal:** Develop a recorded demo.

**Inputs:** Authorized recording, intended song structure and explicit preserved elements.

**Procedure:** Keep a raw original, upload a representative passage, and choose Cover, Extend or a Studio arrangement according to the invariant.

**Acceptance:** The original musical contribution remains recognizable and unwanted recording defects do not dominate.

**Fallback:** Separate melody, rhythm and voice references instead of conditioning on one noisy full demo.

**Sources:** [audio-uploads-legacy](source-register.md#audio-uploads-legacy), [covers-legacy](source-register.md#covers-legacy), [extend](source-register.md#extend).

## hummed-melody

**Goal:** Turn a hummed melody into an arrangement.

**Inputs:** Owned melody guide, desired instrument realization, rhythm and harmonic context.

**Procedure:** Use the guide as melody reference; for exact note work, transcribe to MIDI and correct it before generating a realization.

**Acceptance:** Contour, important pitches and phrasing match the intended tune.

**Fallback:** Edit the MIDI or record a clearer guide rather than increasing influence blindly.

**Sources:** [studio-overview](source-register.md#studio-overview), [studio-midi](source-register.md#studio-midi).

## beatbox-guide

**Goal:** Turn a beatbox rhythm into production.

**Inputs:** Owned rhythmic guide and explicit map of sounds to drum roles.

**Procedure:** Establish one-reference adherence with a minimal style brief, then compare an audio-influence condition if exposed.

**Acceptance:** The intended rhythmic pattern survives, not merely the genre or energy.

**Fallback:** Transcribe/program the pattern and arrange around it; report model-specific failure without universal claims.

**Sources:** [community-beatbox](source-register.md#community-beatbox), [creative-sliders](source-register.md#creative-sliders), [studio-midi](source-register.md#studio-midi).
