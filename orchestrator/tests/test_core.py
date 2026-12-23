import json
import tempfile
import threading
import unittest
from pathlib import Path

from rift_orchestrator.core import Orchestrator
from rift_orchestrator.models import Task
from rift_orchestrator.store import TaskStore


class OrchestratorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.core = Orchestrator(TaskStore(Path(self.tmp.name)))

    def tearDown(self):
        self.tmp.cleanup()

    def test_create_and_list(self):
        task = self.core.create_task(
            title="Build controller", role="gameplay_engineer",
            acceptance=["Character moves", "Camera collision works"],
        )
        self.assertEqual(self.core.store.get(task.task_id).title, "Build controller")

    def test_dependency_blocks_ready_until_done(self):
        first = self.core.create_task(title="A", role="game_designer", acceptance=["A"])
        second = self.core.create_task(
            title="B", role="gameplay_engineer", acceptance=["B"],
            dependencies=[first.task_id],
        )
        with self.assertRaisesRegex(ValueError, "Dependency is not complete"):
            self.core.transition(second.task_id, "ready")

    def test_approval_gate_records_actor_and_timestamp(self):
        task = self.core.create_task(
            title="Publish build", role="release_engineer", acceptance=["Build verified"],
            approval_category="release",
        )
        self.assertFalse(self.core.authorize_sensitive_action(task.task_id))
        approved = self.core.approve(task.task_id, actor="game_director")
        self.assertTrue(self.core.authorize_sensitive_action(task.task_id))
        self.assertEqual(approved.approval_granted_by, "game_director")
        self.assertTrue(approved.approval_granted_at)

    def test_cannot_complete_without_evidence(self):
        task = self.core.create_task(title="Test", role="qa_engineer", acceptance=["Tests pass"])
        self.core.transition(task.task_id, "ready")
        self.core.transition(task.task_id, "in_progress")
        self.core.transition(task.task_id, "review")
        with self.assertRaisesRegex(ValueError, "test evidence"):
            self.core.transition(task.task_id, "done")

    def test_record_result_enables_evidence_based_completion(self):
        task = self.core.create_task(title="Build controller", role="gameplay_engineer", acceptance=["Builds"])
        self.core.transition(task.task_id, "ready")
        self.core.transition(task.task_id, "in_progress")
        self.core.record_result(
            task.task_id,
            summary="Controller implemented",
            branch="feat/controller",
            changed_files=["Source/Rift/Controller.cpp"],
            test_evidence=["Automation: 12 passed"],
        )
        self.core.transition(task.task_id, "review")
        completed = self.core.transition(task.task_id, "done")
        self.assertEqual(completed.status, "done")
        self.assertEqual(completed.branch, "feat/controller")

    def test_record_result_rejects_empty_update(self):
        task = self.core.create_task(title="Task", role="game_designer", acceptance=["Done"])
        with self.assertRaisesRegex(ValueError, "at least one result field"):
            self.core.record_result(task.task_id)

    def test_store_uses_unique_atomic_temp_files(self):
        task = self.core.create_task(title="Persist", role="qa_engineer", acceptance=["Stored"])
        self.assertTrue(self.core.store.path.exists())
        leftovers = list(Path(self.tmp.name).glob(".tasks-*.tmp"))
        self.assertEqual(leftovers, [])
        payload = json.loads(self.core.store.path.read_text(encoding="utf-8"))
        self.assertEqual(payload[0]["task_id"], task.task_id)

    def test_old_task_json_remains_readable(self):
        old = {
            "title": "Legacy", "role": "game_designer", "acceptance": ["Read"],
            "description": "", "provider": "manual", "dependencies": [],
            "approval_category": None, "status": "proposed", "task_id": "legacy-id",
            "created_at": "2026-01-01T00:00:00+00:00",
            "updated_at": "2026-01-01T00:00:00+00:00", "branch": None,
            "result_summary": None, "changed_files": [], "test_evidence": [],
            "approval_granted": False,
        }
        task = Task.from_dict(old)
        self.assertIsNone(task.approval_granted_by)
        self.assertIsNone(task.approval_granted_at)

    def test_old_approved_task_gets_legacy_audit_metadata(self):
        old = {
            "title": "Legacy approval", "role": "release_engineer", "acceptance": ["Read"],
            "approval_category": "release", "approval_granted": True,
            "updated_at": "2026-01-02T00:00:00+00:00",
        }
        task = Task.from_dict(old)
        task.validate()
        self.assertEqual(task.approval_granted_by, "legacy-record")
        self.assertEqual(task.approval_granted_at, old["updated_at"])

    def test_concurrent_threads_do_not_lose_task_additions(self):
        errors = []
        def add(index):
            try:
                self.core.create_task(
                    title=f"Task {index}", role="qa_engineer", acceptance=["Created"]
                )
            except Exception as exc:
                errors.append(exc)

        workers = [threading.Thread(target=add, args=(i,)) for i in range(12)]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join()
        self.assertEqual(errors, [])
        self.assertEqual(len(self.core.store.list()), 12)

    def test_concurrent_result_updates_do_not_overwrite_each_other(self):
        task = self.core.create_task(title="Shared task", role="qa_engineer", acceptance=["Recorded"])
        errors = []
        def record(index):
            try:
                self.core.record_result(
                    task.task_id,
                    changed_files=[f"file-{index}.cpp"],
                    test_evidence=[f"test-{index} passed"],
                )
            except Exception as exc:
                errors.append(exc)

        workers = [threading.Thread(target=record, args=(i,)) for i in range(10)]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join()
        saved = self.core.store.get(task.task_id)
        self.assertEqual(errors, [])
        self.assertEqual(len(saved.changed_files), 10)
        self.assertEqual(len(saved.test_evidence), 10)


if __name__ == "__main__":
    unittest.main()
