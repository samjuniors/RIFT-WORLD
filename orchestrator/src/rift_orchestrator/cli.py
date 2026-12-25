from __future__ import annotations

import argparse
import json

from .core import Orchestrator
from .models import APPROVAL_CATEGORIES, PROVIDERS, ROLES


def _print(value) -> None:
    print(json.dumps(value, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(prog="rift-orchestrator")
    sub = parser.add_subparsers(dest="command", required=True)

    create = sub.add_parser("create", help="Create a development task")
    create.add_argument("--title", required=True)
    create.add_argument("--role", required=True, choices=sorted(ROLES))
    create.add_argument("--acceptance", action="append", required=True)
    create.add_argument("--description", default="")
    create.add_argument("--provider", choices=sorted(PROVIDERS), default="manual")
    create.add_argument("--approval-category", choices=sorted(APPROVAL_CATEGORIES), default=None)
    create.add_argument("--dependency", action="append", default=[])

    sub.add_parser("list", help="List tasks")
    show = sub.add_parser("show", help="Show a task")
    show.add_argument("task_id")

    transition = sub.add_parser("transition", help="Change task status")
    transition.add_argument("task_id")
    transition.add_argument(
        "status",
        choices=["ready", "in_progress", "review", "blocked", "done", "cancelled"],
    )

    approve = sub.add_parser("approve", help="Record human approval")
    approve.add_argument("task_id")
    approve.add_argument("--by", required=True, help="Human approver identifier")

    record = sub.add_parser("record", help="Record task result and validation evidence")
    record.add_argument("task_id")
    record.add_argument("--summary")
    record.add_argument("--branch")
    record.add_argument("--file", action="append", default=[])
    record.add_argument("--test-evidence", action="append", default=[])

    args = parser.parse_args()
    orchestrator = Orchestrator()

    try:
        if args.command == "create":
            task = orchestrator.create_task(
                title=args.title,
                role=args.role,
                acceptance=args.acceptance,
                description=args.description,
                provider=args.provider,
                approval_category=args.approval_category,
                dependencies=args.dependency,
            )
            _print(task.to_dict())
        elif args.command == "list":
            _print([task.to_dict() for task in orchestrator.store.list()])
        elif args.command == "show":
            _print(orchestrator.store.get(args.task_id).to_dict())
        elif args.command == "transition":
            _print(orchestrator.transition(args.task_id, args.status).to_dict())
        elif args.command == "approve":
            _print(orchestrator.approve(args.task_id, actor=args.by).to_dict())
        elif args.command == "record":
            _print(
                orchestrator.record_result(
                    args.task_id,
                    summary=args.summary,
                    branch=args.branch,
                    changed_files=args.file,
                    test_evidence=args.test_evidence,
                ).to_dict()
            )
    except (KeyError, ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
