from __future__ import annotations

import copy
import json
import os
import tempfile
import threading
import time
from collections.abc import Callable
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from .models import Task, now


class TaskStore:
    """Atomic local JSON store; not a network-shared or distributed database."""

    _process_lock = threading.RLock()

    def __init__(self, root: Path | None = None):
        self.root = root or Path(os.environ.get("RIFT_ORCHESTRATOR_HOME", ".rift"))
        self.path = self.root / "tasks.json"
        self.lock_path = self.root / ".tasks.lock"

    @contextmanager
    def _exclusive_file_lock(self) -> Iterator[None]:
        self.root.mkdir(parents=True, exist_ok=True)
        with self.lock_path.open("a+b") as handle:
            handle.seek(0, os.SEEK_END)
            if handle.tell() == 0:
                handle.write(b"\\0")
                handle.flush()
            handle.seek(0)
            if os.name == "nt":
                import msvcrt
                while True:
                    try:
                        msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                        break
                    except OSError:
                        time.sleep(0.05)
                try:
                    yield
                finally:
                    handle.seek(0)
                    msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
                try:
                    yield
                finally:
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)

    def _read(self) -> list[Task]:
        if not self.path.exists():
            return []
        return [Task.from_dict(item) for item in json.loads(self.path.read_text(encoding="utf-8"))]

    def _write(self, tasks: list[Task]) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        temp_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=self.root,
                                             prefix=".tasks-", suffix=".tmp", delete=False) as handle:
                temp_path = Path(handle.name)
                json.dump([task.to_dict() for task in tasks], handle, indent=2)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temp_path, self.path)
        finally:
            if temp_path is not None and temp_path.exists():
                temp_path.unlink()

    def list(self) -> list[Task]:
        with self._process_lock, self._exclusive_file_lock():
            return self._read()

    def get(self, task_id: str) -> Task:
        with self._process_lock, self._exclusive_file_lock():
            for task in self._read():
                if task.task_id == task_id:
                    return task
        raise KeyError(f"Task not found: {task_id}")

    def add(self, task: Task) -> Task:
        task.validate()
        if task.approval_granted:
            raise ValueError("Approval can only be recorded through the explicit approval operation")
        with self._process_lock, self._exclusive_file_lock():
            tasks = self._read()
            if any(existing.task_id == task.task_id for existing in tasks):
                raise ValueError(f"Task already exists: {task.task_id}")
            tasks.append(task)
            self._write(tasks)
        return task

    @staticmethod
    def _validate_mutation(existing: Task, updated: Task, *, allow_approval_grant: bool = False) -> None:
        if updated.task_id != existing.task_id:
            raise ValueError("A task mutation cannot change its task ID")
        if existing.status in {"done", "cancelled"}:
            raise ValueError("Completed or cancelled tasks are immutable")
        if updated.approval_category != existing.approval_category:
            raise ValueError("Approval category is immutable after task creation")
        old_approval = (existing.approval_granted, existing.approval_granted_by,
                        existing.approval_granted_at, existing.approval_scope_digest)
        new_approval = (updated.approval_granted, updated.approval_granted_by,
                        updated.approval_granted_at, updated.approval_scope_digest)
        if allow_approval_grant:
            if existing.approval_granted or not updated.approval_granted or existing.approval_category is None:
                raise ValueError("Only a pending gated task can receive an approval")
        elif new_approval != old_approval:
            raise ValueError("Approval can only be changed through the explicit approval operation")
        if existing.approval_granted and updated.approval_scope_fingerprint() != existing.approval_scope_digest:
            raise ValueError("Approved task scope is immutable; create a new task for changed scope")
        old_result = (existing.branch, existing.result_summary, existing.changed_files, existing.test_evidence)
        new_result = (updated.branch, updated.result_summary, updated.changed_files, updated.test_evidence)
        if existing.status == "review" and old_result != new_result and updated.status != "in_progress":
            raise ValueError("Reviewed result is immutable; return task to in_progress before changing evidence")

    def update(self, updated: Task) -> Task:
        with self._process_lock, self._exclusive_file_lock():
            tasks = self._read()
            for index, task in enumerate(tasks):
                if task.task_id == updated.task_id:
                    if updated.version != task.version:
                        raise ValueError(f"Stale task version: expected {task.version}, received {updated.version}")
                    self._validate_mutation(task, updated)
                    updated.version = task.version + 1
                    updated.updated_at = now()
                    updated.validate()
                    tasks[index] = updated
                    self._write(tasks)
                    return updated
        raise KeyError(f"Task not found: {updated.task_id}")

    def mutate(self, task_id: str, operation: Callable[[Task], Task], *,
               _allow_approval_grant: bool = False) -> Task:
        with self._process_lock, self._exclusive_file_lock():
            tasks = self._read()
            for index, task in enumerate(tasks):
                if task.task_id == task_id:
                    original = copy.deepcopy(task)
                    updated = operation(task)
                    self._validate_mutation(original, updated, allow_approval_grant=_allow_approval_grant)
                    updated.version = original.version + 1
                    updated.validate()
                    tasks[index] = updated
                    self._write(tasks)
                    return updated
        raise KeyError(f"Task not found: {task_id}")

    def grant_approval(self, task_id: str, actor: str) -> Task:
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
            task.approval_scope_digest = task.approval_scope_fingerprint()
            task.updated_at = task.approval_granted_at
            return task

        return self.mutate(task_id, apply, _allow_approval_grant=True)
