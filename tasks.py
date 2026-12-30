"""Simple task manager CLI: add, delete and list tasks.

Usage:
    python tasks.py add "タイトル"
    python tasks.py delete <id>
    python tasks.py list

Tasks are stored in tasks.json (override with the TASKS_FILE env var).
"""
import json
import os
import sys

DATA_FILE = os.environ.get("TASKS_FILE", "tasks.json")


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(title):
    tasks = load_tasks()
    task = {"id": max((t["id"] for t in tasks), default=0) + 1, "title": title}
    tasks.append(task)
    save_tasks(tasks)
    return task


def delete_task(task_id):
    tasks = load_tasks()
    remaining = [t for t in tasks if t["id"] != task_id]
    if len(remaining) == len(tasks):
        return False
    save_tasks(remaining)
    return True


def main(argv):
    if len(argv) >= 3 and argv[1] == "add":
        task = add_task(" ".join(argv[2:]))
        print(f"追加しました: [{task['id']}] {task['title']}")
    elif len(argv) == 3 and argv[1] == "delete" and argv[2].isdigit():
        if delete_task(int(argv[2])):
            print(f"削除しました: {argv[2]}")
        else:
            print(f"タスクが見つかりません: {argv[2]}", file=sys.stderr)
            return 1
    elif len(argv) == 2 and argv[1] == "list":
        tasks = load_tasks()
        if not tasks:
            print("タスクはありません")
        for t in tasks:
            print(f"[{t['id']}] {t['title']}")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
