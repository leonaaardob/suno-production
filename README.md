# Suno Production — Agent Skill

Version **1.1.0** · Corpus **2026-10-08** · MCP contract **2026-12-12** · Skill ID **suno-production**

A portable, source-grounded production skill for Suno v6 and its surrounding
application. It turns a musical brief into ready-to-use inputs, selects scoped
repair and production workflows, and protects accepted material. Read SKILL.md
as the entrypoint; do not paste the entire reference library into every prompt.

## Included

The package retains 102 source records, 161 capability records with explicit
routing, 62 atomic claims, 51 workflows, 32 original prompt templates, 72 corpus
behavior cases and 18 product-experiment designs. It adds the executable skill
instructions, task templates, a strict session schema, 24 skill-behavior cases,
20 trigger cases and tested local utilities.

The 11 knowledge modules and workflow families cover songwriting, multilingual
lyrics, strict delivery duration, references, identities, editing, Studio, MIDI,
synthesis, effects, automation, stems, Sounds, Speech, mobile, exports, library
organization, publication and operating limits. Coverage is relative to the
dated corpus, not a guarantee of future features or every account entitlement.

Version 1.1 adds the official Suno MCP execution overlay: 61 full host tool
contracts, routes for all 161 corpus capabilities and 51 workflows, four new
MCP workflows, project execution preferences and separate budget ledgers.
See [MCP reference](references/mcp/README.md) and
[configuration](references/mcp/configuration.md).

## Installation

Extract the ZIP. Its single root folder must remain `suno-production`, matching
the frontmatter name. Preserve the entire folder, not only SKILL.md.

For a new **Codex** personal installation, copy that folder to:
```text
~/.agents/skills/suno-production/
```
A project-scoped installation goes under `.agents/skills/suno-production/`.
Invoke explicitly with `$suno-production`. Codex supports discovery from these
locations; `agents/openai.yaml` supplies optional display metadata. See the
[official Codex skills documentation](https://developers.openai.com/codex/skills).

For a new **Claude Code** personal installation, copy the same folder to:
```text
~/.claude/skills/suno-production/
```
A project-scoped installation goes under `.claude/skills/suno-production/`.
Invoke with `/suno-production`. See the
[official Claude Code skills documentation](https://code.claude.com/docs/en/skills).

For another Agent Skills client, use its documented skill-loading location or
import mechanism. This ZIP is a portable skill package, not a universal plugin
manifest. Do not assume uploading the ZIP to an ordinary chat installs it.

Before replacing an existing installation, preserve it outside scanned skill
folders so that two versions do not compete. Do not change global agent settings,
add permissions, use sudo or install dependencies merely to make the skill visible.
Verify discovery and the loaded version in the actual host. Reload/restart only
when the new skill is not detected. No host installation is performed by this archive.

## Normal use

Examples of requests in any conversational language:
```text
Use suno-production to prepare an original French reggae song under three minutes.
Fix only this detected word in the SRT. Keep every timestamp unchanged.
Plan a Suno Studio arrangement that preserves this accepted vocal.
Prepare synchronized stems and a delivery checklist for this approved track.
```
Technical documentation and prompt direction are English; requested lyrics and
scripts keep their creative language. The skill does not impose a global genre,
age limit or duration inherited from another project.

Choose manual or automatic mode for each project. For automatic mode, connect
the official Suno MCP in your host through its supported connection flow. The
skill discovers available tools and checks actual account entitlements. It
does not install the connector or bundle credentials. The same production
methodology remains available in manual mode.

## Local helpers

Run from the skill directory, or invoke a script by its actual absolute path.
The scripts resolve bundled knowledge relative to their own location.
```bash
python3 scripts/lookup.py search "strict duration" --kind workflow --limit 3
python3 scripts/lookup.py get feature word-level-edit
python3 scripts/lookup.py get workflow subtitle-word-repair
python3 scripts/lookup.py get source v6-faq
python3 scripts/mcp_reference.py tool audio-create
python3 scripts/mcp_reference.py workflow music-video-production
python3 scripts/mcp_reference.py capability word-level-edit
python3 scripts/lyrics_audit.py lyrics.txt --max-seconds 180 --reserved-seconds 24 --words-per-minute 95
python3 scripts/patch_srt.py song.srt approved-patches.json
python3 scripts/patch_srt.py song.srt approved-patches.json --output song.corrected.srt
```
The last command is the only production helper that writes a file, and only to a
new output path. Its default is a dry run. The patch manifest requires the SHA-256
of the exact input bytes and exact approved word replacements. It does no speech
recognition and cannot verify the words against audio by itself.

The sample words-per-minute value is an explicitly supplied planning assumption,
not a recommended Suno preset or duration prediction. `lyrics_audit.py --help`
also documents constant-tempo bar arithmetic and optional field-length checks.

## Validation

Python 3.10+ is sufficient for lookup, lyric auditing and SRT patching. Package
validation additionally needs PyYAML; optional session-schema tests use jsonschema.
Development dependencies are listed in requirements-dev.txt.
```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/validate.py --verify-checksums
```
See `quality/validation-report.json` for the tests actually executed in this
release. The 96 LLM behavior cases, 20 trigger cases and 18 product experiments
remain separate and unrun unless a real result record says otherwise. No audio
was generated or auditioned as part of packaging the skill.

## Execution boundary

No Suno connector, credentials, downloader or API client is included.
Drafting works without an account integration. Automatic generation, editing,
export, voice enrollment or publication uses the host-provided authorized official
Suno MCP and current account checks. Some Studio and library actions remain
manual; inspect the explicit route rather than assuming parity. Installing a knowledge skill does not grant those
capabilities. All sensitive actions retain the user's scope and permission.

## Format and provenance

The core uses the [Agent Skills specification](https://agentskills.io/specification):
YAML frontmatter, a concise SKILL.md, relative references, optional scripts and
assets, with on-demand loading. See [creator guidance](https://agentskills.io/skill-creation/best-practices).
The optional OpenAI metadata does not change the vendor-neutral core.

Source descriptions and research review statuses are inherited from the supplied
corpus, not represented as a new audit of all 102 resources. Standards documentation
was checked while building this package. See quality/provenance.json and NOTICE.md.
No open-source license is imposed on your project by this delivery; choose one
before public distribution. Third-party source rights remain with their owners.
