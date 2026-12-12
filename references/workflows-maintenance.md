# Maintenance workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## v6-migration

**Goal:** Requalify a pre-v6 project.

**Inputs:** Original audio, old prompt/settings, reference profiles and required invariants.

**Procedure:** Preserve the historical render; create a current-model test and compare a fixed diagnostic section before migrating more work.

**Acceptance:** Known changes are recorded, and old assets remain recoverable.

**Fallback:** Keep the historical master and use v6 only for isolated new material.

**Sources:** [v6-faq](source-register.md#v6-faq), [model-picker](source-register.md#model-picker).

## reference-analysis

**Goal:** Translate a musical reference into a production brief.

**Inputs:** User-provided authorized reference and a precise statement of what they like or dislike.

**Procedure:** Describe rhythm, roles, voice, harmony, structure and production without copying lyrics or claiming inaccessible audio was heard.

**Acceptance:** The brief captures the intended attributes and explicitly separates observations from guesses.

**Fallback:** Request the actual audio or a clearer description rather than fabricating analysis from a title.

**Sources:** [music-glossary](source-register.md#music-glossary).

## subtitle-word-repair

**Goal:** Correct detected lyric words without rewriting the song.

**Inputs:** Canonical lyrics, actual transcript/subtitles and explicit edit scope.

**Procedure:** Compare detected words with the approved text and audio; change only the authorized lexical errors.

**Acceptance:** No unauthorized timing, punctuation, segmentation or content edits; output matches the requested scope.

**Fallback:** List ambiguous detections for review instead of inventing missing phrases.

**Sources:** [own-lyrics](source-register.md#own-lyrics).
