import argparse
from pathlib import Path

import storage


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLI task tracker")
    parser.add_argument("--store", type=Path, default=storage.DEFAULT_STORE)
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a task")
    add_p.add_argument("title", help="Task title")

    list_p = sub.add_parser("list", help="List tasks")
    list_p.add_argument("--pending", action="store_true", help="Only show open tasks")

    done_p = sub.add_parser("done", help="Mark a task complete")
    done_p.add_argument("id", type=int, help="Task ID")

    rm_p = sub.add_parser("remove", help="Delete a task")
    rm_p.add_argument("id", type=int, help="Task ID")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "add":
        item = storage.add_task(args.title, args.store)
        print(f"Added #{item['id']}: {item['title']}")
    elif args.command == "list":
        rows = storage.list_tasks(show_all=not args.pending, path=args.store)
        if not rows:
            print("No tasks.")
            return 0
        for row in rows:
            mark = "x" if row.get("done") else " "
            print(f"[{mark}] {row['id']}: {row['title']}")
    elif args.command == "done":
        if not storage.complete_task(args.id, args.store):
            print(f"Task #{args.id} not found.")
            return 1
        print(f"Completed #{args.id}")
    elif args.command == "remove":
        if not storage.remove_task(args.id, args.store):
            print(f"Task #{args.id} not found.")
            return 1
        print(f"Removed #{args.id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
