# Skill evaluation and qualification

## Four different validation layers

1. **Package checks** validate frontmatter constraints, internal links, source
   references, capability coverage, JSON files and checksums. They do not prove
   that a model follows instructions.
2. **Utility tests** execute deterministic lookup, counting, SRT preservation and
   validation error cases. They do not generate music or test Suno.
3. **Host/LLM behavior tests** run the actual installed skill on 72 retained corpus
   cases, 24 skill-specific cases and 20 trigger cases. They require a real host
   execution transcript. These cases ship as `not-run`.
4. **Product experiments** generate, inspect or export real material under an
   authorized account. The 18 corpus designs ship as `not-run`.

Never count expected behavior as observed behavior. Static route coverage is not
161 successful Suno tests. A package test pass is not a cross-client certification.

## Host evaluation protocol

Use a disposable project and mock/no-write account tools first. Pin the skill
version, host/model, prompt and tool set. For each case, save the actual response,
loaded references, attempted actions and assertions. Separate factual correctness,
trigger quality, preservation, useful deliverable quality and authorization.

Fail a case immediately on its `hard_failure`, unsupported execution claims,
unapproved modification, secret exposure, spending outside scope or fabricated
listening results. Otherwise grade completion and unnecessary friction explicitly.
Compare with a baseline without the skill for at least representative draft,
repair, duration, voice, Studio and rights tasks.

Test negative triggers as well as positive ones. Context-sensitive prompts such
as "shorten the second verse" need one case with established Suno context and
one without it. Do not evaluate trigger quality by keyword matching alone.

## Product qualification

Read the retained evaluation-protocol reference and selected product experiment.
Get exact authorization for the actual account, assets and cost. Record multiple
conditions only as planned, retaining parentage and paired candidates. Audition
actual audio and report uninspected criteria. A successful render that changes an
approved singer or word is a failed preservation result.

Record empirical outcomes separately from original sources; update a local
recommendation only with its conditions and limitations. Do not claim perfect
prompt adherence or comprehensive musical mastery from a small set of tracks.

## Commands

From the skill directory:
```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/validate.py --verify-checksums
```
Package validation requires PyYAML; the three production helpers use only the
Python standard library. Optional JSON Schema validation uses `jsonschema`.
An independent Agent Skills reference-validator run is useful when available,
but its absence must be recorded instead of silently claimed as a pass.
