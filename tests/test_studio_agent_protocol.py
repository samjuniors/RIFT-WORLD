import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "cloud" / "worker" / "task-templates.v1.json"
PROTOCOL = ROOT / "docs" / "STUDIO-AGENT-PROTOCOL.md"


class StudioAgentProtocolContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(TEMPLATES.read_text(encoding="utf-8"))

    def test_protocol_document_exists_and_defines_authority_boundaries(self):
        text = PROTOCOL.read_text(encoding="utf-8")
        for required in ("Founder", "human review", "lease", "evidence", "Unreal"):
            self.assertIn(required.lower(), text.lower())
        self.assertIn("does **not** yet implement provider dispatch", text)

    def test_template_schema_and_unique_ids(self):
        self.assertEqual(self.data["schema_version"], 1)
        self.assertEqual(self.data["protocol_version"], "rift.studio.task.v1")
        templates = self.data["templates"]
        self.assertGreaterEqual(len(templates), 5)
        ids = [item["id"] for item in templates]
        self.assertEqual(len(ids), len(set(ids)))
        for item in templates:
            with self.subTest(template=item["id"]):
                self.assertTrue(item["title"])
                self.assertTrue(item["department"])
                self.assertIn(item["priority"], {"low", "normal", "high", "critical"})
                self.assertIn(item["execution_zone"], {
                    "cloud", "cloud_then_pc", "pc_required", "pc_and_android_device_required"
                })
                self.assertTrue(item["acceptance_criteria"])
                self.assertTrue(item["evidence_required"])
                self.assertTrue(item["required_capabilities"])
                self.assertTrue(set(item["required_capabilities"]).issubset({"repo_read", "git_patch", "test_runner", "unreal_editor", "android_device", "asset_pipeline"}))

    def test_safety_policy_is_explicit_and_fail_closed(self):
        policy = self.data["policy"]
        self.assertTrue(policy["human_review_required"])
        self.assertTrue(policy["worker_completion_enters_review"])
        self.assertFalse(policy["auto_merge"])
        self.assertFalse(policy["auto_release"])
        self.assertFalse(policy["paid_services_allowed"])
        self.assertFalse(policy["comfyui_allowed"])
        self.assertFalse(policy["arbitrary_shell_payloads_allowed"])

    def test_dependencies_reference_existing_templates(self):
        ids = {item["id"] for item in self.data["templates"]}
        for item in self.data["templates"]:
            for dependency in item["depends_on"]:
                self.assertIn(dependency, ids)


if __name__ == "__main__":
    unittest.main()
