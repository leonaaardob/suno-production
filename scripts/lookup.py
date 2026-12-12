#!/usr/bin/env python3
"""Offline, read-only retrieval of this skill's knowledge and provenance."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
KINDS = ("source", "feature", "claim", "workflow")
FILES = {
    "source": "source-register.json",
    "feature": "feature-matrix.json",
    "claim": "knowledge-claims.jsonl",
    "workflow": "workflows.json",
}
STOP_WORDS = frozenset("a an and are as at be by for from how i in is it of on or the to use with my this that".split())


def tokens(text: str) -> list[str]:
    """Tokenize literal text for lexical search; no semantic inference is implied."""
    return [s for s in re.findall(r"[^\W_]+", text.casefold()) if s not in STOP_WORDS]


class KnowledgeBase:
    def __init__(self, root: Path = ROOT) -> None:
        self.root = root.resolve()
        self.records: dict[str, list[dict[str, Any]]] = {}
        for kind, filename in FILES.items():
            text = (self.root / "assets" / "knowledge" / filename).read_text(encoding="utf-8")
            records = ([json.loads(line) for line in text.splitlines() if line.strip()]
                       if filename.endswith(".jsonl") else json.loads(text))
            if not isinstance(records, list) or any(not isinstance(x, dict) or not isinstance(x.get("id"), str) for x in records):
                raise ValueError(f"Malformed {kind} records")
            if len({r['id'] for r in records}) != len(records):
                raise ValueError(f"Duplicate {kind} IDs")
            self.records[kind] = records
        self.by_id = {kind: {x["id"]: x for x in records} for kind, records in self.records.items()}
        route_data = json.loads((self.root / "assets/knowledge/capability-routes.json").read_text(encoding="utf-8"))
        self.routes = {r["capability_id"]: r for r in route_data}

    def get(self, kind: str, record_id: str) -> dict[str, Any]:
        if kind not in KINDS:
            raise ValueError(f"Unknown record kind: {kind}")
        if record_id not in self.by_id[kind]:
            raise ValueError(f"No {kind} record with ID {record_id!r}; use search or the capability index")
        record = self.by_id[kind][record_id]
        result: dict[str, Any] = {"kind": kind, "record": record, "knowledge_snapshot": "2026-10-08"}
        if kind == "feature":
            result["routing"] = self.routes[record_id]
            result["workflows"] = [self.by_id["workflow"][x] for x in self.routes[record_id]["workflow_ids"]]
        source_ids = record.get("source_ids", record.get("sources", []))
        if source_ids:
            result["source_records"] = [self.by_id["source"][x] for x in source_ids]
        return result

    def search(self, query: str, kind: str = "all", limit: int = 5) -> dict[str, Any]:
        if kind not in (*KINDS, "all"):
            raise ValueError(f"Unknown record kind: {kind}")
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 20:
            raise ValueError("limit must be an integer from 1 to 20")
        terms = set(tokens(query))
        if not terms:
            raise ValueError("Provide at least one meaningful search term")
        ranked = []
        for current in KINDS if kind == "all" else (kind,):
            for record in self.records[current]:
                title = str(record.get("title", record.get("capability", record.get("claim", ""))))
                primary = record["id"] + " " + title
                whole = json.dumps(record, ensure_ascii=False)
                primary_tokens, all_tokens = set(tokens(primary)), set(tokens(whole))
                matched = terms & all_tokens
                if not matched:
                    continue
                score = 4 * len(terms & primary_tokens) + len(matched)
                if query.casefold().strip() in primary.casefold():
                    score += 8
                ranked.append((score, current, record["id"], record, sorted(matched)))
        ranked.sort(key=lambda x: (-x[0], x[1], x[2]))
        results = [{"kind": current, "id": rid, "score": score, "matched_terms": terms_found, "record": record}
                   for score, current, rid, record, terms_found in ranked[:limit]]
        return {"query": query, "search_type": "offline-lexical", "total_matches": len(ranked),
                "results": results, "knowledge_snapshot": "2026-10-08",
                "note": "A zero result does not prove absence. Try English terms or read the capability index."}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("search", help="Search a small number of matching records")
    search.add_argument("query")
    search.add_argument("--kind", choices=(*KINDS, "all"), default="all")
    search.add_argument("--limit", type=int, default=5)
    get = sub.add_parser("get", help="Retrieve an exact ID with relevant evidence")
    get.add_argument("kind", choices=KINDS)
    get.add_argument("id")
    args = parser.parse_args(argv)
    try:
        kb = KnowledgeBase()
        result = kb.search(args.query, args.kind, args.limit) if args.command == "search" else kb.get(args.kind, args.id)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        print(f"lookup: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
