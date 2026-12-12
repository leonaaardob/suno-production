# Editing workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## new-ending

**Goal:** Replace or continue an ending.

**Inputs:** Accepted song, preferred handoff point, final lyric and resolution intention.

**Procedure:** Extend from a musically useful boundary, audition alternatives, then assemble the chosen whole song.

**Acceptance:** No repeated text, abrupt timbre switch, missing resolution or overlong tail.

**Fallback:** Move the boundary or arrange a shorter ending from accepted material.

**Sources:** [extend](source-register.md#extend).

## one-word-repair

**Goal:** Correct one sung word without rewriting the song.

**Inputs:** Canonical word, exact occurrence/time range, accepted melody and surrounding phrase.

**Procedure:** Use the smallest available local lyric edit or Replace Section; audition the phrase and both joins.

**Acceptance:** Correct word, preserved meaning, acceptable melody and no new boundary defect.

**Fallback:** Use a slightly broader phrase span or another take; do not overwrite the canonical lyrics.

**Sources:** [replace-section](source-register.md#replace-section), [v6-launch](source-register.md#v6-launch).

## section-rewrite

**Goal:** Change one verse or chorus.

**Inputs:** Selected section, approved new lyrics and explicit unchanged neighboring sections.

**Procedure:** Duplicate/preserve the accepted version, select the range, generate candidates and commit only after contextual audition.

**Acceptance:** New content works and both transitions remain musically natural.

**Fallback:** Adjust range/context or arrange an alternative section in Studio.

**Sources:** [replace-section](source-register.md#replace-section), [song-editor](source-register.md#song-editor).

## radio-edit

**Goal:** Create a shorter editorial version.

**Inputs:** Approved long version, required content and exact delivery limit.

**Procedure:** Remove redundant sections or shorten instrumental passages with deterministic arrangement edits where possible; rebuild transitions as needed.

**Acceptance:** Story and hook survive; no clipped words, orphaned buildup or awkward key/tempo jump.

**Fallback:** Produce a dedicated short arrangement rather than excessively compressing time.

**Sources:** [crop](source-register.md#crop), [song-editor](source-register.md#song-editor), [studio-clips](source-register.md#studio-clips).

## remaster-candidate

**Goal:** Compare a restrained remaster.

**Inputs:** Accepted source, specific audible defect and allowed variation.

**Procedure:** Start with a lower variation candidate; compare words, performance and balance at matched levels before escalating strength.

**Acceptance:** Target issue improves without unacceptable changes elsewhere.

**Fallback:** Use stems/effects for a mix-only problem rather than more generative remastering.

**Sources:** [remaster](source-register.md#remaster).
