#!/usr/bin/env python3
"""Read or compare dated host-exposed Suno MCP contracts; never call Suno."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def digest(contract: str) -> str:
    return hashlib.sha256(contract.encode("utf-8")).hexdigest()

def index_records(records: list[dict], key: str) -> dict:
    if not isinstance(records, list):
        raise ValueError("Expected a list of records")
    result = {}
    for record in records:
        name = record[key]
        if name in result:
            raise ValueError(f"Duplicate {key}: {name}")
        result[name] = record
    return result

def contracts(root: Path = ROOT) -> dict:
    folder = root / "assets/mcp"
    manifest = read_json(folder / "manifest.json")
    result = {}
    for path in sorted(folder.glob("*-[0-9].json")):
        for name, record in index_records(read_json(path), "name").items():
            if name in result:
                raise ValueError(f"Duplicate tool: {name}")
            if manifest["tools"].get(name) != {
                "file": path.name, "sha256": digest(record["contract"])
            }:
                raise ValueError(f"Contract fingerprint or location mismatch: {name}")
            result[name] = record
    if len(result) != manifest["tool_count"] or set(result) != set(manifest["tools"]):
        raise ValueError("Tool inventory differs from manifest")
    return result

def compare(old: dict, new: list[dict]) -> dict:
    current = index_records(new, "name")
    common = set(old) & set(current)
    changed = sorted(k for k in common if digest(old[k]["contract"]) != digest(current[k]["contract"]))
    return {"added": sorted(set(current)-set(old)), "removed": sorted(set(old)-set(current)),
            "changed": changed, "unchanged": sorted(common-set(changed))}

def routes(kind: str, root: Path = ROOT) -> dict:
    if kind not in ("workflow", "capability"):
        raise ValueError("Unknown route type")
    return index_records(read_json(root / "assets/mcp" / f"{kind}-routes.json"), "id")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=["tool", "workflow", "capability", "list", "diff"])
    parser.add_argument("value", nargs="?")
    args = parser.parse_args()
    try:
        if args.kind == "list":
            result = sorted(contracts())
        elif args.kind == "diff":
            if not args.value:
                raise ValueError("Provide a normalized name/contract JSON array")
            result = compare(contracts(), read_json(Path(args.value)))
        else:
            if not args.value:
                raise ValueError("Provide an exact operation or route ID")
            result = (contracts() if args.kind == "tool" else routes(args.kind))[args.value]
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, f"{exc}\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
