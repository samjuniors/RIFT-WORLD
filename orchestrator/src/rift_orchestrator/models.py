from __future__ import annotations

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
        if self.approval_granted and not (self.approval_granted_by and self.approval_granted_at):
            raise ValueError("Granted approvals require an actor and timestamp")
        if not self.approval_granted and (
            self.approval_granted_by is not None or self.approval_granted_at is not None
        ):
            raise ValueError("Unapproved tasks cannot contain approval audit metadata")
        if self.status == "done":
            if self.approval_category is not None and not self.approval_granted:
                raise ValueError("Completed gated tasks require recorded human approval")
            if (
                not self.result_summary
                or not self.result_summary.strip()
                or not any(item.strip() for item in self.test_evidence)
            ):
                raise ValueError("Completed tasks require a result summary and non-empty test evidence")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Task":
        # Preserve compatibility with task files written before approval audit fields existed.
        legacy = dict(data)
        if legacy.get("approval_granted"):
            legacy.setdefault("approval_granted_by", "legacy-record")
            legacy.setdefault("approval_granted_at", legacy.get("updated_at") or legacy.get("created_at") or now())
        return cls(**legacy)
