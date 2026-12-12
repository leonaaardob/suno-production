"""Deterministic package/helper tests. These are not LLM or Suno executions."""
from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lookup
import lyrics_audit
import patch_srt
import validate


class LookupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = lookup.KnowledgeBase(ROOT)

    def test_source_count(self):
        self.assertEqual(len(self.kb.records["source"]), 102)

    def test_feature_coverage(self):
        self.assertEqual(set(self.kb.by_id["feature"]), set(self.kb.routes))
        self.assertEqual(len(self.kb.routes), 161)

    def test_all_feature_routes_resolve(self):
        for feature_id in self.kb.by_id["feature"]:
            result = self.kb.get("feature", feature_id)
            self.assertIn("routing", result)
            self.assertTrue(result["routing"]["workflow_ids"] or result["routing"]["verification_gap"])

    def test_workflow_count(self):
        self.assertEqual(len(self.kb.records["workflow"]), 51)

    def test_exact_feature_contains_evidence(self):
        result = self.kb.get("feature", "word-level-edit")
        self.assertIn("one-word-repair", result["routing"]["workflow_ids"])
        self.assertTrue(result["source_records"])

    def test_source_retains_review_status(self):
        record = self.kb.get("source", "v6-faq")["record"]
        self.assertEqual(record["review_status"], "text-reviewed")

    def test_missing_record_is_error(self):
        with self.assertRaises(ValueError): self.kb.get("source", "missing-source")

    def test_pathlike_id_not_executed(self):
        with self.assertRaises(ValueError): self.kb.get("source", "../../etc/passwd")

    def test_search_exact_id_first(self):
        result = self.kb.search("one-word-repair", "workflow", 3)
        self.assertEqual(result["results"][0]["id"], "one-word-repair")

    def test_empty_search_rejected(self):
        with self.assertRaises(ValueError): self.kb.search(" the and ")

    def test_zero_results_has_caveat(self):
        result = self.kb.search("zzzznonsenseunmatchable")
        self.assertEqual(result["results"], [])
        self.assertIn("does not prove absence", result["note"])

    def test_limit_enforced(self):
        with self.assertRaises(ValueError): self.kb.search("voice", limit=100)

    def test_retrieval_is_independent_of_cwd(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/lookup.py"), "get", "workflow", "complete-song"], cwd=tempfile.gettempdir(), capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["record"]["id"], "complete-song")


class LyricsTests(unittest.TestCase):
    def test_counts_words_not_cues(self):
        result = lyrics_audit.analyze_lyrics("[Verse]\nOne clear line\n[Chorus]\nOne clear line")
        self.assertEqual(result["word_count"], 6)
        self.assertEqual(result["bracketed_cue_count"], 2)

    def test_unicode_apostrophe(self):
        result = lyrics_audit.analyze_lyrics("L’amour reste ici")
        self.assertEqual(result["word_count"], 3)

    def test_no_rate_means_no_duration_guess(self):
        result = lyrics_audit.analyze_lyrics("One clear line", max_seconds=180)
        self.assertIsNone(result["estimated_total_seconds_at_supplied_rate"])
        self.assertFalse(result["delivery_duration_validated"])

    def test_explicit_rate_arithmetic(self):
        result = lyrics_audit.analyze_lyrics(" ".join(["word"] * 100), max_seconds=180, reserved_seconds=24, words_per_minute=100)
        self.assertEqual(result["estimated_total_seconds_at_supplied_rate"], 84)
        self.assertEqual(result["planning_word_budget"], 260)

    def test_bar_arithmetic(self):
        result = lyrics_audit.analyze_lyrics("", bpm=120, beats_per_bar=4, bars=16)
        self.assertEqual(result["score_seconds_at_constant_tempo"], 32)
        self.assertIsNone(result["measured_audio_duration_seconds"])

    def test_incomplete_tempo_parameters_rejected(self):
        with self.assertRaises(ValueError): lyrics_audit.analyze_lyrics("line", bpm=120)

    def test_negative_rate_rejected(self):
        with self.assertRaises(ValueError): lyrics_audit.analyze_lyrics("line", words_per_minute=-1)

    def test_nonfinite_rejected(self):
        for value in (float("inf"), float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                lyrics_audit.analyze_lyrics("line", bpm=value, beats_per_bar=4, bars=16)

    def test_reserved_exceeds_cap_rejected(self):
        with self.assertRaises(ValueError): lyrics_audit.analyze_lyrics("line", max_seconds=10, reserved_seconds=10)

    def test_noninteger_bar_count_rejected(self):
        with self.assertRaises(ValueError): lyrics_audit.analyze_lyrics("", bpm=120, beats_per_bar=4, bars=2.5)

    def test_cap_excess_is_planning_only(self):
        result = lyrics_audit.analyze_lyrics(" ".join(["word"] * 200), max_seconds=60, words_per_minute=100)
        self.assertTrue(result["planning_cap_exceeded"])
        self.assertFalse(result["delivery_duration_validated"])

    def test_explicit_character_limit(self):
        result = lyrics_audit.analyze_lyrics("123456", max_characters=5)
        self.assertTrue(result["character_limit_exceeded"])

    def test_repeat_warning(self):
        result = lyrics_audit.analyze_lyrics("[Chorus x2]\nSing it")
        self.assertTrue(any("repeat shorthand" in x for x in result["warnings"]))

    def test_cjk_word_count_warning(self):
        result = lyrics_audit.analyze_lyrics("你好世界")
        self.assertTrue(any("some scripts" in x for x in result["warnings"]))

    def test_empty_text_not_audio_proof(self):
        result = lyrics_audit.analyze_lyrics("")
        self.assertEqual(result["word_count"], 0)
        self.assertFalse(result["delivery_duration_validated"])

    def test_boolean_numeric_rejected(self):
        with self.assertRaises(ValueError): lyrics_audit.analyze_lyrics("line", max_seconds=True)


class SubtitleTests(unittest.TestCase):
    RAW = b"1\r\n00:00:01,000 --> 00:00:02,500\r\nA cat is here.\r\n\r\n2\r\n00:00:03,000 --> 00:00:05,000\r\nKeep this line.\r\nAnd this one.\r\n"

    def manifest(self, raw=None, **kwargs):
        raw = self.RAW if raw is None else raw
        patch = {"cue_id": 1, "before": "cat", "after": "dog", "expected_occurrences": 1}
        patch.update(kwargs)
        return {"schema_version": "1.0", "source_sha256": hashlib.sha256(raw).hexdigest(), "patches": [patch]}

    def test_exact_replacement(self):
        updated, report = patch_srt.apply_patches(self.RAW, self.manifest())
        self.assertEqual(updated, self.RAW.replace(b"cat", b"dog"))
        self.assertEqual(report["status"], "preview")

    def test_crlf_and_headers_preserved(self):
        updated, report = patch_srt.apply_patches(self.RAW, self.manifest())
        self.assertEqual(updated.count(b"\r\n"), self.RAW.count(b"\r\n"))
        self.assertTrue(report["cue_headers_preserved"])

    def test_bom_preserved(self):
        raw = b"\xef\xbb\xbf" + self.RAW
        updated, _ = patch_srt.apply_patches(raw, self.manifest(raw))
        self.assertTrue(updated.startswith(b"\xef\xbb\xbf"))

    def test_lf_preserved(self):
        raw = self.RAW.replace(b"\r\n", b"\n")
        updated, _ = patch_srt.apply_patches(raw, self.manifest(raw))
        self.assertNotIn(b"\r", updated)

    def test_unicode_replacement(self):
        updated, _ = patch_srt.apply_patches(self.RAW, self.manifest(after="été"))
        self.assertIn("été".encode(), updated)

    def test_changed_hash_rejected(self):
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            patch_srt.apply_patches(self.RAW + b"\r\n", self.manifest())

    def test_missing_hash_rejected(self):
        manifest = self.manifest(); manifest["source_sha256"] = None
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, manifest)

    def test_unknown_cue_rejected(self):
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, self.manifest(cue_id=99))

    def test_mismatching_occurrence_rejected(self):
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, self.manifest(expected_occurrences=2))

    def test_substring_inside_word_not_replaced(self):
        raw = self.RAW.replace(b"cat", b"cathedral")
        with self.assertRaises(ValueError): patch_srt.apply_patches(raw, self.manifest(raw))

    def test_duplicate_patch_overlap_rejected(self):
        manifest = self.manifest(); manifest["patches"] *= 2
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            patch_srt.apply_patches(self.RAW, manifest)

    def test_newline_injection_rejected(self):
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, self.manifest(after="dog\nnew line"))

    def test_hidden_line_control_rejected(self):
        for value in ("dog\x85new", "dog\u2028new", "dog\x0bnew"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                patch_srt.apply_patches(self.RAW, self.manifest(after=value))

    def test_cannot_insert_markup(self):
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, self.manifest(after="<b>dog</b>"))

    def test_cannot_patch_markup_attribute(self):
        raw = self.RAW.replace(b"A cat is here.", b'<font color="cat">A word.</font>')
        with self.assertRaises(ValueError): patch_srt.apply_patches(raw, self.manifest(raw))

    def test_duplicate_cues_rejected(self):
        raw = self.RAW.replace(b"\r\n2\r\n", b"\r\n1\r\n")
        with self.assertRaises(ValueError): patch_srt.apply_patches(raw, self.manifest(raw))

    def test_invalid_time_rejected(self):
        raw = self.RAW.replace(b"00:00:01,000", b"00:90:01,000")
        with self.assertRaises(ValueError): patch_srt.apply_patches(raw, self.manifest(raw))

    def test_backward_time_rejected(self):
        raw = self.RAW.replace(b"00:00:02,500", b"00:00:00,500")
        with self.assertRaises(ValueError): patch_srt.apply_patches(raw, self.manifest(raw))

    def test_empty_patches_rejected(self):
        manifest = self.manifest(); manifest["patches"] = []
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, manifest)

    def test_boolean_occurrences_rejected(self):
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, self.manifest(expected_occurrences=True))

    def test_noop_rejected(self):
        with self.assertRaises(ValueError): patch_srt.apply_patches(self.RAW, self.manifest(after="cat"))

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp); source = folder / "song.srt"; manifest = folder / "patches.json"
            source.write_bytes(self.RAW); manifest.write_text(json.dumps(self.manifest()))
            with redirect_stdout(io.StringIO()) as out:
                status = patch_srt.main([str(source), str(manifest)])
            self.assertEqual(status, 0)
            self.assertEqual(len(list(folder.iterdir())), 2)
            self.assertEqual(source.read_bytes(), self.RAW)
            self.assertEqual(json.loads(out.getvalue())["status"], "preview")

    def test_explicit_output_created_without_touching_source(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp); source = folder / "song.srt"; manifest = folder / "patches.json"; target = folder / "fixed.srt"
            source.write_bytes(self.RAW); manifest.write_text(json.dumps(self.manifest()))
            with redirect_stdout(io.StringIO()):
                status = patch_srt.main([str(source), str(manifest), "--output", str(target)])
            self.assertEqual(status, 0)
            self.assertEqual(source.read_bytes(), self.RAW)
            self.assertEqual(target.read_bytes(), self.RAW.replace(b"cat", b"dog"))

    def test_output_cannot_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "existing.srt"; path.write_bytes(b"protected")
            with self.assertRaises(FileExistsError):
                patch_srt.write_new_output(path, b"changed", Path(temp) / "source.srt")
            self.assertEqual(path.read_bytes(), b"protected")

    def test_output_cannot_replace_source(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "source.srt"; path.write_bytes(self.RAW)
            with self.assertRaises(ValueError): patch_srt.write_new_output(path, b"changed", path)

    def test_invalid_utf8_rejected(self):
        raw = b"\xff" + self.RAW
        with self.assertRaises(UnicodeError): patch_srt.apply_patches(raw, self.manifest(raw))


class PackageTests(unittest.TestCase):
    def test_package_validation(self):
        result = validate.validate_package(ROOT)
        self.assertEqual(result["status"], "pass", result["errors"])

    def test_entrypoint_is_small(self):
        text = (ROOT / "SKILL.md").read_text()
        self.assertLess(len(text.splitlines()), 500)
        self.assertLess(len(text.split()), 3000)

    def test_valid_frontmatter(self):
        data, body = validate.load_frontmatter(ROOT / "SKILL.md")
        self.assertEqual(validate.check_frontmatter(data, ROOT.name, body), [])

    def test_invalid_name_rejected(self):
        self.assertTrue(validate.check_frontmatter({"name":"Bad_Name", "description":"Valid description"}, "Bad_Name", "Body"))

    def test_consecutive_hyphens_rejected(self):
        self.assertTrue(validate.check_frontmatter({"name":"bad--name", "description":"Valid"}, "bad--name", "Body"))

    def test_oversize_description_rejected(self):
        self.assertTrue(validate.check_frontmatter({"name":"valid", "description":"x"*1025}, "valid", "Body"))

    def test_numeric_metadata_rejected(self):
        self.assertTrue(validate.check_frontmatter({"name":"valid", "description":"Valid", "metadata":{"version":1}}, "valid", "Body"))

    def test_duplicate_yaml_key_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "SKILL.md"
            path.write_text("---\nname: one\nname: two\ndescription: Test\n---\nBody\n")
            with self.assertRaises(ValueError): validate.load_frontmatter(path)

    def test_all_local_links_resolve(self):
        errors, count = validate.check_links(ROOT)
        self.assertEqual(errors, [])
        self.assertGreater(count, 250)

    def test_checksum_detects_tampering(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); path = root / "a.txt"; path.write_bytes(b"before")
            (root / "CHECKSUMS.sha256").write_text(hashlib.sha256(b"before").hexdigest()+"  a.txt\n")
            self.assertEqual(validate.verify_checksums(root)[0], [])
            path.write_bytes(b"after")
            self.assertTrue(validate.verify_checksums(root)[0])

    def test_checksum_detects_unlisted_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); (root / "CHECKSUMS.sha256").write_text(""); (root / "extra.txt").write_text("extra")
            self.assertTrue(validate.verify_checksums(root)[0])

    def test_checksums_reject_path_escape(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); (root / "CHECKSUMS.sha256").write_text("0"*64+"  ../outside\n")
            self.assertTrue(any("escapes" in x for x in validate.verify_checksums(root)[0]))

    def test_platform_claim_cannot_omit_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            clone = Path(temp) / ROOT.name
            shutil.copytree(ROOT, clone, ignore=shutil.ignore_patterns("__pycache__"))
            path = clone / "assets/knowledge/knowledge-claims.jsonl"
            records = [json.loads(line) for line in path.read_text().splitlines()]
            records[0]["source_ids"] = []
            path.write_text("\n".join(json.dumps(x) for x in records)+"\n")
            result = validate.validate_package(clone)
            self.assertTrue(any("provenance" in error for error in result["errors"]))

    def test_unrun_evaluations_not_faked(self):
        for path in (ROOT / "assets/evaluations").iterdir():
            for record in validate.read_records(path):
                self.assertEqual(record["status"], "not-run")
                self.assertFalse(record.get("result", record.get("results")))


class SessionSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            import jsonschema
        except ImportError:
            raise unittest.SkipTest("Optional session-schema validation needs jsonschema from requirements-dev.txt")
        cls.jsonschema = jsonschema
        cls.schema = json.loads((ROOT / "assets/schemas/production-session.schema.json").read_text())
        cls.template = json.loads((ROOT / "assets/templates/production-session.json").read_text())

    def test_schema_itself_valid(self):
        self.jsonschema.Draft202012Validator.check_schema(self.schema)

    def test_template_valid(self):
        self.jsonschema.validate(self.template, self.schema)

    def test_negative_budget_rejected(self):
        record = deepcopy(self.template); record["authorization"]["max_generation_credits"] = -1
        with self.assertRaises(self.jsonschema.ValidationError): self.jsonschema.validate(record, self.schema)

    def test_uninspected_not_accepted(self):
        record = deepcopy(self.template); record["acceptance_status"] = "accepted"
        with self.assertRaises(self.jsonschema.ValidationError): self.jsonschema.validate(record, self.schema)

    def test_partial_acceptance_needs_waiver(self):
        record = deepcopy(self.template)
        record.update(acceptance_status="accepted", inspection_status="partially-inspected")
        record["outputs"] = [{"actual_text":"Approved lyric text"}]
        with self.assertRaises(self.jsonschema.ValidationError): self.jsonschema.validate(record, self.schema)

    def test_accepted_execution_requires_completed_operation(self):
        record = deepcopy(self.template)
        record.update(mode="execute", acceptance_status="accepted", inspection_status="inspected", operation_status="submitted")
        record["evaluation"]["accepted_take_id"] = "observed-test-fixture-take"
        with self.assertRaises(self.jsonschema.ValidationError): self.jsonschema.validate(record, self.schema)

    def test_valid_accepted_execution_fixture(self):
        record = deepcopy(self.template)
        record.update(mode="execute", acceptance_status="accepted", inspection_status="inspected", operation_status="completed")
        record["evaluation"]["accepted_take_id"] = "observed-test-fixture-take"
        self.jsonschema.validate(record, self.schema)


if __name__ == "__main__":
    unittest.main()
