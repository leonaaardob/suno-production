# Spoken Audio workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## speech-script

**Goal:** Produce a script-first spoken piece.

**Inputs:** Canonical script, delivery language, pronunciation targets, accompaniment and runtime requirement.

**Procedure:** Inspect current Speech controls, test a representative passage, then produce the full reading under recorded settings.

**Acceptance:** Exact words, acceptable accent/pacing, intelligibility and measured duration.

**Fallback:** Shorten or split the script and arrange accepted passages; keep unverified controls explicit.

**Sources:** [speech-launch](source-register.md#speech-launch), [speech-ui](source-register.md#speech-ui).

## poetry-with-score

**Goal:** Set an original poem to music.

**Inputs:** Approved poem, emotional progression and whether rhythmic speech or narration is intended.

**Procedure:** Compare a Speech interpretation with a music-workflow spoken-word sketch only when both are authorized; evaluate different objectives separately.

**Acceptance:** The poem's meaning and cadence survive, and the accompaniment supports rather than masks it.

**Fallback:** Retain a strong reading and arrange a more restrained bed around it.

**Sources:** [speech-launch](source-register.md#speech-launch), [studio-chat](source-register.md#studio-chat).
