#!/usr/bin/env python3
"""Validate this Agent Skills package; this is not Suno or LLM behavior testing."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
IGNORE_PARTS = {"__pycache__", ".git", ".venv", ".pytest_cache"}


def package_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*") if p.is_file()
                  and not any(part in IGNORE_PARTS for part in p.relative_to(root).parts)
                  and p.name != ".DS_Store" and p.suffix not in (".pyc", ".pyo"))


def load_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    try:
        import yaml
    except ImportError as exc:
        raise ValueError("Package validation requires PyYAML. Install requirements-dev.txt in a development environment; production helpers do not need it.") from exc

    class UniqueLoader(yaml.SafeLoader):
        pass

    def unique_mapping(loader: Any, node: Any, deep: bool = False) -> dict:
        mapping = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in mapping:
                raise ValueError(f"Duplicate YAML key: {key}")
            mapping[key] = loader.construct_object(value_node, deep=deep)
        return mapping

    UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError("SKILL.md must start with YAML frontmatter and a closing --- line")
    try:
        data = yaml.load(match[1], Loader=UniqueLoader)
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid frontmatter YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("Frontmatter must be a mapping")
    return data, match[2]


def check_frontmatter(data: dict[str, Any], folder_name: str, body: str) -> list[str]:
    errors = []
    allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
    if set(data) - allowed:
        errors.append("Nonstandard frontmatter fields: " + ", ".join(sorted(set(data) - allowed)))
    name = data.get("name")
    if not isinstance(name, str) or not 1 <= len(name) <= 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append("name must be 1-64 lowercase letters/digits with nonrepeating internal hyphens")
    if name != folder_name:
        errors.append("name must match the skill directory name")
    description = data.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append("description must be a nonempty string of at most 1024 characters")
    if "compatibility" in data:
        value = data["compatibility"]
        if not isinstance(value, str) or not value.strip() or len(value) > 500:
            errors.append("compatibility must be a nonempty string of at most 500 characters")
    for key in ("license", "allowed-tools"):
        if key in data and (not isinstance(data[key], str) or not data[key].strip()):
            errors.append(f"{key} must be a nonempty string")
    if "metadata" in data and (not isinstance(data["metadata"], dict)
       or any(not isinstance(k, str) or not isinstance(v, str) for k, v in data["metadata"].items())):
        errors.append("metadata must map strings to strings")
    if not body.strip():
        errors.append("Skill instruction body is empty")
    return errors


def _anchors(text: str) -> set[str]:
    result = set(re.findall(r'<a\s+id=["\']([^"\']+)["\']', text))
    seen: dict[str, int] = {}
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        value = re.sub(r"[^\w\- ]", "", heading.casefold()).replace(" ", "-")
        occurrence = seen.get(value, 0)
        seen[value] = occurrence + 1
        result.add(value if occurrence == 0 else f"{value}-{occurrence}")
    return result


def check_links(root: Path) -> tuple[list[str], int]:
    errors, checked = [], 0
    for path in package_files(root):
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            parts = urlsplit(target)
            local = unquote(parts.path)
            resolved = (path.parent / local).resolve() if local else path.resolve()
            if not resolved.is_relative_to(root.resolve()):
                errors.append(f"Link escapes package in {path.relative_to(root)}: {target}")
                continue
            if not resolved.is_file():
                errors.append(f"Broken link in {path.relative_to(root)}: {target}")
                continue
            if parts.fragment and resolved.suffix == ".md":
                if unquote(parts.fragment) not in _anchors(resolved.read_text(encoding="utf-8")):
                    errors.append(f"Missing fragment in {path.relative_to(root)}: {target}")
            checked += 1
    return errors, checked


def read_records(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8")
    value = ([json.loads(line) for line in text.splitlines() if line.strip()]
             if path.suffix == ".jsonl" else json.loads(text))
    if not isinstance(value, list) or any(not isinstance(x, dict) for x in value):
        raise ValueError(f"Expected object records in {path.name}")
    return value


def verify_checksums(root: Path) -> tuple[list[str], int]:
    errors = []
    manifest = root / "CHECKSUMS.sha256"
    if not manifest.is_file():
        return ["CHECKSUMS.sha256 is missing"], 0
    entries = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  (.+)", line)
        if not match:
            errors.append("Malformed checksum line")
            continue
        digest, name = match.groups()
        if name in entries:
            errors.append(f"Duplicate checksum path: {name}")
        entries[name] = digest
        path = (root / name).resolve()
        if not path.is_relative_to(root.resolve()):
            errors.append(f"Checksum path escapes package: {name}")
        elif not path.is_file():
            errors.append(f"Missing checksum target: {name}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append(f"Checksum mismatch: {name}")
    actual = {p.relative_to(root).as_posix() for p in package_files(root) if p != manifest}
    if actual != set(entries):
        errors.append(f"Checksum inventory mismatch: unlisted={sorted(actual-set(entries))}, absent={sorted(set(entries)-actual)}")
    return errors, len(entries)


def validate_package(root: Path = ROOT, *, integrity: bool = False) -> dict[str, Any]:
    root = root.resolve()
    errors: list[str] = []
    stats: dict[str, Any] = {}
    try:
        frontmatter, body = load_frontmatter(root / "SKILL.md")
        errors.extend(check_frontmatter(frontmatter, root.name, body))
        full_text = (root / "SKILL.md").read_text(encoding="utf-8")
        stats.update(skill_lines=len(full_text.splitlines()), skill_body_words=len(body.split()),
                     description_characters=len(frontmatter.get("description", "")))
        if stats["skill_lines"] >= 500:
            errors.append("Package policy: keep SKILL.md below 500 lines")
        if "/mnt/data/" in full_text or "sandbox:/" in full_text:
            errors.append("SKILL.md contains a build-environment absolute path")
        metadata = json.loads((root / "quality/package-metadata.json").read_text(encoding="utf-8"))
        if frontmatter.get("metadata", {}).get("version") != metadata.get("version"):
            errors.append("Skill and package versions disagree")
        source_records = read_records(root / "assets/knowledge/source-register.json")
        feature_records = read_records(root / "assets/knowledge/feature-matrix.json")
        workflow_records = read_records(root / "assets/knowledge/workflows.json")
        claim_records = read_records(root / "assets/knowledge/knowledge-claims.jsonl")
        route_records = read_records(root / "assets/knowledge/capability-routes.json")
        collections = {"source": source_records, "feature": feature_records,
                       "workflow": workflow_records, "claim": claim_records}
        for kind, records in collections.items():
            ids = [x["id"] for x in records]
            if len(set(ids)) != len(ids):
                errors.append(f"Duplicate {kind} record IDs")
            stats[kind + "_count"] = len(records)
            if len(records) != metadata.get(kind + "_count"):
                errors.append(f"{kind} count disagrees with package metadata")
        source_ids = {x["id"] for x in source_records}
        workflow_ids = {x["id"] for x in workflow_records}
        feature_ids = {x["id"] for x in feature_records}
        for kind, records in collections.items():
            if kind == "source":
                continue
            for record in records:
                ids = record.get("source_ids", record.get("sources", []))
                corpus_self_report = (kind == "claim"
                    and record.get("assertion_type") in {"research-method", "verification-gap"}
                    and record.get("evidence_class") in {"proposed", "access-limited"}
                    and record.get("operationally_verified") is False)
                if (not ids and not corpus_self_report) or not set(ids) <= source_ids:
                    errors.append(f"Missing/unknown provenance in {kind}: {record['id']}")
        route_ids = [x["capability_id"] for x in route_records]
        if len(route_ids) != len(set(route_ids)) or set(route_ids) != feature_ids:
            errors.append("Capability routing is not a one-to-one inventory of all feature IDs")
        for route in route_records:
            if not set(route["workflow_ids"]) <= workflow_ids:
                errors.append(f"Unknown workflow in route {route['capability_id']}")
            if not route["workflow_ids"] and not route.get("verification_gap"):
                errors.append(f"Route has neither workflow nor explicit gap: {route['capability_id']}")
            for relative in [route["knowledge_file"], *route["workflow_files"]]:
                path = (root / relative).resolve()
                if not path.is_relative_to(root) or not path.is_file():
                    errors.append(f"Invalid route file: {relative}")
        stats["routed_capabilities"] = len(route_records)
        stats["explicit_verification_gaps"] = sum(bool(x.get("verification_gap")) for x in route_records)
        for feature in feature_records:
            if not (root / feature["knowledge_file"]).is_file():
                errors.append(f"Missing knowledge file for {feature['id']}")
        case_specs = [
            ("corpus-behavior-cases.jsonl", "corpus_behavior_case_count"),
            ("skill-behavior-cases.jsonl", "skill_behavior_case_count"),
            ("trigger-cases.json", "trigger_case_count"),
            ("product-experiments.json", "product_experiment_count"),
        ]
        for name, key in case_specs:
            records = read_records(root / "assets/evaluations" / name)
            stats[key] = len(records)
            if len(records) != metadata.get(key):
                errors.append(f"Evaluation count mismatch: {name}")
            if len({x['id'] for x in records}) != len(records):
                errors.append(f"Duplicate evaluation IDs: {name}")
            for case in records:
                if not set(case.get("source_ids", [])) <= source_ids:
                    errors.append(f"Unknown evaluation source in {case['id']}")
                if case.get("status") != "not-run" and not case.get("result", case.get("results")):
                    errors.append(f"Evaluation status without result evidence: {case['id']}")
        prompt_text = (root / "references/prompt-library.md").read_text(encoding="utf-8")
        stats["prompt_template_count"] = len(re.findall(r"^### ", prompt_text, re.M))
        if stats["prompt_template_count"] != metadata["prompt_template_count"]:
            errors.append("Prompt template count mismatch")
        # Parse every structured file; an unrelated malformed template should fail packaging too.
        structured_count = 0
        for path in package_files(root):
            if path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8")); structured_count += 1
            elif path.suffix == ".jsonl":
                read_records(path); structured_count += 1
            if path.is_symlink():
                errors.append(f"Do not distribute symlinks in package: {path.relative_to(root)}")
        stats["structured_files_parsed"] = structured_count
        import yaml
        agent_meta = yaml.safe_load((root / "agents/openai.yaml").read_text(encoding="utf-8"))
        if (not isinstance(agent_meta, dict) or not isinstance(agent_meta.get("interface"), dict)
            or not isinstance(agent_meta.get("policy", {}).get("allow_implicit_invocation"), bool)):
            errors.append("Invalid optional OpenAI metadata shape")
        else:
            interface = agent_meta["interface"]
            for key in ("display_name", "short_description", "default_prompt"):
                if not isinstance(interface.get(key), str) or not interface[key].strip():
                    errors.append(f"Missing optional OpenAI interface field: {key}")
            if "$suno-production" not in interface.get("default_prompt", ""):
                errors.append("Optional default prompt does not invoke this skill")
        link_errors, links_checked = check_links(root)
        errors.extend(link_errors)
        stats["local_links_checked"] = links_checked
        if integrity:
            checksum_errors, checksums_checked = verify_checksums(root)
            errors.extend(checksum_errors)
            stats["checksums_checked"] = checksums_checked
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        errors.append(str(exc))
    return {"status": "pass" if not errors else "fail", "validation_scope": "local-package-only",
            "integrity_requested": integrity, "checks": stats, "errors": errors,
            "not_established_by_this_check": ["LLM behavior", "host installation", "Suno integration", "audio quality", "current account entitlements"]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Skill directory; must match its frontmatter name")
    parser.add_argument("--verify-checksums", action="store_true")
    args = parser.parse_args(argv)
    result = validate_package(args.root, integrity=args.verify_checksums)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
