# Rights, credits and operating limits

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

This chapter summarizes documented Suno operating rules as of 8 October 2026. It is not a legal opinion about a particular recording, territory, distributor or client agreement. A commercial release should recheck current terms and source permissions.

## Three separate questions

First, may the input be uploaded and used for the intended transformation? Second, what contractual rights does Suno grant for the resulting output? Third, does the result qualify for copyright protection or a distributor's acceptance rules? Paying for a plan does not answer all three. Suno itself distinguishes ownership from copyright eligibility. [copyright-status](source-register.md#copyright-status)

The terms require appropriate rights in uploaded material and restrict voice-profile creation to the user's own voice. They also prohibit unauthorized scraping/automated access, protection circumvention and stream-ripping outside permitted download routes. Do not design the skill around bypassing the product's export restrictions or concealing provenance. [terms](source-register.md#terms)

## Commercial eligibility changed

The paid-rights help now ties commercial-use grants to songs downloaded while subscribed. Preserve the song's identity, the relevant paid-download record and the terms date, not merely a screenshot showing that the user has a subscription today. [paid-rights](source-register.md#paid-rights)

The October 6 remix-monetization update explicitly distinguishes the original creator from someone remixing another creator's work. It describes a paid-download route for the creator's own work, including eligible material originally made on a free plan. Another creator's remix remains ineligible for monetization under that page. This is not a license for unrelated third-party lyrics, melodies, samples or recordings. [remix-monetization](source-register.md#remix-monetization)

An older page says subscribing does not automatically grant retroactive rights. Keep it as historical context, not as a reason to deny the newer explicit route. Subscription alone and use of the applicable paid download are different events. If the account's actual flow does not make eligibility clear, stop the release decision and obtain written clarification from Suno. [retroactive-rights-legacy](source-register.md#retroactive-rights-legacy) [remix-monetization](source-register.md#remix-monetization)

## Keep two credit ledgers

**Generation credits** pay for creation or processing operations. **Song-download allowances** govern eligible exports of songs. Do not subtract both from a single undifferentiated balance, and do not call a listening/offline cache an authorized commercial download.

The plan documentation lists Free at 50 credits per day, Pro at 2,500 per month, and Premier at 10,000 per month. The current pricing page corroborates these pools. The reset guide uses UTC for Free and the billing cycle for paid pools, and describes daily credits after a paid monthly pool is exhausted. [plan-credit-pools](source-register.md#plan-credit-pools) [credit-reset](source-register.md#credit-reset)

Current pricing states that included credits do not roll over, while purchased top-up credits do not expire but need an active subscription to be used. The displayed $8 Pro and $24 Premier figures in the inspected page were **annual-billing monthly equivalents**, not a verified monthly-checkout quote for every location. Taxes and store billing may differ; use actual checkout for a purchase. [pricing](source-register.md#pricing)

## Cost facts and uncertainty

The v6 FAQ documents a standard Create producing two songs for ten credits total, with additional cost possible for richer input operations and Max Mode. Exact operation pricing should be read before running it. [v6-faq](source-register.md#v6-faq)

Stem-processing costs and Get MIDI belong in the generation ledger; download allowances are separate. The advanced-stem guide's terminology should be verified against the selected separation action rather than extrapolated into a universal price per output. [advanced-stems](source-register.md#advanced-stems) [studio-export](source-register.md#studio-export)

For an experimental plan, record both the displayed maximum authorized charge and the actual post-action change. A proposed budget formula is:

`estimated_generation_cost = sum(planned_action_count × observed_action_price)`

This is accounting, not a claim that every action in a creative session has the same tariff. Do not infer a failed action's refund behavior unless the applicable policy or account history establishes it.

## Download allowances

The current help lists up to seven lifetime Free trial downloads, twenty monthly Pro song downloads and sixty monthly Premier song downloads. Trial eligibility wording differs between the policy announcement and simplified help, so inspect the account rather than promising a fresh allowance. Paid allowances reset on the billing cycle and do not roll over. [download-allowance](source-register.md#download-allowance) [download-policy](source-register.md#download-policy)

The download-counting article says the same song can be downloaded again, in additional available formats or with existing stems, without consuming another song download. Studio exports have a distinct unlimited workflow described in the Studio launch/policy. These routes should not be conflated or used to claim a right to bypass restrictions. [download-counting](source-register.md#download-counting) [studio-launch](source-register.md#studio-launch)

## Input and output rights record

For each asset, record creator, ownership/license basis, intended use, restrictions and whether it contains an identifiable voice. For an output, record parent songs and uploaded material, original creator, generation date, model, subscription context, paid-download eligibility evidence and release authorization. Do not invent a “copyright certificate” from those fields; it is a provenance record.

For collaboration, distinguish rights in lyrics, composition, performance, recording and artwork. A public-domain composition does not necessarily make a modern recording public domain. A platform's remix button does not replace permission from all relevant rights holders. These distinctions are general rights-management principles; project-specific advice needs current jurisdictional review.

## Action boundaries for the future skill

Drafting a prompt, analyzing a source and preparing a release checklist are non-publishing work. Generating on an account may spend credits. Uploading an unreleased client recording, enrolling a voice, publishing an album, changing remix permissions, making a purchase and deleting material have additional consequences. The skill must obtain the appropriate authorization for those actions and report actual completion, not just its intended plan.

A creative brief should not silently become permission to publish. A request for a free workflow should not silently become permission to purchase credits. A request to improve a song should not silently become permission to replace the creator's voice or discard the original.
