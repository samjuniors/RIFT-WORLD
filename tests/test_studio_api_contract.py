from pathlib import Path
import sqlite3
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKER = (ROOT / "cloud/worker/src/index.ts").read_text(encoding="utf-8")
MIGRATIONS = [
    ROOT / "cloud/worker/migrations/0001_initial.sql",
    ROOT / "cloud/worker/migrations/0002_global_audit.sql",
    ROOT / "cloud/worker/migrations/0003_task_templates.sql",
    ROOT / "cloud/worker/migrations/0004_worker_handshake.sql",
    ROOT / "cloud/worker/migrations/0005_task_cancellation.sql",
]


class StudioApiContractTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        for migration in MIGRATIONS:
            self.db.executescript(migration.read_text(encoding="utf-8"))
        self.db.execute(
            "INSERT INTO workers(id,name,platform,token_hash,created_at,last_seen_at) VALUES(?,?,?,?,?,?)",
            ("worker-a", "PC Worker", "windows", "hash-a", "2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z"),
        )
        self.db.commit()

    def tearDown(self):
        self.db.close()

    def test_routes_and_auth_boundaries_exist(self):
        for route in ("/", "/api/health", "/api/task-templates", "/api/tasks", "/api/tasks/review", "/api/audit", "/api/workers", "/api/workers/enroll",
                      "/api/workers/revoke", "/api/tasks/cancel", "/api/workers/heartbeat",
                      "/api/workers/claim", "/api/workers/handshake"):
            self.assertIn(route, WORKER)
        self.assertIn("(complete|fail)", WORKER)
        for term in ("requireAdmin", "requireWorker", "ctx.access", "getIdentity", "ACCESS_AUD", "token_hash", "revoked_at IS NULL"):
            self.assertIn(term, WORKER)

    def test_claim_sql_is_atomic_and_lease_owner_bound(self):
        self.assertIn("UPDATE tasks SET status='in_progress'", WORKER)
        self.assertIn("RETURNING id,title,department", WORKER)
        self.assertIn("task_envelope_json,dependencies_json,attempts", WORKER)
        self.assertIn("json_set(task_envelope_json", WORKER)
        self.assertIn("json_each(?)", WORKER)
        self.assertIn("json_each(t.task_envelope_json", WORKER)
        self.assertIn("required_capabilities", WORKER)
        self.assertIn("Worker handshake required", WORKER)
        self.assertIn("lease_expires_at<?", WORKER)
        self.assertIn("lease_owner=?", WORKER)
        self.db.execute(
            "INSERT INTO tasks(id,title,department,priority,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?)",
            ("task-1", "Test task", "Gameplay", "high", "queued", "2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z"),
        )
        claim = """UPDATE tasks SET status='in_progress',lease_owner=?,lease_expires_at=?,attempts=attempts+1,updated_at=?
        WHERE id=(SELECT id FROM tasks WHERE status='queued' OR (status='in_progress' AND lease_expires_at<?)
        ORDER BY CASE priority WHEN 'critical' THEN 0 WHEN 'high' THEN 1 WHEN 'normal' THEN 2 ELSE 3 END,created_at LIMIT 1)
        AND (status='queued' OR (status='in_progress' AND lease_expires_at<?))
        RETURNING id,lease_owner,attempts,lease_expires_at"""
        first = self.db.execute(claim, ("worker-a", "2026-01-01T00:03:00Z", "2026-01-01T00:00:00Z",
                                        "2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z")).fetchone()
        self.assertEqual(("task-1", "worker-a", 1, "2026-01-01T00:03:00Z"), first)
        # A second worker cannot steal an unexpired lease.
        self.assertIsNone(self.db.execute(claim, ("worker-b", "2026-01-01T00:04:00Z", "2026-01-01T00:01:00Z",
                                                   "2026-01-01T00:01:00Z", "2026-01-01T00:01:00Z")).fetchone())
        # An expired lease can be reclaimed and increments the attempt count.
        reclaimed = self.db.execute(claim, ("worker-b", "2026-01-01T00:06:00Z", "2026-01-01T00:04:00Z",
                                            "2026-01-01T00:04:00Z", "2026-01-01T00:04:00Z")).fetchone()
        self.assertEqual(("task-1", "worker-b", 2, "2026-01-01T00:06:00Z"), reclaimed)

    def test_only_current_lease_owner_can_submit_review(self):
        self.db.execute(
            "INSERT INTO tasks(id,title,department,priority,status,lease_owner,lease_expires_at,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?)",
            ("task-2", "Review task", "QA", "normal", "in_progress", "worker-a",
             "2026-01-01T00:05:00Z", "2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z"),
        )
        update = """UPDATE tasks SET status='review',lease_owner=NULL,lease_expires_at=NULL,result_evidence=?,updated_at=?
        WHERE id=? AND status='in_progress' AND lease_owner=? AND lease_expires_at>?"""
        denied = self.db.execute(update, ("evidence", "2026-01-01T00:01:00Z", "task-2",
                                           "worker-b", "2026-01-01T00:01:00Z"))
        self.assertEqual(0, denied.rowcount)
        accepted = self.db.execute(update, ("evidence", "2026-01-01T00:01:00Z", "task-2",
                                            "worker-a", "2026-01-01T00:01:00Z"))
        self.assertEqual(1, accepted.rowcount)
        status = self.db.execute("SELECT status FROM tasks WHERE id='task-2'").fetchone()[0]
        self.assertEqual("review", status)

    def test_migrations_create_audit_and_revocable_worker_tables(self):
        tables = {row[0] for row in self.db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertTrue({"tasks", "workers", "task_events", "audit_events"}.issubset(tables))
        self.assertIn("token_hash", [row[1] for row in self.db.execute("PRAGMA table_info(workers)")])
        self.assertIn("globalAudit", WORKER)
        self.assertIn("task.approved", WORKER)
        self.assertIn("task.rejected", WORKER)
        self.assertIn("result_evidence,review_notes", WORKER)
        self.assertIn("DASHBOARD_HTML", WORKER)
        self.assertIn("MAX_REQUEST_BYTES", WORKER)
        self.assertIn("getReader()", WORKER)
        self.assertIn("review_notes TEXT", MIGRATIONS[0].read_text(encoding="utf-8"))
        self.assertIn("worker.enrolled", WORKER)
        self.assertIn("worker.revoked", WORKER)
        self.assertIn("CREATE TABLE IF NOT EXISTS audit_events", MIGRATIONS[1].read_text(encoding="utf-8"))

    def test_task_template_metadata_migration_and_dependency_gate(self):
        columns = {row[1] for row in self.db.execute("PRAGMA table_info(tasks)")}
        self.assertTrue({"template_id", "protocol_version", "execution_zone", "task_envelope_json", "dependencies_json"}.issubset(columns))
        self.assertIn("templateCatalog.templates", WORKER)
        self.assertIn("Template dependency is not complete", WORKER)
        self.assertIn("task_envelope_json", WORKER)
        self.db.execute(
            "INSERT INTO tasks(id,title,department,priority,status,template_id,protocol_version,execution_zone,task_envelope_json,dependencies_json,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
            ("gdd-1", "GDD", "Game Design", "high", "done", "rift.vertical-slice.gdd", "rift.studio.task.v1", "cloud", '{"protocol_version":"rift.studio.task.v1"}', "[]", "2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z"),
        )
        completed = self.db.execute(
            "SELECT COUNT(*) FROM tasks WHERE template_id=? AND status='done'",
            ("rift.vertical-slice.gdd",),
        ).fetchone()[0]
        self.assertEqual(1, completed)

    def test_worker_manifest_migration_and_zone_scoped_claim(self):
        columns = {row[1] for row in self.db.execute("PRAGMA table_info(workers)")}
        self.assertTrue({"worker_protocol_version", "provider_ids_json", "execution_zones_json",
                         "capabilities_json", "last_handshake_at"}.issubset(columns))
        self.db.execute(
            "INSERT INTO tasks(id,title,department,priority,status,execution_zone,task_envelope_json,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?)",
            ("cloud-task", "Cloud task", "Design", "normal", "queued", "cloud", '{"required_capabilities":["repo_read"]}',
             "2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z"),
        )
        self.db.execute(
            "INSERT INTO tasks(id,title,department,priority,status,execution_zone,task_envelope_json,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?)",
            ("pc-task", "PC task", "Gameplay", "high", "queued", "pc_required", '{"required_capabilities":["unreal_editor","android_device"]}',
             "2026-01-01T00:01:00Z", "2026-01-01T00:01:00Z"),
        )
        claim = """UPDATE tasks SET status='in_progress'
        WHERE id=(SELECT t.id FROM tasks t WHERE t.status='queued'
        AND EXISTS (SELECT 1 FROM json_each(?) AS zone WHERE zone.value=t.execution_zone)
        AND NOT EXISTS (SELECT 1 FROM json_each(t.task_envelope_json,'$.required_capabilities') AS required
          WHERE NOT EXISTS (SELECT 1 FROM json_each(?) AS capability WHERE capability.value=required.value))
        ORDER BY CASE t.priority WHEN 'critical' THEN 0 WHEN 'high' THEN 1 WHEN 'normal' THEN 2 ELSE 3 END,t.created_at LIMIT 1)
        RETURNING id,execution_zone"""
        cloud = self.db.execute(claim, ('["cloud"]', '["repo_read"]')).fetchone()
        self.assertEqual(("cloud-task", "cloud"), cloud)
        # Zone alone is insufficient: a worker without Unreal and Android capability cannot claim the PC task.
        self.assertIsNone(self.db.execute(claim, ('["pc_required"]', '["repo_read"]')).fetchone())
        pc = self.db.execute(claim, ('["pc_required"]', '["repo_read","unreal_editor","android_device"]')).fetchone()
        self.assertEqual(("pc-task", "pc_required"), pc)


    def test_task_cancellation_is_audited_and_invalidates_active_lease(self):
        columns = {row[1] for row in self.db.execute("PRAGMA table_info(tasks)")}
        self.assertTrue({"cancelled_at", "cancellation_reason"}.issubset(columns))
        self.assertIn("task.cancelled", WORKER)
        self.db.execute(
            "INSERT INTO tasks(id,title,department,priority,status,lease_owner,lease_expires_at,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?)",
            ("cancel-1", "Cancel active task", "Gameplay", "normal", "in_progress", "worker-a",
             "2026-01-01T00:05:00Z", "2026-01-01T00:00:00Z", "2026-01-01T00:00:00Z"),
        )
        stamp = "2026-01-01T00:01:00Z"
        updated = self.db.execute(
            "UPDATE tasks SET status='cancelled',lease_owner=NULL,lease_expires_at=NULL,cancelled_at=?,cancellation_reason=?,updated_at=? WHERE id=? AND status IN ('queued','in_progress','blocked')",
            (stamp, "Founder cancelled", stamp, "cancel-1"),
        )
        self.assertEqual(1, updated.rowcount)
        self.db.execute(
            "INSERT INTO task_events (id,task_id,actor_type,actor_id,event_type,payload_json,created_at) SELECT ?,?,'founder','founder','task.cancelled',?,? WHERE EXISTS (SELECT 1 FROM tasks WHERE id=? AND cancelled_at=?)",
            ("event-cancel-1", "cancel-1", '{"reason":"Founder cancelled"}', stamp, "cancel-1", stamp),
        )
        events = self.db.execute("SELECT event_type FROM task_events WHERE task_id='cancel-1'").fetchall()
        self.assertEqual([("task.cancelled",)], events)
        late = self.db.execute(
            "UPDATE tasks SET status='review' WHERE id=? AND status='in_progress' AND lease_owner=? AND lease_expires_at>?",
            ("cancel-1", "worker-a", "2026-01-01T00:02:00Z"),
        )
        self.assertEqual(0, late.rowcount)
        row = self.db.execute("SELECT status,lease_owner,lease_expires_at,cancellation_reason FROM tasks WHERE id='cancel-1'").fetchone()
        self.assertEqual(("cancelled", None, None, "Founder cancelled"), row)


    def test_artifact_evidence_schema_requires_immutable_provenance_and_separate_gates(self):
        schema_path = ROOT / "cloud/worker/schemas/artifact-evidence.v1.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        self.assertEqual("rift.studio.artifact-evidence.v1", schema["properties"]["schema_version"]["const"])
        self.assertTrue({"artifact_id", "task_id", "task_attempt", "source_revision", "files",
                         "provenance", "validation", "retention"}.issubset(schema["required"]))
        self.assertEqual({"manifest", "integrity", "interchange", "unreal_import", "android_profile"},
                         set(schema["properties"]["validation"]["properties"]))
        self.assertEqual("true", str(schema["properties"]["retention"]["properties"]["deletion_requires_founder_approval"]["const"]).lower())
        self.assertIn("commercial_use", schema["properties"]["provenance"]["required"])
        self.assertIn("SHA-256", (ROOT / "docs/STUDIO-ARTIFACT-EVIDENCE.md").read_text(encoding="utf-8"))
        self.assertIn("No object-store provisioning", (ROOT / "docs/STUDIO-ARTIFACT-EVIDENCE.md").read_text(encoding="utf-8"))

    def test_no_aro_resource_reference(self):
        self.assertNotIn("aro-cloud-gateway", WORKER + "".join(p.read_text() for p in MIGRATIONS))


if __name__ == "__main__":
    unittest.main()
