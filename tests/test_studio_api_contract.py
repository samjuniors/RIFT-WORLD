from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
WORKER=(ROOT/'cloud/worker/src/index.ts').read_text(encoding='utf-8')
SCHEMA=(ROOT/'cloud/worker/migrations/0001_initial.sql').read_text(encoding='utf-8')
class StudioApiContractTests(unittest.TestCase):
 def test_routes(self):
  for route in ('/api/health','/api/tasks','/api/workers/enroll','/api/workers/revoke','/api/workers/heartbeat','/api/workers/claim','/api/workers/complete'): self.assertIn(route,WORKER)
 def test_auth_separation_and_revocation(self):
  for term in ('requireAdmin','requireWorker','token_hash','revoked_at IS NULL'): self.assertIn(term,WORKER)
 def test_claim_has_expiring_owner_bound_lease(self):
  for term in ("UPDATE tasks SET status='in_progress'",'RETURNING id,title,department','lease_expires_at<?','lease_owner=?'): self.assertIn(term,WORKER)
 def test_schema_has_audit_and_workers(self):
  for term in ('CREATE TABLE IF NOT EXISTS task_events','CREATE TABLE IF NOT EXISTS workers','token_hash TEXT NOT NULL UNIQUE','revoked_at TEXT'): self.assertIn(term,SCHEMA)
 def test_no_aro_resource_reference(self):
  self.assertNotIn('aro-cloud-gateway',WORKER+SCHEMA)
if __name__=='__main__': unittest.main()