import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "cloud" / "worker" / "schemas" / "task-envelope.v1.schema.json"
ADAPTER = ROOT / "docs" / "STUDIO-ADAPTER-CONTRACT.md"


class StudioAdapterContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        cls.adapter = ADAPTER.read_text(encoding="utf-8")

    def test_schema_is_versioned_and_fail_closed(self):
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(self.schema["properties"]["protocol_version"]["const"], "rift.studio.task.v1")
        self.assertFalse(self.schema["additionalProperties"])
        self.assertIn("prohibited_actions", self.schema["required"])
        self.assertIn("required_capabilities", self.schema["properties"])
        self.assertEqual(set(self.schema["properties"]["required_capabilities"]["items"]["enum"]), {"repo_read", "git_patch", "test_runner", "unreal_editor", "android_device", "asset_pipeline"})

    def test_schema_requires_explicit_human_review(self):
        verification = self.schema["properties"]["verification"]
        self.assertIn("human_review_required", verification["required"])
        self.assertIs(True, verification["properties"]["human_review_required"]["const"])

    def test_schema_execution_zones_match_task_templates(self):
        zones = self.schema["properties"]["scope"]["properties"]["execution_zone"]["enum"]
        templates = json.loads((ROOT / "cloud" / "worker" / "task-templates.v1.json").read_text(encoding="utf-8"))
        self.assertEqual(set(zones), {item["execution_zone"] for item in templates["templates"]})

    def test_adapter_contract_has_idempotency_and_pc_gate(self):
        for required in ("idempotencyKey", "requires_pc", "not_run", "Founder", "does not dispatch"):
            self.assertIn(required.lower(), self.adapter.lower())

    def test_no_provider_secret_or_auto_publish_authority(self):
        policy = json.loads((ROOT / "cloud" / "worker" / "task-templates.v1.json").read_text(encoding="utf-8"))["policy"]
        self.assertFalse(policy["auto_merge"])
        self.assertFalse(policy["auto_release"])
        self.assertFalse(policy["paid_services_allowed"])
        self.assertIn("Never access or print provider credentials", self.adapter)


if __name__ == "__main__":
    unittest.main()
