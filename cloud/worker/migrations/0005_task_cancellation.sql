ALTER TABLE tasks ADD COLUMN cancelled_at TEXT;
ALTER TABLE tasks ADD COLUMN cancellation_reason TEXT;
CREATE INDEX IF NOT EXISTS idx_tasks_cancelled_at ON tasks(cancelled_at);
