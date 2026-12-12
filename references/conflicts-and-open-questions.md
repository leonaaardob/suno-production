# Contradictions, open questions and update backlog

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

This file is part of the knowledge contract, not optional caution text. Items marked unresolved must not become authoritative skill defaults. The resolution below is a research decision about source precedence; it is not an authenticated account test.

## Active source conflicts

| Topic | Evidence conflict or stale clause | Working treatment | How to close |
|---|---|---|---|
| Audio upload duration | The 2025 guide describes Free 60 seconds / paid 8 minutes; current pricing lists Free 8 / paid 30 minutes | Use the current pricing statement, with live-account confirmation before import | Inspect upload dialog on the relevant plan, format and surface |
| Voice model selection | Older Voices guidance selects v5.5, while v6 retired all previous models | Preserve own-voice setup principles; discard retired-model selection as a current instruction | Test the authenticated v6 model/voice combination |
| Commercial eligibility of own free-era work | Older guidance denies automatic retroactivity; October 6 guidance adds a paid-download route | A subscription alone is not blanket retroactivity; evaluate the newer eligible-download route for the original creator | Retain entitlement evidence and obtain support clarification for an ambiguous asset |
| Ordinary song download vs Studio export | Monthly song allowances coexist with unlimited Premier Studio exports | Keep distinct ledgers and routes; do not describe a bypass | Compare actual eligible export dialogs and policy wording |
| Free trial downloads | Simplified help says up to seven lifetime downloads; announcement gives narrower cohort wording | Do not promise every Free account seven available downloads | Read account entitlement or written support clarification |
| Studio formats | Overview mentions 32-bit WAV or MP3; export help emphasizes WAV | Do not invent a universal MP3 option in every export flow | Inspect full, range, individual-track and multitrack dialogs separately |
| Max Mode pricing | Official FAQ says additional credits; a community guide asserts a precise multiplier | Leave exact multiplier unverified | Capture a current standard/Max action quote using the same inputs |
| Add Vocals plan | Older beta help and current pricing presentation differ in detail | Current account entitlement determines access | Inspect the feature on the actual plan |
| Plugin creation pricing | “No credits at launch” is not an indefinite promise | Never default to free forever | Read current action quote or updated official pricing |
| Studio migration | Older overview gives a planned Studio 1 retirement date | Do not infer present availability or retirement completion from a plan | Inspect current project-version support |

Source records: [pricing](source-register.md#pricing) [audio-uploads-legacy](source-register.md#audio-uploads-legacy) [voices-faq](source-register.md#voices-faq) [v6-faq](source-register.md#v6-faq) [retroactive-rights-legacy](source-register.md#retroactive-rights-legacy) [remix-monetization](source-register.md#remix-monetization) [download-policy](source-register.md#download-policy) [download-allowance](source-register.md#download-allowance) [studio-overview](source-register.md#studio-overview) [studio-export](source-register.md#studio-export) [add-vocals](source-register.md#add-vocals) [studio-launch](source-register.md#studio-launch) [band-manager-strategies](source-register.md#band-manager-strategies)

## High-priority verification gaps

**Speech beta.** Its introduction was reviewed, but the authenticated surface was inaccessible. Script length, duration, per-action charge, exact voice options, whether music can be disabled, export formats, localization, markup behavior and identity integration remain unverified. Do not inherit any of these from the music product. [speech-launch](source-register.md#speech-launch) [speech-ui](source-register.md#speech-ui)

**Current creation controls.** Record the live field caps, Duration range, default slider values, available identity combinations and action prices. The corpus deliberately does not hard-code widely repeated but unverified 1,000/5,000-character caps, fixed Max multipliers or universal slider presets.

**Local repair fidelity.** Determine how often a word/line repair changes adjacent performance, whether selected audio boundaries drift, and how much overlap makes a repair perceptually acceptable. Measure both the target correction and collateral damage. No such test has been run here.

**Identity continuity.** Compare a newly created own-voice profile, an older profile and a Persona across representative genres. Log clip quality, model, lyrics, reference influence and personalization. Distinguish perceptual timbre stability from literal speaker identity. The corpus did not establish backward compatibility for every pre-v6 identity asset.

**Export accounting edge cases.** Check whether remaster, whole-song assembly, locally edited versions and new render IDs count as distinct songs for download purposes. The same-song re-download policy should not be extrapolated to every derivative object. [download-counting](source-register.md#download-counting)

**Add Instrumentals and current remix controls.** Feature existence is documented; a complete current screen-by-screen procedure was not reviewed. Operation-specific click paths should remain inspect-first. [pricing](source-register.md#pricing) [remix-howto](source-register.md#remix-howto)

**Integration availability.** Establish an authorized execution surface and its actual contract before building automation. The corpus does not validate a public official API or certify any unofficial wrapper, downloader, browser extension or MCP implementation.

## Empirical music questions

The following are hypotheses, not missing buttons: whether instrument-role verbs improve arrangement persistence; whether reducing prompt density improves coherence; whether Exclude reduces unintended harmonies; whether a consistent section vocabulary improves contrast; whether one- or two-voice identity assets drift less; whether guide audio improves rhythmic control in v6; whether Max reduces late-track degradation for a given genre; and whether mini outperforms other variants on a specific task.

A genre-specific success does not establish a universal recommendation. Record negative results and the conditions under which a trick fails. A useful local rule should name the model, reference type, lyric density and evaluated outcome.

## Discovery resources still requiring inspection

Four videos are registered as not watched or transcribed, including one fetch-throttled embedded video. No conclusions are attributed to their unseen content. The community resource hub and the public skill repository were selectively inspected, not exhaustively audited. Private Discord content, paid courses, private account experiments and unreleased features were outside the available evidence.

This corpus is therefore broad and traceable, not a claim to possess every hidden “secret.” The remaining gaps are recorded so that the future skill can say what it knows, identify what to inspect, and still produce useful work within supported capabilities.

## Maintenance policy

Before a release, commercial download, voice enrollment, purchase or paid batch, recheck the relevant current policy and account action. Recheck model and release-note pages when a new model appears or a documented behavior changes. Review primary feature sources periodically while the product is evolving; a proposed weekly review is a maintenance choice, not a Suno requirement.

For each change: retain the old claim; add the new source date and scope; decide whether the claim is replaced, narrowed or contradicted; update dependent workflows and test cases; run the relevant offline regression cases; then schedule authorized product checks where needed. Never overwrite a historical generation record merely because the platform has changed.

Promotion rule: a community observation becomes a locally observed result only after an actual recorded experiment. It becomes a broader recommendation only with replication across the relevant conditions. It never becomes an official product guarantee merely because many people repeat it.
