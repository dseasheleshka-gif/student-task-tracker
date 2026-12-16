"""A tiny command-line task tracker for students."""
import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks):
    DATA_FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def add_task(title):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")
    tasks = load_tasks()
    task = {"id": max((item["id"] for item in tasks), default=0) + 1,
            "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    return task


def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            return task
    raise KeyError(f"Task {task_id} was not found")


def list_tasks():
    return load_tasks()


if __name__ == "__main__":
    print("Student Task Tracker")
    print("Use add_task(), complete_task() and list_tasks() from Python.")
