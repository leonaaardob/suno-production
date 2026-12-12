#!/usr/bin/env python3
"""Read-only lyric counting and explicit timing arithmetic, not audio prediction."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import re
import sys
from typing import Any


def _number(value: float | None, name: str, *, allow_zero: bool = False) -> None:
    if value is None:
        return
    if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    invalid = value < 0 if allow_zero else value <= 0
    if invalid:
        raise ValueError(f"{name} must be {'nonnegative' if allow_zero else 'positive'}")


def analyze_lyrics(text: str, *, max_seconds: float | None = None, reserved_seconds: float = 0,
                   words_per_minute: float | None = None, max_characters: int | None = None,
                   bpm: float | None = None, beats_per_bar: float | None = None,
                   bars: int | None = None) -> dict[str, Any]:
    if not isinstance(text, str):
        raise ValueError("lyrics must be a string")
    for name, value in (("max_seconds", max_seconds), ("words_per_minute", words_per_minute),
                        ("bpm", bpm), ("beats_per_bar", beats_per_bar)):
        _number(value, name)
    _number(reserved_seconds, "reserved_seconds", allow_zero=True)
    if max_characters is not None and (isinstance(max_characters, bool) or not isinstance(max_characters, int) or max_characters < 1):
        raise ValueError("max_characters must be a positive integer")
    if bars is not None and (isinstance(bars, bool) or not isinstance(bars, int) or bars < 1):
        raise ValueError("bars must be a positive integer")
    tempo_args = (bpm, beats_per_bar, bars)
    if any(x is not None for x in tempo_args) and not all(x is not None for x in tempo_args):
        raise ValueError("bpm, beats_per_bar and bars must be supplied together")
    if max_seconds is not None and reserved_seconds >= max_seconds:
        raise ValueError("reserved_seconds must be below max_seconds")
    cleaned = text.lstrip("\ufeff")
    cues = re.findall(r"\[[^\]\n]+\]", cleaned)
    without_cues = re.sub(r"\[[^\]\n]+\]", "", cleaned)
    words = re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*", without_cues, re.UNICODE)
    nonempty_lines = [line for line in without_cues.splitlines() if line.strip()]
    warnings = ["Counts exclude bracketed spans heuristically; this does not define Suno tag syntax.",
                "Timing estimates do not measure or guarantee the duration of generated audio."]
    if re.search(r"\b(?:repeat|reprise)\b|\b[x×]\s*\d+\b", cleaned, re.I):
        warnings.append("Possible repeat shorthand found. Expand intended repetitions before counting or planning.")
    if re.search(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]", cleaned):
        warnings.append("Whitespace-style word counts are unsuitable for some scripts; do not trust a word-rate estimate without language-specific calibration.")
    if not words:
        warnings.append("No lexical words detected; this may be an instrumental or an empty lyric field.")
    estimated_lyric = len(words) * 60.0 / words_per_minute if words_per_minute else None
    estimated_total = estimated_lyric + reserved_seconds if estimated_lyric is not None else None
    word_budget = math.floor((max_seconds - reserved_seconds) * words_per_minute / 60) if max_seconds and words_per_minute else None
    score_seconds = bars * beats_per_bar * 60.0 / bpm if all(x is not None for x in tempo_args) else None
    return {
        "audit_kind": "text-and-planning-only", "word_count": len(words),
        "nonempty_lyric_lines": len(nonempty_lines), "bracketed_cue_count": len(cues),
        "character_count_unicode_codepoints": len(cleaned),
        "character_limit_supplied": max_characters,
        "character_limit_exceeded": len(cleaned) > max_characters if max_characters is not None else None,
        "assumptions": {"max_seconds": max_seconds, "reserved_seconds": reserved_seconds,
                        "words_per_minute": words_per_minute, "bpm": bpm, "beats_per_bar": beats_per_bar, "bars": bars},
        "planning_word_budget": word_budget, "estimated_lyric_seconds_at_supplied_rate": estimated_lyric,
        "estimated_total_seconds_at_supplied_rate": estimated_total,
        "planning_cap_exceeded": estimated_total > max_seconds if estimated_total is not None and max_seconds is not None else None,
        "score_seconds_at_constant_tempo": score_seconds,
        "score_note": "Bar arithmetic covers the supplied bars only, with no tempo changes, fermatas or additional tail. BPM beat unit must match beats_per_bar.",
        "measured_audio_duration_seconds": None, "delivery_duration_validated": False, "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lyrics", type=Path, help="UTF-8 lyric file; never modified")
    parser.add_argument("--max-seconds", type=float)
    parser.add_argument("--reserved-seconds", type=float, default=0, help="Explicit intro, breaks and ending allowance")
    parser.add_argument("--words-per-minute", type=float, help="User-supplied planning assumption; no default")
    parser.add_argument("--max-characters", type=int, help="User-supplied UI limit; counts Unicode codepoints, not a universal platform cap")
    parser.add_argument("--bpm", type=float)
    parser.add_argument("--beats-per-bar", type=float)
    parser.add_argument("--bars", type=int, help="Whole score bars at constant tempo; requires bpm and beats-per-bar")
    args = parser.parse_args(argv)
    try:
        text = args.lyrics.read_text(encoding="utf-8")
        fields = vars(args).copy()
        del fields["lyrics"]
        print(json.dumps(analyze_lyrics(text, **fields), ensure_ascii=False, indent=2, allow_nan=False))
        return 0
    except (OSError, UnicodeError, ValueError, OverflowError) as exc:
        print(f"lyrics_audit: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
