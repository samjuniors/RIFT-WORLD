import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloud/worker/migrations/0004_worker_handshake.sql"
WORKER = (ROOT / "cloud/worker/src/index.ts").read_text(encoding="utf-8")
DOC = ROOT / "docs/STUDIO-WORKER-HANDSHAKE.md"


class StudioWorkerHandshakeTests(unittest.TestCase):
    def test_migration_adds_versioned_capability_manifest(self):
        sql = MIGRATION.read_text(encoding="utf-8")
        for column in ("worker_protocol_version", "provider_ids_json", "execution_zones_json",
                       "capabilities_json", "last_handshake_at"):
            self.assertIn(column, sql)

    def test_handshake_is_worker_authenticated_and_allowlisted(self):
        for required in ("path==='/api/workers/handshake'", "requireWorker(req,env)",
                         "rift.worker.v1", "providerRegistry.providers",
                         "execution_zones", "unreal_editor", "android_device",
                         "worker.handshake.completed"):
            self.assertIn(required, WORKER)

    def test_claim_requires_handshake_and_scopes_execution_zone(self):
        self.assertIn("Worker handshake required", WORKER)
        self.assertIn("execution_zones_json", WORKER)
        self.assertIn("json_each(?)", WORKER)
        self.assertIn("json_each(t.task_envelope_json", WORKER)
        self.assertIn("workerCapabilities", WORKER)
        self.assertIn("last_handshake_at", WORKER)

    def test_document_states_manifest_is_not_health_proof(self):
        text = DOC.read_text(encoding="utf-8").lower()
        for required in ("protocol_version", "capability-scoped claim",
                         "manifest is a declaration", "provider credentials",
                         "live d1 migration"):
            self.assertIn(required, text)


if __name__ == "__main__":
    unittest.main()
