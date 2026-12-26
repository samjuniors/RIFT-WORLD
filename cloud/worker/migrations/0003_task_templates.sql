ALTER TABLE tasks ADD COLUMN template_id TEXT;
ALTER TABLE tasks ADD COLUMN protocol_version TEXT NOT NULL DEFAULT 'rift.studio.task.v1';
ALTER TABLE tasks ADD COLUMN execution_zone TEXT NOT NULL DEFAULT 'cloud';
ALTER TABLE tasks ADD COLUMN task_envelope_json TEXT NOT NULL DEFAULT '{}';
ALTER TABLE tasks ADD COLUMN dependencies_json TEXT NOT NULL DEFAULT '[]';
CREATE INDEX IF NOT EXISTS idx_tasks_template_status ON tasks(template_id,status);
