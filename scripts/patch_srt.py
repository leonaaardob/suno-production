#!/usr/bin/env python3
"""Preview/apply approved word-only SRT patches; preserve timing and original bytes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from typing import Any

TIME_LINE = re.compile(r"^\s*(\d{2,}:\d{2}:\d{2},\d{3})[ \t]+-->[ \t]+(\d{2,}:\d{2}:\d{2},\d{3})(?:[ \t]+[^\r\n]*)?$")


def _milliseconds(value: str) -> int:
    hours, minutes, tail = value.split(":")
    seconds, millis = tail.split(",")
    h, m, s, ms = map(int, (hours, minutes, seconds, millis))
    if m >= 60 or s >= 60:
        raise ValueError("Invalid SRT timestamp component")
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def parse_cues(text: str) -> list[dict[str, Any]]:
    """Parse canonical SRT without normalizing whitespace or newlines."""
    lines = text.splitlines(keepends=True)
    starts, pos = [], 0
    for line in lines:
        starts.append(pos)
        pos += len(line)
    cues, ids, i = [], set(), 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        cue_line = lines[i].strip()
        if i == 0:
            cue_line = cue_line.lstrip("\ufeff")
        if not re.fullmatch(r"[0-9]+", cue_line):
            raise ValueError(f"Expected a numeric cue ID at line {i + 1}")
        cue_id = int(cue_line)
        if cue_id in ids:
            raise ValueError(f"Duplicate cue ID {cue_id}")
        ids.add(cue_id)
        if i + 1 >= len(lines):
            raise ValueError(f"Missing timestamp for cue {cue_id}")
        timing = lines[i + 1].rstrip("\r\n")
        match = TIME_LINE.fullmatch(timing)
        if not match or _milliseconds(match[2]) < _milliseconds(match[1]):
            raise ValueError(f"Invalid timestamp for cue {cue_id}")
        start_line = i + 2
        end_line = start_line
        while end_line < len(lines) and lines[end_line].strip():
            end_line += 1
        if end_line == start_line:
            raise ValueError(f"Cue {cue_id} has no text")
        begin = starts[start_line]
        end = starts[end_line] if end_line < len(lines) else len(text)
        cues.append({"cue_id": cue_id, "timing": timing, "start": begin, "end": end,
                     "text": text[begin:end], "header": lines[i] + lines[i + 1]})
        i = end_line
    if not cues:
        raise ValueError("No SRT cues found")
    return cues


def apply_patches(raw: bytes, manifest: dict[str, Any]) -> tuple[bytes, dict[str, Any]]:
    if not isinstance(manifest, dict) or manifest.get("schema_version") != "1.0":
        raise ValueError("Expected a patch manifest with schema_version '1.0'")
    if set(manifest) != {"schema_version", "source_sha256", "patches"}:
        raise ValueError("Patch manifest fields must be schema_version, source_sha256 and patches")
    expected_hash = manifest.get("source_sha256")
    if not isinstance(expected_hash, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", expected_hash):
        raise ValueError("Set source_sha256 to the SHA-256 of the exact input bytes before patching")
    source_hash = hashlib.sha256(raw).hexdigest()
    if source_hash != expected_hash.lower():
        raise ValueError("Source hash mismatch: do not apply a patch approved for different input bytes")
    patches = manifest.get("patches")
    if not isinstance(patches, list) or not patches:
        raise ValueError("At least one explicitly approved patch is required")
    text = raw.decode("utf-8")  # Preserve a UTF-8 BOM, when present.
    cues = parse_cues(text)
    by_id = {cue["cue_id"]: cue for cue in cues}
    edits: list[tuple[int, int, str]] = []
    changes = []
    for patch in patches:
        fields = {"cue_id", "before", "after", "expected_occurrences"}
        if not isinstance(patch, dict) or set(patch) != fields:
            raise ValueError("Each patch needs exactly cue_id, before, after and expected_occurrences")
        cue_id, before, after, expected = (patch[k] for k in ("cue_id", "before", "after", "expected_occurrences"))
        if isinstance(cue_id, bool) or not isinstance(cue_id, int) or cue_id not in by_id:
            raise ValueError(f"Unknown cue ID {cue_id!r}")
        if isinstance(expected, bool) or not isinstance(expected, int) or expected < 1:
            raise ValueError("expected_occurrences must be a positive integer")
        if not all(isinstance(x, str) and x.strip() for x in (before, after)):
            raise ValueError("before and after must be nonempty strings")
        if before == after:
            raise ValueError("A patch must change its approved text")
        if any(re.search(r"[\x00-\x1f\x7f-\x9f<>\u2028\u2029]", x) or "-->" in x for x in (before, after)):
            raise ValueError("Word-only patches cannot alter line structure, timestamps or markup")
        cue = by_id[cue_id]
        boundary_left = r"(?<!\w)" if re.match(r"\w", before[0]) else ""
        boundary_right = r"(?!\w)" if re.match(r"\w", before[-1]) else ""
        matches = list(re.finditer(boundary_left + re.escape(before) + boundary_right, cue["text"]))
        if len(matches) != expected:
            raise ValueError(f"Cue {cue_id}: expected {expected} occurrence(s) of {before!r}, found {len(matches)}")
        markup = [m.span() for m in re.finditer(r"<[^>\r\n]*>", cue["text"])]
        for match in matches:
            if any(match.start() < end and match.end() > begin for begin, end in markup):
                raise ValueError("A patch would modify subtitle markup rather than lyric words")
            edits.append((cue["start"] + match.start(), cue["start"] + match.end(), after))
        changes.append({"cue_id": cue_id, "before": before, "after": after, "occurrences": len(matches)})
    edits.sort(key=lambda x: x[0])
    if any(a[1] > b[0] for a, b in zip(edits, edits[1:])):
        raise ValueError("Overlapping patches are not allowed; approve one non-overlapping correction")
    updated = text
    for begin, end, replacement in reversed(edits):
        updated = updated[:begin] + replacement + updated[end:]
    after_cues = parse_cues(updated)
    if [(c['cue_id'], c['header']) for c in cues] != [(c['cue_id'], c['header']) for c in after_cues]:
        raise ValueError("Internal preservation failure: cue headers changed")
    if re.findall(r"\r\n|\r|\n", text) != re.findall(r"\r\n|\r|\n", updated):
        raise ValueError("Internal preservation failure: newline sequence changed")
    result = updated.encode("utf-8")
    report = {"status": "preview", "source_sha256": source_hash,
              "output_sha256": hashlib.sha256(result).hexdigest(), "cue_count": len(cues),
              "changed_cues": sorted({x['cue_id'] for x in changes}), "changed_occurrences": len(edits),
              "cue_headers_preserved": True, "newline_sequence_preserved": True,
              "changes": changes, "audio_inspected": False, "audio_modified": False}
    return result, report


def write_new_output(path: Path, data: bytes, source: Path) -> None:
    if path.resolve() == source.resolve():
        raise ValueError("Output must not replace the input file")
    # Exclusive creation: no clobber, including existing symlinks. Private permissions.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
    except BaseException:
        path.unlink(missing_ok=True)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("manifest", type=Path, help="Approved exact patches with input SHA-256")
    parser.add_argument("--output", type=Path, help="Create a new file; without this flag, preview only")
    args = parser.parse_args(argv)
    try:
        raw = args.input.read_bytes()
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        updated, report = apply_patches(raw, manifest)
        if args.output is not None:
            write_new_output(args.output, updated, args.input)
            report.update(status="written", output_path=str(args.output.resolve()))
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (OSError, UnicodeError, ValueError, TypeError, KeyError) as exc:
        print(f"patch_srt: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
