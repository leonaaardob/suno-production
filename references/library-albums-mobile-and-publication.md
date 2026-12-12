# Library, albums, mobile and publication

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

## Organize production separately from release

Workspaces group material during creation, including edits and extensions; the guide describes creating them from the Create surface, moving selected songs and filtering the view. A workspace is an organizational container, not automatically a public release. [workspaces](source-register.md#workspaces)

The mobile library includes created songs and filters, with access to likes, playlists and Hooks. Exact placement is inherited UI knowledge and may change. Studio has its own project/library panel. Do not infer that all web production controls exist in the mobile app simply because the same songs appear there. [mobile-library](source-register.md#mobile-library) [studio-library](source-register.md#studio-library)

Proposed organization: keep references, experiments, accepted candidates and release versions distinguishable. Record a semantic project name and the source lineage, not only a chronological filename. A playlist can support listening, sequencing or inspiration; those purposes should not silently change its public visibility.

## Link-only is not confidential access control

The sharing guide distinguishes Link Only from Public. A link-only song is not listed publicly, but someone with the direct link can access it. Public visibility makes discovery possible; it is not a promise of homepage placement. Check visibility and remix permissions independently. [share-song](source-register.md#share-song) [remix-permissions](source-register.md#remix-permissions)

For confidential client work, do not treat an unlisted link as an authenticated private review room. Share only with explicit authorization and explain the access behavior. Keep unpublished drafts out of a release operation unless the user explicitly approves their publication.

## Albums, introduced in the current release cycle

An album is a one-artist body of work containing the creator's songs. LP and EP are labels, not different technical editing systems. Albums remain editable after publishing; cover-art behavior can follow the album setting. [album-faq](source-register.md#album-faq)

Creation starts in Library → Albums → New Album, with cover art, title, type and description. Details can be revised. [album-create](source-register.md#album-create)

Songs can be added from the creator's songs or playlists and reordered. **Publishing the album makes its included unpublished songs public.** This is an important side effect and must be part of the confirmation before release. [album-add-songs](source-register.md#album-add-songs)

Publishing includes a review stage, optional common artwork, follower notification and profile display. A draft album can also be shared by link for feedback. Exposure through discovery is possible, not guaranteed. [album-publish](source-register.md#album-publish)

A playlist can be converted with Make Album from Playlist; the original playlist is retained, and only the creator's own tracks belong in the resulting album. [playlist-to-album](source-register.md#playlist-to-album)

## Proposed album-production method

Start with a track inventory and each song's role: opening statement, development, contrast, emotional peak and ending. Sequence by narrative and listening experience rather than only key compatibility. Check transitions at matched playback level, intro/outro length, vocal identity, repetitive sound design and unnecessary tonal sameness.

An album can remain coherent while containing contrast. Write the shared identity and the intentional exceptions. Keep an approval record for the final order, metadata and artwork. Do not publish as a side effect of merely preparing a draft sequence.

## Hooks and visual surfaces

Hooks combines a chosen song segment with an uploaded video, with optional lyric display and a posting step. It is short-form presentation of audio, not a guarantee that Suno will generate a complete music video. [hooks](source-register.md#hooks)

Selected release notes also describe iterative cover-art creation, offline mobile playlists, expanded playlist controls, iOS sharing from Notes/Voice Memos and mobile-oriented creation conveniences. These are application features; availability should be checked on the device. Offline playback is not the same as an authorized exported file. [release-notes](source-register.md#release-notes)

Proposed Hook QA: select a section that works without the full-song buildup, confirm the start point, inspect lyric display, check video rights and make publication a separate explicit decision. A new image or caption should not trigger regeneration of already approved music.

## Remix permissions and attribution

The remix documentation groups operations such as Cover, Extend, reuse and speed adjustment, and provides an enable/disable setting. Attribution links a derivative to its source. Attribution does not grant commercial permission, and enabling remix is not a blanket transfer of ownership. [remix-howto](source-register.md#remix-howto) [remix-permissions](source-register.md#remix-permissions) [remix-attribution](source-register.md#remix-attribution) [remix-monetization](source-register.md#remix-monetization)

## Deletion and account operations

Songs can be moved to Trash, restored, or permanently deleted; permanent deletion is explicitly irreversible in the help. Prefer reversible organization for ordinary cleanup. Do not delete source takes merely because a newer version exists. [delete-song](source-register.md#delete-song)

Cancellation depends on where the subscription was purchased: direct billing, Apple or Google. Route account questions to the correct provider rather than treating an app uninstall as cancellation. No subscription or account change is authorized by a request to create a production corpus. [mobile-cancel](source-register.md#mobile-cancel)

For billing, login, account deletion, refunds, support and reporting, the indexed official account/mobile/community categories remain the discovery routes. Not every account-support article was individually reviewed. Before acting, load the specific current article and confirm the intended account and consequence. [billing-index](source-register.md#billing-index) [mobile-index](source-register.md#mobile-index) [community-index](source-register.md#community-index)
