from __future__ import annotations

import argparse
import json

from .core import Orchestrator
from .models import PROVIDERS, ROLES


def main() -> None:
    parser = argparse.ArgumentParser(prog="rift-orchestrator")
    sub = parser.add_subparsers(dest="command", required=True)

    create = sub.add_parser("create", help="Create a development task")
    create.add_argument("--title", required=True)
    create.add_argument("--role", required=True, choices=sorted(ROLES))
    create.add_argument("--acceptance", action="append", required=True)
    create.add_argument("--description", default="")
    create.add_argument("--provider", choices=sorted(PROVIDERS), default="manual")
    create.add_argument("--approval-category", default=None)

    sub.add_parser("list", help="List tasks")
    show = sub.add_parser("show", help="Show a task")
    show.add_argument("task_id")

    transition = sub.add_parser("transition", help="Change task status")
    transition.add_argument("task_id")
    transition.add_argument("status", choices=["ready", "in_progress", "review", "blocked", "done", "cancelled"])

    approve = sub.add_parser("approve", help="Record human approval")
    approve.add_argument("task_id")

    args = parser.parse_args()
    orchestrator = Orchestrator()

    if args.command == "create":
        task = orchestrator.create_task(
            title=args.title, role=args.role, acceptance=args.acceptance,
            description=args.description, provider=args.provider,
            approval_category=args.approval_category,
        )
        print(json.dumps(task.to_dict(), indent=2))
    elif args.command == "list":
        print(json.dumps([t.to_dict() for t in orchestrator.store.list()], indent=2))
    elif args.command == "show":
        print(json.dumps(orchestrator.store.get(args.task_id).to_dict(), indent=2))
    elif args.command == "transition":
        print(json.dumps(orchestrator.transition(args.task_id, args.status).to_dict(), indent=2))
    elif args.command == "approve":
        print(json.dumps(orchestrator.approve(args.task_id).to_dict(), indent=2))


if __name__ == "__main__":
    main()
