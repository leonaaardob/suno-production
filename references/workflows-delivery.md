# Delivery workflows

> In automatic mode, read the matching [MCP workflow route](../assets/mcp/workflow-routes.json) and [execution rules](mcp/execution.md). Retain the original creative objective and acceptance criteria; do not assume all Studio/UI steps are callable.

These are proposed production methods, not measured Suno results. Use the current capability and authorization checks in SKILL.md. Apply only the selected workflow; do not execute the entire file.

## final-delivery

**Goal:** Export an approved production package.

**Inputs:** Accepted version, destination requirements, exact file set and authorized download route.

**Procedure:** Verify tracks/range, export the correct mix/stems/MIDI, reopen files and record provenance and format.

**Acceptance:** Correct content, timing, file metadata, alignment and permitted use.

**Fallback:** Fix the export configuration; never claim file conversion restored lost source fidelity.

**Sources:** [studio-export](source-register.md#studio-export), [download-formats](source-register.md#download-formats), [download-counting](source-register.md#download-counting).

## album-release

**Goal:** Publish an approved album.

**Inputs:** Approved own-song selection, order, metadata, artwork and explicit publication authorization.

**Procedure:** Create/assemble the draft, audit every included track's visibility, then review the final publication confirmation.

**Acceptance:** Only authorized material becomes public; sequence and artwork are correct.

**Fallback:** Share a draft link for review instead of publishing prematurely.

**Sources:** [album-create](source-register.md#album-create), [album-add-songs](source-register.md#album-add-songs), [album-publish](source-register.md#album-publish).

## hook-presentation

**Goal:** Prepare a short-form Hook.

**Inputs:** Approved song segment, authorized video, lyric display choice and posting authorization.

**Procedure:** Set the segment start, attach the video, inspect words and presentation, then post only when approved.

**Acceptance:** Correct moment, clear lyric display and no unintended visibility change.

**Fallback:** Keep a draft or adjust the segment without regenerating accepted music.

**Sources:** [hooks](source-register.md#hooks).

## karaoke-backing

**Goal:** Create a karaoke or instrumental version.

**Inputs:** Authorized source, tolerance for residual vocals and intended live/practice use.

**Procedure:** Extract an appropriate complement or arrange an instrumental version, keeping the accepted original separate.

**Acceptance:** No disruptive vocal residue; backing remains musically complete and aligned.

**Fallback:** Generate/arrange a fresh backing rather than promising perfect source separation.

**Sources:** [advanced-stems](source-register.md#advanced-stems), [studio-chat](source-register.md#studio-chat).
