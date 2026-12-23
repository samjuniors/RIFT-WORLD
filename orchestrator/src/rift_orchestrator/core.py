from __future__ import annotations

from .models import Task, now
from .store import TaskStore


class Orchestrator:
    """Deterministic workflow core; model/provider execution is an explicit adapter."""

    def __init__(self, store: TaskStore | None = None):
        self.store = store or TaskStore()

    def create_task(self, **kwargs) -> Task:
        task = Task(**kwargs)
        task.validate()
        if task.dependencies:
            known = {item.task_id for item in self.store.list()}
            missing = set(task.dependencies) - known
            if missing:
                raise ValueError(f"Unknown dependencies: {', '.join(sorted(missing))}")
        return self.store.add(task)

    def transition(self, task_id: str, status: str) -> Task:
        def apply(task: Task) -> Task:
            allowed = {
                "proposed": {"ready", "cancelled"},
                "ready": {"in_progress", "blocked", "cancelled"},
                "in_progress": {"review", "blocked", "cancelled"},
                "review": {"in_progress", "done", "blocked"},
                "blocked": {"ready", "cancelled"},
                "done": set(),
                "cancelled": set(),
            }
            if status not in allowed[task.status]:
                raise ValueError(f"Invalid transition: {task.status} -> {status}")
            if status == "ready":
                for dependency in task.dependencies:
                    dependency_status = self.store.get(dependency).status
                    if dependency_status == "cancelled":
                        raise ValueError(
                            f"Dependency was cancelled; revise this task's dependencies: {dependency}"
                        )
                    if dependency_status != "done":
                        raise ValueError(f"Dependency is not complete: {dependency}")
            if status == "done":
                if task.approval_category is not None and not task.approval_granted:
                    raise ValueError("Completion requires the recorded human approval")
                if (
                    not task.result_summary
                    or not task.result_summary.strip()
                    or not any(item.strip() for item in task.test_evidence)
                ):
                    raise ValueError("Completion requires a result summary and non-empty test evidence")
            task.status = status
            task.updated_at = now()
            return task

        return self.store.mutate(task_id, apply)

    def record_result(
        self,
        task_id: str,
        *,
        summary: str | None = None,
        branch: str | None = None,
        changed_files: list[str] | None = None,
        test_evidence: list[str] | None = None,
    ) -> Task:
        if not any((summary, branch, changed_files, test_evidence)):
            raise ValueError("Provide at least one result field")

        if changed_files is not None and any(not item.strip() for item in changed_files):
            raise ValueError("Changed file paths cannot be empty")
        if test_evidence is not None and any(not item.strip() for item in test_evidence):
            raise ValueError("Test evidence entries cannot be empty")

        def apply(task: Task) -> Task:
            if task.status in {"done", "cancelled"}:
                raise ValueError("Cannot modify results on a completed or cancelled task")
            if summary is not None:
                if not summary.strip():
                    raise ValueError("Result summary cannot be empty")
                task.result_summary = summary
            if branch is not None:
                task.branch = branch
            if changed_files:
                task.changed_files = list(dict.fromkeys([*task.changed_files, *changed_files]))
            if test_evidence:
                task.test_evidence = list(dict.fromkeys([*task.test_evidence, *test_evidence]))
            task.updated_at = now()
            return task

        return self.store.mutate(task_id, apply)

    def approve(self, task_id: str, actor: str) -> Task:
        actor = actor.strip()
        if not actor:
            raise ValueError("Approval actor cannot be empty")

        def apply(task: Task) -> Task:
            if task.status in {"done", "cancelled"}:
                raise ValueError("Cannot approve a completed or cancelled task")
            if task.approval_category is None:
                raise ValueError("This task does not require a special approval")
            if task.approval_granted:
                raise ValueError("Approval has already been recorded")
            task.approval_granted = True
            task.approval_granted_by = actor
            task.approval_granted_at = now()
            task.updated_at = task.approval_granted_at
            return task

        return self.store.mutate(task_id, apply)

    def authorize_sensitive_action(self, task_id: str) -> bool:
        task = self.store.get(task_id)
        if task.status in {"done", "cancelled"}:
            return False
        return task.approval_category is None or task.approval_granted
