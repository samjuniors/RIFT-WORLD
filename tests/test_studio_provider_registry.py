import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "cloud/worker/provider-registry.v1.json"
WORKER = (ROOT / "cloud/worker/src/index.ts").read_text(encoding="utf-8")
DOC = ROOT / "docs/STUDIO-PROVIDER-EXECUTION.md"


class StudioProviderRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_registry_is_versioned_and_dispatch_is_disabled(self):
        self.assertEqual(self.data["schema_version"], 1)
        self.assertEqual(self.data["protocol_version"], "rift.provider.adapter.v1")
        self.assertEqual(self.data["status"], "catalog_only")
        self.assertFalse(self.data["dispatch_enabled"])
        self.assertTrue(self.data["policy"]["provider_credentials_stay_on_host"])
        self.assertTrue(self.data["policy"]["human_review_required"])
        self.assertFalse(self.data["policy"]["auto_merge"])
        self.assertFalse(self.data["policy"]["auto_release"])
        self.assertFalse(self.data["policy"]["paid_services_allowed"])
        self.assertFalse(self.data["policy"]["arbitrary_shell_payloads_allowed"])

    def test_supported_providers_are_explicit_and_await_handshake(self):
        providers = self.data["providers"]
        ids = [provider["id"] for provider in providers]
        self.assertEqual({"claude_code", "codex", "antigravity"}, set(ids))
        self.assertEqual(len(ids), len(set(ids)))
        for provider in providers:
            with self.subTest(provider=provider["id"]):
                self.assertEqual(provider["execution_target"], "paired_local_worker")
                self.assertEqual(provider["connection_state"], "awaiting_handshake")
                self.assertFalse(provider["dispatch_enabled"])
                self.assertTrue(provider["capabilities"])
                self.assertTrue(provider["execution_zones"])

    def test_worker_exposes_catalog_only_endpoint(self):
        self.assertIn('import providerRegistry from "../provider-registry.v1.json"', WORKER)
        self.assertIn("path === '/api/providers'", WORKER)
        self.assertIn("providerRegistry.providers", WORKER)
        self.assertIn("dispatch_enabled:providerRegistry.dispatch_enabled", WORKER)
        self.assertIn("requireAdmin(ctx,env)", WORKER)

    def test_document_does_not_claim_live_provider_execution(self):
        text = DOC.read_text(encoding="utf-8")
        for required in ("dispatch is disabled", "credentials remain", "paired local worker", "awaiting a handshake"):
            self.assertIn(required, text.lower())


if __name__ == "__main__":
    unittest.main()
