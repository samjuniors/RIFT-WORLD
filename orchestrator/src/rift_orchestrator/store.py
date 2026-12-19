from __future__ import annotations

import json
import os
from pathlib import Path

from .models import Task


class TaskStore:
    def __init__(self, root: Path | None = None):
        self.root = root or Path(os.environ.get("RIFT_ORCHESTRATOR_HOME", ".rift"))
        self.path = self.root / "tasks.json"

    def _read(self) -> list[Task]:
        if not self.path.exists():
            return []
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        return [Task.from_dict(item) for item in payload]

    def _write(self, tasks: list[Task]) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        temp = self.path.with_suffix(".json.tmp")
        temp.write_text(json.dumps([t.to_dict() for t in tasks], indent=2), encoding="utf-8")
        temp.replace(self.path)

    def list(self) -> list[Task]:
        return self._read()

    def get(self, task_id: str) -> Task:
        for task in self._read():
            if task.task_id == task_id:
                return task
        raise KeyError(f"Task not found: {task_id}")

    def add(self, task: Task) -> Task:
        task.validate()
        tasks = self._read()
        tasks.append(task)
        self._write(tasks)
        return task

    def update(self, updated: Task) -> Task:
        updated.validate()
        tasks = self._read()
        for index, task in enumerate(tasks):
            if task.task_id == updated.task_id:
                tasks[index] = updated
                self._write(tasks)
                return updated
        raise KeyError(f"Task not found: {updated.task_id}")
