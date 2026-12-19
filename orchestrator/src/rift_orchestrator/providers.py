from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from .models import Task


@dataclass
class ExecutionReceipt:
    provider: str
    task_id: str
    summary: str
    changed_files: list[str]
    test_evidence: list[str]
    external_run_id: str | None = None


class ProviderAdapter(Protocol):
    name: str

    def execute(self, task: Task, workspace: str) -> ExecutionReceipt:
        """Execute only after explicit user authorization and return auditable evidence."""
        ...


class ManualAdapter:
    """Safe default: prepares work but never invokes an external AI agent."""

    name = "manual"

    def execute(self, task: Task, workspace: str) -> ExecutionReceipt:
        raise RuntimeError(
            "No live provider is connected. Export this task as a task packet and run it "
            "in the selected coding agent; attach its result and test evidence afterward."
        )
