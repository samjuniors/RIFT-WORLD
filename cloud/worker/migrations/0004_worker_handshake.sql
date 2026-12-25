ALTER TABLE workers ADD COLUMN worker_protocol_version TEXT NOT NULL DEFAULT 'rift.worker.v1';
ALTER TABLE workers ADD COLUMN provider_ids_json TEXT NOT NULL DEFAULT '[]';
ALTER TABLE workers ADD COLUMN execution_zones_json TEXT NOT NULL DEFAULT '[]';
ALTER TABLE workers ADD COLUMN capabilities_json TEXT NOT NULL DEFAULT '[]';
ALTER TABLE workers ADD COLUMN last_handshake_at TEXT;
CREATE INDEX IF NOT EXISTS idx_workers_handshake ON workers(last_handshake_at,revoked_at);
