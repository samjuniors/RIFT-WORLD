from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

ROLES = {
    "game_director", "game_designer", "gameplay_engineer", "world_artist",
    "multiplayer_engineer", "qa_engineer", "security_engineer", "release_engineer",
}
PROVIDERS = {"claude_code", "codex", "antigravity", "gemini", "manual"}
STATUSES = {"proposed", "ready", "in_progress", "review", "blocked", "done", "cancelled"}
APPROVAL_CATEGORIES = {"scope_change", "spending", "asset_purchase", "publishing", "production_change", "release"}


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _fingerprint(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass
class Task:
    title: str
    role: str
    acceptance: list[str]
    description: str = ""
    provider: str = "manual"
    dependencies: list[str] = field(default_factory=list)
    approval_category: str | None = None
    status: str = "proposed"
    task_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: str = field(default_factory=now)
    updated_at: str = field(default_factory=now)
    branch: str | None = None
    result_summary: str | None = None
    changed_files: list[str] = field(default_factory=list)
    test_evidence: list[str] = field(default_factory=list)
    approval_granted: bool = False
    approval_granted_by: str | None = None
    approval_granted_at: str | None = None
    approval_scope_digest: str | None = None
    reviewed_result_digest: str | None = None
    version: int = 1

    def approval_scope_fingerprint(self) -> str:
        return _fingerprint({
            "title": self.title, "role": self.role, "acceptance": self.acceptance,
            "description": self.description, "dependencies": self.dependencies,
            "approval_category": self.approval_category,
        })

    def result_fingerprint(self) -> str:
        return _fingerprint({
            "branch": self.branch, "summary": self.result_summary,
            "changed_files": self.changed_files, "test_evidence": self.test_evidence,
        })

    def validate(self) -> None:
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if self.role not in ROLES:
            raise ValueError(f"Unknown role: {self.role}")
        if self.provider not in PROVIDERS:
            raise ValueError(f"Unknown provider: {self.provider}")
        if self.status not in STATUSES:
            raise ValueError(f"Unknown status: {self.status}")
        if self.approval_category is not None and self.approval_category not in APPROVAL_CATEGORIES:
            raise ValueError(f"Unknown approval category: {self.approval_category}")
        if not self.acceptance or any(not item.strip() for item in self.acceptance):
            raise ValueError("At least one non-empty acceptance criterion is required")
        if self.task_id in self.dependencies:
            raise ValueError("A task cannot depend on itself")
        if self.version < 1:
            raise ValueError("Task version must be positive")
        if self.approval_granted:
            if not (self.approval_granted_by and self.approval_granted_by.strip()
                    and self.approval_granted_at and self.approval_granted_at.strip()):
                raise ValueError("Granted approvals require a non-empty actor and timestamp")
            if self.approval_scope_digest != self.approval_scope_fingerprint():
                raise ValueError("Approval does not match the task scope")
        elif any(value is not None for value in (
            self.approval_granted_by, self.approval_granted_at, self.approval_scope_digest
        )):
            raise ValueError("Unapproved tasks cannot contain approval audit metadata")
        if self.status == "done":
            if self.approval_category is not None and not self.approval_granted:
                raise ValueError("Completed gated tasks require recorded human approval")
            if (not self.result_summary or not self.result_summary.strip()
                    or not any(item.strip() for item in self.test_evidence)):
                raise ValueError("Completed tasks require a result summary and non-empty test evidence")
            if self.reviewed_result_digest != self.result_fingerprint():
                raise ValueError("Completed tasks require review of the exact recorded result")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Task":
        legacy = dict(data)
        legacy.setdefault("version", 1)
        if legacy.get("approval_granted"):
            legacy.setdefault("approval_granted_by", "legacy-record")
            legacy.setdefault("approval_granted_at", legacy.get("updated_at") or legacy.get("created_at") or now())
        task = cls(**legacy)
        if task.approval_granted and task.approval_scope_digest is None:
            task.approval_scope_digest = task.approval_scope_fingerprint()
        if task.status == "done" and task.reviewed_result_digest is None:
            task.reviewed_result_digest = task.result_fingerprint()
        return task
