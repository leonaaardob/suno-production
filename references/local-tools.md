# Local helper contracts

These helpers operate on local text and bundled records. They never contact Suno,
spend credits, download songs or listen to audio. Invoke each script with Python
3.10+ from the skill directory, or by its actual absolute path. Use the host's
existing shell capability; do not grant new shell permissions just to run them.

## Knowledge lookup

```bash
python3 scripts/lookup.py search "one word repair" --kind workflow --limit 3
python3 scripts/lookup.py get feature word-level-edit
python3 scripts/lookup.py get claim no-api-verification
python3 scripts/lookup.py get source v6-faq
```

`search` accepts `source`, `feature`, `claim`, `workflow` or `all`; `limit` is 1–20.
`get` requires one exact record ID and returns associated provenance and routing
where relevant. Search is lexical; use English terms or the Markdown index when
results are weak. A zero-result search is not a capability-absence finding.

Exit 0 returns JSON on stdout. Bad inputs, unknown exact IDs or missing files
return exit 2 and a diagnostic on stderr. No files are written.

## Lyrics and timing arithmetic

```bash
python3 scripts/lyrics_audit.py lyrics.txt
python3 scripts/lyrics_audit.py lyrics.txt --max-seconds 180 --reserved-seconds 24 --words-per-minute 95
python3 scripts/lyrics_audit.py lyrics.txt --bpm 120 --beats-per-bar 4 --bars 16
```

No words-per-minute rate or field cap is assumed. The sample rate is an explicit
illustrative input, not a Suno recommendation. Repeated lyrics must be expanded;
bracket removal is a counting heuristic, not a guarantee that Suno parses tags.
Apostrophes inside a word are retained in tokenization. Some scripts require
language-specific calibration rather than whitespace-like word counting.

Rate arithmetic estimates `word_count * 60 / words_per_minute`, then adds the
supplied non-vocal reserve. Bar arithmetic estimates `bars * beats_per_bar * 60 /
bpm` for those bars only. Match the BPM beat unit to beats-per-bar. Neither is a
measurement of generated audio, and neither accepts a final duration requirement.

`--max-characters` checks an explicitly supplied cap in Unicode codepoints. It does
not establish the product's field limit or the UI's precise counting convention.
Exit 0 means the audit ran, not that every planning constraint passed; inspect
`planning_cap_exceeded` and `character_limit_exceeded`. Exit 2 means invalid input.
No files are written. No audio duration is filled in by this helper.

## Approved SRT word patch

Read the subtitle and agree the exact word changes first. Compute SHA-256 from the
original bytes, not a newline-normalized copy. Populate the patch template:

```json
{
  "schema_version": "1.0",
  "source_sha256": "REPLACE_WITH_THE_64_HEX_INPUT_SHA256",
  "patches": [
    {
      "cue_id": 2,
      "before": "misdetected word",
      "after": "approved word",
      "expected_occurrences": 1
    }
  ]
}
```

The displayed hash is intentionally not a valid ready-to-run value. Replace it
with the actual input hash. A missing or stale hash is an error, not a warning.
The blank bundled template is deliberately unexecutable until populated.

```bash
python3 scripts/patch_srt.py song.srt approved-patches.json
python3 scripts/patch_srt.py song.srt approved-patches.json --output song.corrected.srt
```

The first command previews the exact changes without writing. The second writes
only a new output file. Do not supply `--output` when the user requested a list of
corrections only. An existing output or the source path is never overwritten.

Patches are evaluated against the original cue text, with lexical boundaries,
then applied as non-overlapping replacements. Unknown cues, ambiguous occurrence
counts, overlapping patches, markup changes and newline/control-character
insertion are rejected. Cue headers, timestamps, newline sequences and a UTF-8
BOM are preserved. This helper supports canonical UTF-8 SRT, not VTT, every
subtitle dialect or invalid files that need structural repair.

A successful report contains the source/output hashes, changed cues and exact
replacements. Only a written result has `output_path`. Exit 2 means a rejected
patch or I/O problem; preserve the original and resolve the specific cause.
This corrects transcript text, never the recording, and performs no recognition.

## Package validation

```bash
python3 scripts/validate.py
python3 scripts/validate.py --verify-checksums
python3 -m unittest discover -s tests -v
```

Validation is a development operation and needs PyYAML. JSON Schema tests also
need jsonschema. Neither dependency is needed for the production helpers above.
Package validator exit 0 means its local checks passed; exit 1 means they failed.
Inspect its JSON errors instead of suppressing them. Checksums cover all shipped
files except CHECKSUMS.sha256 itself. Python caches and local development
artifacts are excluded from release packaging.
