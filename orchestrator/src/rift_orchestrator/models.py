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

    def validate(self) -> None:
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if self.role not in ROLES:
            raise ValueError(f"Unknown role: {self.role}")
        if self.provider not in PROVIDERS:
            raise ValueError(f"Unknown provider: {self.provider}")
        if self.status not in STATUSES:
            raise ValueError(f"Unknown status: {self.status}")
        if self.approval_category and self.approval_category not in APPROVAL_CATEGORIES:
            raise ValueError(f"Unknown approval category: {self.approval_category}")
        if not self.acceptance:
            raise ValueError("At least one acceptance criterion is required")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Task":
        return cls(**data)
