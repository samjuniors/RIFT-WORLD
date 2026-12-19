import tempfile
import unittest
from pathlib import Path

from rift_orchestrator.core import Orchestrator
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

    def test_approval_gate(self):
        task = self.core.create_task(
            title="Publish build", role="release_engineer", acceptance=["Build verified"],
            approval_category="release",
        )
        self.assertFalse(self.core.authorize_sensitive_action(task.task_id))
        self.core.approve(task.task_id)
        self.assertTrue(self.core.authorize_sensitive_action(task.task_id))

    def test_cannot_complete_without_evidence(self):
        task = self.core.create_task(title="Test", role="qa_engineer", acceptance=["Tests pass"])
        self.core.transition(task.task_id, "ready")
        self.core.transition(task.task_id, "in_progress")
        self.core.transition(task.task_id, "review")
        with self.assertRaisesRegex(ValueError, "test evidence"):
            self.core.transition(task.task_id, "done")


if __name__ == "__main__":
    unittest.main()
