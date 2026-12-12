# Transformation workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## add-vocal

**Goal:** Add a lead to an instrumental.

**Inputs:** Authorized backing, approved lyrics, singer direction and backing-preservation requirement.

**Procedure:** Use Add Vocals where available, record the audio-strength condition and describe the full intended song context.

**Acceptance:** Words and cadence fit; backing changes stay within the allowed tolerance.

**Fallback:** Keep the backing in Studio and arrange a separate approved vocal part.

**Sources:** [add-vocals](source-register.md#add-vocals), [studio-chat](source-register.md#studio-chat).

## add-backing

**Goal:** Build accompaniment around a vocal.

**Inputs:** Authorized vocal performance, pulse/harmony intent and exact-preservation requirement.

**Procedure:** Inspect the exposed Add Instrumentals route or keep the vocal in Studio and generate accompanying parts.

**Acceptance:** Original vocal timing and identity remain acceptable; backing supports the phrasing.

**Fallback:** Use independently arranged parts when generative transformation changes the vocal too much.

**Sources:** [pricing](source-register.md#pricing), [studio-chat](source-register.md#studio-chat).

## style-cover

**Goal:** Restyle an owned song.

**Inputs:** Source song, target genre, preserved melodic elements and permitted degree of change.

**Procedure:** Create a Cover or a scoped v6 transformation; keep the source as the comparison reference.

**Acceptance:** The intended musical identity survives while the new style is genuinely audible.

**Fallback:** Change one style layer or use a stem-level rearrangement.

**Sources:** [covers-legacy](source-register.md#covers-legacy), [v6-launch](source-register.md#v6-launch).

## multi-source-mashup

**Goal:** Combine authorized musical ideas.

**Inputs:** Permission for every source and a role assignment for each: rhythm, melody, voice or texture.

**Procedure:** Begin with a clear multi-input request; move to Studio assembly when exact source placement matters.

**Acceptance:** Each intended role is audible, sources do not conflict, and provenance remains clear.

**Fallback:** Validate sources one at a time and simplify the combination.

**Sources:** [v6-launch](source-register.md#v6-launch), [terms](source-register.md#terms).
