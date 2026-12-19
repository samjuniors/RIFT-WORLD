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
        task = self.store.get(task_id)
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
                if self.store.get(dependency).status != "done":
                    raise ValueError(f"Dependency is not complete: {dependency}")
        if status == "done" and (not task.result_summary or not task.test_evidence):
            raise ValueError("Completion requires a result summary and test evidence")
        task.status = status
        task.updated_at = now()
        return self.store.update(task)

    def approve(self, task_id: str) -> Task:
        task = self.store.get(task_id)
        if not task.approval_category:
            raise ValueError("This task does not require a special approval")
        task.approval_granted = True
        task.updated_at = now()
        return self.store.update(task)

    def authorize_sensitive_action(self, task_id: str) -> bool:
        task = self.store.get(task_id)
        return not task.approval_category or task.approval_granted
