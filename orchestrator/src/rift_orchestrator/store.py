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

from .models import Task


class TaskStore:
    """Atomic JSON task store for multiple processes on one local machine.

    A process-wide RLock serializes threads and an OS file lock serializes
    independent CLI processes. This is not a multi-user or distributed store.
    """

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
                handle.write(b"\0")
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
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        return [Task.from_dict(item) for item in payload]

    def _write(self, tasks: list[Task]) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        temp_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.root,
                prefix=".tasks-",
                suffix=".tmp",
                delete=False,
            ) as handle:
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
        with self._process_lock:
            return self._read()

    def get(self, task_id: str) -> Task:
        with self._process_lock:
            for task in self._read():
                if task.task_id == task_id:
                    return task
        raise KeyError(f"Task not found: {task_id}")

    def add(self, task: Task) -> Task:
        task.validate()
        with self._process_lock, self._exclusive_file_lock():
            tasks = self._read()
            if any(existing.task_id == task.task_id for existing in tasks):
                raise ValueError(f"Task already exists: {task.task_id}")
            tasks.append(task)
            self._write(tasks)
        return task

    @staticmethod
    def _validate_mutation(existing: Task, updated: Task) -> None:
        if updated.task_id != existing.task_id:
            raise ValueError("A task mutation cannot change its task ID")
        if existing.status in {"done", "cancelled"}:
            raise ValueError("Completed or cancelled tasks are immutable")
        if existing.approval_granted and (
            not updated.approval_granted
            or updated.approval_granted_by != existing.approval_granted_by
            or updated.approval_granted_at != existing.approval_granted_at
        ):
            raise ValueError("Recorded approval audit metadata is immutable")

    def update(self, updated: Task) -> Task:
        updated.validate()
        with self._process_lock, self._exclusive_file_lock():
            tasks = self._read()
            for index, task in enumerate(tasks):
                if task.task_id == updated.task_id:
                    self._validate_mutation(task, updated)
                    tasks[index] = updated
                    self._write(tasks)
                    return updated
        raise KeyError(f"Task not found: {updated.task_id}")

    def mutate(self, task_id: str, operation: Callable[[Task], Task]) -> Task:
        """Apply one read/modify/write operation without thread or process races."""
        with self._process_lock, self._exclusive_file_lock():
            tasks = self._read()
            for index, task in enumerate(tasks):
                if task.task_id == task_id:
                    original = copy.deepcopy(task)
                    updated = operation(task)
                    self._validate_mutation(original, updated)
                    updated.validate()
                    tasks[index] = updated
                    self._write(tasks)
                    return updated
        raise KeyError(f"Task not found: {task_id}")
