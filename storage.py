import json
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_STORE = Path("tasks.json")


def load_tasks(path: Path = DEFAULT_STORE) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(tasks: list[dict], path: Path = DEFAULT_STORE) -> None:
    path.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def add_task(title: str, path: Path = DEFAULT_STORE) -> dict:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Task title cannot be empty")
    tasks = load_tasks(path)
    next_id = max((t["id"] for t in tasks), default=0) + 1
    item = {
        "id": next_id,
        "title": cleaned,
        "done": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(item)
    save_tasks(tasks, path)
    return item


def list_tasks(show_all: bool = True, path: Path = DEFAULT_STORE) -> list[dict]:
    tasks = load_tasks(path)
    if show_all:
        return tasks
    return [t for t in tasks if not t.get("done")]


def complete_task(task_id: int, path: Path = DEFAULT_STORE) -> bool:
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks, path)
            return True
    return False


def remove_task(task_id: int, path: Path = DEFAULT_STORE) -> bool:
    tasks = load_tasks(path)
    remaining = [t for t in tasks if t["id"] != task_id]
    if len(remaining) == len(tasks):
        return False
    save_tasks(remaining, path)
    return True
