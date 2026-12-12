# Voices, Personas and musical identity

> The original 2026-10-08 application knowledge below is retained. For official MCP execution, use the newer [contract and surface-specific limits](mcp/README.md) and [execution overlay](mcp/execution.md). The MCP does not expose every UI feature; its live signature and grants govern actual calls.

“Make it sound like me” has several meanings. Resolve whether the user wants their verified singing voice, a recurring synthetic singer, a stable band's sound, familiar taste, a writing style or a playlist's overall atmosphere. Selecting every identity feature at once makes the result harder to diagnose.

## Six distinct identity mechanisms

| Mechanism | What it is for | What it is not |
|---|---|---|
| Voices | A verified profile of the creator's own voice | General permission to clone any consenting person |
| Persona / Style Persona | Reusing the vocal/style essence of a song | A guaranteed identical human voice or exact melody |
| Inspire / Inspo | Creating from the style of a playlist of the creator's music | A private model trained from an arbitrary public catalog |
| Custom Model | A private model based on a collection of the creator's songs | A general external fine-tuning API |
| My Taste | Account-level personalization from activity/preferences | An explicit sonic contract reproduced identically across accounts |
| Lyricist | A saved writing-style aid in the lyric workflow | A voice profile or a guarantee of audio performance |

Sources: [voices-setup](source-register.md#voices-setup) [personas](source-register.md#personas) [inspire](source-register.md#inspire) [custom-models](source-register.md#custom-models) [my-taste](source-register.md#my-taste) [release-notes](source-register.md#release-notes)

## Voices: enrollment and preparation

The setup guide requires the user's **own voice**, verified with a spoken phrase. It documents a reference lasting 15 seconds to 4 minutes, from which up to the best two minutes can be selected. Quiet, isolated vocal material is preferable; singing embedded in music can be separated. Availability depends on age and location, with the feature restricted to adults. These enrollment limits must not be confused with ordinary music-upload limits. [voices-setup](source-register.md#voices-setup)

Official preparation advice emphasizes a quiet environment, practice, an expressive take and enough usable material; around a minute is suggested where feasible. Match the intended vocal behavior to the musical role, then explore other genres intentionally. The page also describes web and mobile availability and trial access. [voice-tips](source-register.md#voice-tips)

Proposed recording protocol: retain an unprocessed original, remove avoidable interruptions, capture several comfortable phrases, and include the articulation that defines the intended voice. Do not use aggressive pitch correction or spacious reverb as a substitute for a clean source. Separate technical input quality from the singer's emotional performance. A technically clean but unrepresentative sample may still be the wrong reference for the project.

## Migration and privacy

The Voices FAQ's instruction to select v5.5 is obsolete. Use a current available model, not that retired selection. The FAQ also distinguishes private access to the profile from downstream use of songs: allowing remixes of an output can expose that voice through derivative songs even though another user cannot directly select the original private profile. Check remix settings before public release. [voices-faq](source-register.md#voices-faq) [v6-faq](source-register.md#v6-faq)

A user's consent to record a friend is not the same as Suno allowing enrollment of the friend's voice under that user's profile. Do not offer a workaround to ownership verification. For a child-safe project, ordinary original lyrics and an appropriate generated performance are different from creating a child voice profile; keep the platform's age and own-voice requirements intact. [voices-setup](source-register.md#voices-setup)

## Personas and recurring singers

Personas preserve aspects of a song's voice/style and can populate the style prompt. The older help describes a public/private setting; review that choice before saving. They are useful references but not exact speaker-ID guarantees. [personas](source-register.md#personas)

Proposed evaluation uses the same short diagnostic lyric across songs: listen for vowels, consonants, register transitions, rasp, vibrato, rhythm and lead placement. Do not rate identity only on average pitch. A singer can keep their register while changing articulation; a faithful voice can still be mixed too far behind the band.

When a Persona and a written prompt disagree, establish which is the authority. Remove redundant or contradictory style text before increasing influence. Never silently replace an accepted Persona with a new one simply because it generates an attractive unrelated voice.

## Playlist identity and Custom Models

Inspire uses a playlist of the creator's own music. Its official guidance suggests a small coherent selection—roughly three to five tracks—for a focused direction. Use it for shared mood, tempo and instrumentation, not exact copying. [inspire](source-register.md#inspire)

Custom Models are documented for Pro/Premier, with up to three models and at least six owned songs. They remain private. The v6 migration upgrades these models, so historical examples should be requalified rather than assumed equivalent. [custom-models](source-register.md#custom-models) [v6-faq](source-register.md#v6-faq)

Proposed curation: choose representative tracks rather than the largest possible collection. Label deliberate exceptions. Separate incompatible projects into different reference groups. Keep a holdout brief not used in curation so a model can be tested for useful generalization instead of merely matching one familiar track.

## My Taste and Lyricist

My Taste personalizes the experience from the account's activity and can be edited or disabled. For a cross-account prompt test, capture its state and disable it when the aim is to isolate the prompt. For ordinary production, it can remain a deliberate creative input. [my-taste](source-register.md#my-taste)

The release notes introduce Lyricist alongside an upgraded lyric editor, including writing-style examples, natural-language edits, rhymes/variations and section-oriented drafting. Treat this as text authorship assistance, not audio-level control. A character's writing voice belongs in a lyric profile, not in the vocal timbre field. [release-notes](source-register.md#release-notes)

## A reusable sonic identity file

The proposed identity record stores: project name; approved references; primary genre; rhythmic tendencies; lead description; instrument roles; harmonic habits; spatial treatment; lyric voice; prohibited clichés; approved variations; rejected examples with reasons; and the evidence for each preference. Add a review date and the model used. This is production memory, not a claim that one permanent prompt will survive every model update.
