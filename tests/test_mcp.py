"""Offline contract, routing, configuration and drift regression tests."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import mcp_reference as mcp

class MCPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contracts = mcp.contracts()
        cls.meta = mcp.read_json(ROOT / "quality/package-metadata.json")

    def test_contract_inventory_and_fingerprints(self):
        self.assertEqual(len(self.contracts), 61)
        self.assertEqual(len(self.contracts), self.meta["mcp_tool_count"])
        for name, record in self.contracts.items():
            self.assertIn(f"{name}(args:", record["contract"])
            self.assertIn("Promise<", record["contract"])

    def test_full_capability_coverage(self):
        original = mcp.read_json(ROOT / "assets/knowledge/feature-matrix.json")
        actual = mcp.routes("capability")
        self.assertEqual(set(actual), {x["id"] for x in original})
        self.assertEqual(len(actual), 161)
        self.assertEqual(len(actual), self.meta["mcp_capability_route_count"])

    def test_full_workflow_coverage(self):
        original = mcp.read_json(ROOT / "assets/knowledge/workflows.json")
        actual = mcp.routes("workflow")
        self.assertEqual({k for k,v in actual.items() if v["origin"]=="corpus"}, {x["id"] for x in original})
        self.assertEqual({k for k,v in actual.items() if v["origin"]=="mcp-1.1"},
            {"intelligent-audio-review", "musical-timing-analysis", "sung-lyrics-repair", "music-video-production"})
        self.assertEqual(len(actual), 55)

    def test_route_tools_and_manual_gaps(self):
        for kind in ("workflow", "capability"):
            for route in mcp.routes(kind).values():
                self.assertTrue(set(route["tools"]) <= set(self.contracts), route)
                self.assertIn(route["status"], {"mcp","hybrid","manual","local","advisory"})
                self.assertTrue(route["execution_note"].strip(), route)
                if route["status"] in {"mcp","hybrid"}:
                    self.assertTrue(route["tools"], route)

    def test_sung_edit_not_metadata(self):
        for key in ("one-word-repair", "section-rewrite", "sung-lyrics-repair"):
            tools = mcp.routes("workflow")[key]["tools"]
            self.assertIn("audio-create", tools)
            self.assertNotIn("audio-edit", tools)
        self.assertIn("never changes the audio", self.contracts["audio-edit"]["contract"])

    def test_generation_nested_controls_and_constraints(self):
        contract = self.contracts["audio-create"]["contract"]
        for parameter in ("description","lyrics","style","negative_style","controls",
                          "audio_influence","style_influence","weirdness","variety",
                          "duration","duration_guidance","duration_strict","idempotency_key",
                          "reference_audio_ids","custom_model_id","midi_upload_id",
                          "voice_id","vocal_gender","workspace_id","max_mode"):
            self.assertIn(parameter, contract)
        self.assertIn("maxItems: 10", contract)
        self.assertIn("maximum: 360", contract)

    def test_drift_detects_parameter_change_and_missing_new_tools(self):
        current = [dict(x) for x in self.contracts.values()]
        current[0]["contract"] += " parameter changed"
        missing = current.pop(1)["name"]
        current.append({"name":"future-tool", "contract":"new"})
        diff = mcp.compare(self.contracts,current)
        self.assertEqual(diff["changed"], [current[0]["name"]])
        self.assertEqual(diff["removed"], [missing])
        self.assertEqual(diff["added"], ["future-tool"])

    def test_drift_identical(self):
        diff = mcp.compare(self.contracts,list(self.contracts.values()))
        self.assertEqual(len(diff["unchanged"]),61)
        self.assertFalse(diff["added"] or diff["removed"] or diff["changed"])

    def test_config_schema_and_fail_closed(self):
        import jsonschema
        schema = mcp.read_json(ROOT / "assets/schemas/mcp-config.schema.json")
        cfg = mcp.read_json(ROOT / "assets/templates/mcp-config.json")
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.validate(cfg,schema)
        self.assertIsNone(cfg["mode"])
        self.assertTrue(all(v is None for v in cfg["budget"].values()))
        cfg["mode"]="automatic"
        cfg["budget"]["music_credits"]=0
        jsonschema.validate(cfg,schema)
        cfg["budget"]["music_credits"]=-1
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(cfg,schema)
        cfg["budget"]["music_credits"]=0
        cfg["token"]="not-allowed"
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(cfg,schema)

    def test_visuals_catalog_scope(self):
        catalog=mcp.read_json(ROOT / "assets/mcp/visuals-model-catalog.json")
        self.assertIn("refresh", catalog["scope"])
        self.assertTrue(catalog["catalog"]["models"])
        ids={x["id"] for x in catalog["catalog"]["models"]}
        self.assertTrue(set(catalog["catalog"]["defaults"].values())<=ids)

if __name__ == "__main__":
    unittest.main()
