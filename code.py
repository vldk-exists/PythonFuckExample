"""
    Original code written by chatgpt
"""

import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

class Task:
    def __init__(self, title, description="", priority=3, done=False, created_at=None):
        self.title = title
        self.description = description
        self.priority = priority
        self.done = done
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "done": self.done,
            "created_at": self.created_at,
        }

    @staticmethod
    def from_dict(data):
        return Task(
            title=data["title"],
            description=data.get("description", ""),
            priority=data.get("priority", 3),
            done=data.get("done", False),
            created_at=data.get("created_at"),
        )

    def __str__(self):
        status = "✔" if self.done else "✘"
        return f"[{status}] {self.title} (priority={self.priority})"


class TaskManager:
    def __init__(self, filename):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [Task.from_dict(item) for item in data]

    def save_tasks(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4, ensure_ascii=False)

    def add_task(self, title, description="", priority=3):
        task = Task(title, description, priority)
        self.tasks.append(task)
        self.save_tasks()

    def list_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return
        for idx, task in enumerate(sorted(self.tasks, key=lambda x: x.priority)):
            print(f"{idx + 1}. {task}")

    def mark_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].done = True
            self.save_tasks()
        else:
            print("Invalid task index.")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            self.save_tasks()
        else:
            print("Invalid task index.")


def main():
    manager = TaskManager(DATA_FILE)

    while True:
        print("\n--- Task Manager ---")
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            priority = int(input("Priority (1-5): "))
            manager.add_task(title, description, priority)

        elif choice == "2":
            manager.list_tasks()

        elif choice == "3":
            manager.list_tasks()
            index = int(input("Task number to mark as done: ")) - 1
            manager.mark_done(index)

        elif choice == "4":
            manager.list_tasks()
            index = int(input("Task number to delete: ")) - 1
            manager.delete_task(index)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()