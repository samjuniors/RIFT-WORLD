import json
import multiprocessing
import tempfile
import threading
import unittest
from pathlib import Path

from rift_orchestrator.core import Orchestrator
from rift_orchestrator.models import Task
from rift_orchestrator.store import TaskStore


def _record_result_in_process(root: str, task_id: str, index: int) -> None:
    core = Orchestrator(TaskStore(Path(root)))
    core.record_result(
        task_id,
        changed_files=[f"process-{index}.cpp"],
        test_evidence=[f"process-{index} passed"],
    )


def _mark_done(task: Task) -> Task:
    task.status = "done"
    return task


def _revoke_approval(task: Task) -> Task:
    task.approval_granted = False
    task.approval_granted_by = None
    task.approval_granted_at = None
    return task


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


    def test_approval_is_required_before_completion(self):
        task = self.core.create_task(
            title="Publish build", role="release_engineer", acceptance=["Build verified"],
            approval_category="release",
        )
        self.core.transition(task.task_id, "ready")
        self.core.transition(task.task_id, "in_progress")
        self.core.record_result(
            task.task_id, summary="Build verified", test_evidence=["Package smoke test passed"]
        )
        self.core.transition(task.task_id, "review")
        with self.assertRaisesRegex(ValueError, "human approval"):
            self.core.transition(task.task_id, "done")
        self.core.approve(task.task_id, actor="game_director")
        self.core.transition(task.task_id, "done")

    def test_blank_acceptance_and_test_evidence_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "non-empty acceptance"):
            self.core.create_task(title="Bad", role="qa_engineer", acceptance=["  "])
        task = self.core.create_task(title="Evidence", role="qa_engineer", acceptance=["Pass"])
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            self.core.record_result(
                task.task_id, summary="Finished", test_evidence=["  "]
            )

    def test_store_api_cannot_bypass_completion_gate(self):
        task = self.core.create_task(
            title="Direct store update", role="qa_engineer", acceptance=["Validated"]
        )
        forged = self.core.store.get(task.task_id)
        forged.status = "done"
        with self.assertRaisesRegex(ValueError, "result summary"):
            self.core.store.update(forged)
        with self.assertRaisesRegex(ValueError, "result summary"):
            self.core.store.mutate(task.task_id, lambda current: _mark_done(current))
        with self.assertRaisesRegex(ValueError, "result summary"):
            self.core.store.add(
                Task(
                    title="Forged completed task", role="qa_engineer",
                    acceptance=["Validated"], status="done",
                )
            )

    def test_store_api_cannot_rewrite_approval_audit(self):
        task = self.core.create_task(
            title="Approved task", role="release_engineer", acceptance=["Reviewed"],
            approval_category="release",
        )
        approved = self.core.approve(task.task_id, actor="game_director")
        forged = self.core.store.get(task.task_id)
        forged.approval_granted_by = "forged_actor"
        with self.assertRaisesRegex(ValueError, "explicit approval operation"):
            self.core.store.update(forged)
        with self.assertRaisesRegex(ValueError, "explicit approval operation"):
            self.core.store.mutate(
                task.task_id, lambda current: _revoke_approval(current)
            )
        saved = self.core.store.get(task.task_id)
        self.assertEqual(saved.approval_granted_by, approved.approval_granted_by)
        self.assertEqual(saved.approval_granted_at, approved.approval_granted_at)

    def test_completed_tasks_cannot_be_rewritten_or_reapproved(self):
        task = self.core.create_task(
            title="Release", role="release_engineer", acceptance=["Released"],
            approval_category="release",
        )
        self.core.approve(task.task_id, actor="game_director")
        self.core.transition(task.task_id, "ready")
        self.core.transition(task.task_id, "in_progress")
        self.core.record_result(task.task_id, summary="Released", test_evidence=["Release verified"])
        self.core.transition(task.task_id, "review")
        self.core.transition(task.task_id, "done")
        with self.assertRaisesRegex(ValueError, "Cannot modify results"):
            self.core.record_result(task.task_id, summary="Changed after completion")
        with self.assertRaisesRegex(ValueError, "completed or cancelled"):
            self.core.approve(task.task_id, actor="another_director")

    def test_reapproval_is_rejected_without_overwriting_audit_record(self):
        task = self.core.create_task(
            title="Paid asset", role="world_artist", acceptance=["Licence checked"],
            approval_category="asset_purchase",
        )
        approved = self.core.approve(task.task_id, actor="game_director")
        with self.assertRaisesRegex(ValueError, "already been recorded"):
            self.core.approve(task.task_id, actor="different_actor")
        saved = self.core.store.get(task.task_id)
        self.assertEqual(saved.approval_granted_by, approved.approval_granted_by)
        self.assertEqual(saved.approval_granted_at, approved.approval_granted_at)

    def test_cancelled_dependency_reports_recovery_path(self):
        dependency = self.core.create_task(
            title="Cancelled prerequisite", role="game_designer", acceptance=["Designed"]
        )
        dependent = self.core.create_task(
            title="Dependent work", role="gameplay_engineer", acceptance=["Implemented"],
            dependencies=[dependency.task_id],
        )
        self.core.transition(dependency.task_id, "cancelled")
        with self.assertRaisesRegex(ValueError, "Dependency was cancelled"):
            self.core.transition(dependent.task_id, "ready")

    def test_cancelled_task_cannot_authorize_sensitive_actions(self):
        task = self.core.create_task(
            title="Cancelled release", role="release_engineer", acceptance=["Released"]
        )
        self.core.transition(task.task_id, "cancelled")
        self.assertFalse(self.core.authorize_sensitive_action(task.task_id))

    def test_completed_dependency_unblocks_dependent(self):
        dependency = self.core.create_task(
            title="Design rules", role="game_designer", acceptance=["Rules approved"]
        )
        dependent = self.core.create_task(
            title="Implement rules", role="gameplay_engineer", acceptance=["Implemented"],
            dependencies=[dependency.task_id],
        )
        self.core.transition(dependency.task_id, "ready")
        self.core.transition(dependency.task_id, "in_progress")
        self.core.record_result(
            dependency.task_id, summary="Rules approved", test_evidence=["Design review passed"]
        )
        self.core.transition(dependency.task_id, "review")
        self.core.transition(dependency.task_id, "done")
        self.assertEqual(self.core.transition(dependent.task_id, "ready").status, "ready")

    def test_concurrent_processes_do_not_lose_result_updates(self):
        task = self.core.create_task(title="Multi-process", role="qa_engineer", acceptance=["Recorded"])
        workers = [
            multiprocessing.Process(
                target=_record_result_in_process, args=(self.tmp.name, task.task_id, index)
            )
            for index in range(6)
        ]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join(timeout=20)
        for worker in workers:
            if worker.is_alive():
                worker.terminate()
                worker.join()
            self.assertEqual(worker.exitcode, 0)
        saved = self.core.store.get(task.task_id)
        self.assertEqual(len(saved.changed_files), 6)
        self.assertEqual(len(saved.test_evidence), 6)


    def test_approval_cannot_be_forged_through_add_or_generic_mutation(self):
        forged = Task(title="Forged", role="release_engineer", acceptance=["Pass"],
                      approval_category="release", approval_granted=True,
                      approval_granted_by="actor", approval_granted_at="timestamp")
        forged.approval_scope_digest = forged.approval_scope_fingerprint()
        with self.assertRaisesRegex(ValueError, "explicit approval operation"):
            self.core.store.add(forged)
        task = self.core.create_task(title="Gate", role="release_engineer",
                                     acceptance=["Pass"], approval_category="release")
        changed = self.core.store.get(task.task_id)
        changed.approval_granted = True
        changed.approval_granted_by = "actor"
        changed.approval_granted_at = "timestamp"
        changed.approval_scope_digest = changed.approval_scope_fingerprint()
        with self.assertRaisesRegex(ValueError, "explicit approval operation"):
            self.core.store.update(changed)

    def test_approval_scope_cannot_change_after_grant(self):
        task = self.core.create_task(title="Release", role="release_engineer",
                                     acceptance=["Build A"], approval_category="release")
        self.core.approve(task.task_id, actor="founder")
        changed = self.core.store.get(task.task_id)
        changed.acceptance = ["Different build"]
        with self.assertRaisesRegex(ValueError, "Approved task scope is immutable"):
            self.core.store.update(changed)

    def test_stale_update_is_rejected_without_losing_new_evidence(self):
        task = self.core.create_task(title="Concurrent", role="qa_engineer", acceptance=["Pass"])
        stale = self.core.store.get(task.task_id)
        self.core.record_result(task.task_id, test_evidence=["fresh test passed"])
        stale.description = "stale writer"
        with self.assertRaisesRegex(ValueError, "Stale task version"):
            self.core.store.update(stale)
        self.assertEqual(self.core.store.get(task.task_id).test_evidence, ["fresh test passed"])

    def test_result_cannot_change_while_under_review(self):
        task = self.core.create_task(title="Review", role="qa_engineer", acceptance=["Pass"])
        self.core.transition(task.task_id, "ready")
        self.core.transition(task.task_id, "in_progress")
        self.core.record_result(task.task_id, summary="v1", test_evidence=["tests passed"])
        self.core.transition(task.task_id, "review")
        with self.assertRaisesRegex(ValueError, "in_progress"):
            self.core.record_result(task.task_id, summary="v2")
        self.core.transition(task.task_id, "done")
        self.assertEqual(self.core.store.get(task.task_id).result_summary, "v1")

    def test_self_dependency_and_blank_approval_audit_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "cannot depend on itself"):
            Task(title="Loop", role="game_designer", acceptance=["Pass"],
                 task_id="same", dependencies=["same"]).validate()
        with self.assertRaisesRegex(ValueError, "non-empty actor and timestamp"):
            Task(title="Bad approval", role="release_engineer", acceptance=["Pass"],
                 approval_category="release", approval_granted=True,
                 approval_granted_by=" ", approval_granted_at=" ").validate()


if __name__ == "__main__":
    unittest.main()
