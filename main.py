"""
    Code written in PythonFuck style by me >:)
"""

import json, os, datetime; 
datetime = datetime.datetime; 
DATA_FILE = "tasks.json"; 
Task = type(
    "Task", 
    (), 
    {
        "__init__": lambda 
        self, title, description="", priority = 3, done=False, created_at=None : (
            setattr(self, "title", title),
            setattr(self, "description", description),
            setattr(self, "priority", priority),
            setattr(self, "done", done),
            setattr(self, "created_at", created_at or datetime.now().isoformat()),
            None
        )[-1],
        "to_dict": lambda 
        self: (
            {
                "title": self.title,
                "description": self.description,
                "priority": self.priority,
                "done": self.done,
                "created_at": self.created_at,
            },
        )[0],
        "from_dict": lambda 
        data: (
            Task(
                title=data["title"],
                description=data.get("description", ""),
                priority=data.get("priority", 3),
                done=data.get("done", False),
                created_at=data.get("created_at"),
            )
        ),
        "__str__": lambda 
        self: (
            (status := "✔" if self.done else "✘"),
            f"[{status}] {self.title} (priority={self.priority})"
        )[1]
    }
); 
TaskManager = type(
    "TaskManager", 
    (), 
    {
        "__init__": lambda 
        self, filename: (
            setattr(self, "filename", filename),
            setattr(self, "tasks", self.load_tasks()),
            None
        )[-1],
        "load_tasks": lambda 
        self: (
            [] if not os.path.exists(self.filename) else 
            (
                (f := open(self.filename, "r", encoding="utf-8")),
                [Task.from_dict(item) for item in json.load(f)]
            )[1],
        )[0],
        "save_tasks": lambda 
        self: (
            (f := open(self.filename, "w", encoding="utf-8")),
            json.dump([task.to_dict() for task in self.tasks], f, indent=4, ensure_ascii=False),
            None
        )[-1],
        "add_task": lambda 
        self, title, description="", priority=3: (
            self.tasks.append(Task(title, description, priority)),
            self.save_tasks(),
            None
        )[-1],
        "list_tasks": lambda 
        self: (
            print("No tasks found") if not self.tasks else (
                [print(f"{idx + 1}. {task}") for idx, task in enumerate(self.tasks)]
            ),
            None
        )[-1],
        "mark_done": lambda 
        self, index: (
            (
                setattr(self.tasks[index], "done", True),
                self.save_tasks()
            ) if 0 <= index < len(self.tasks) else (
                print("Invalid task index.")
            ),
            None
        )[-1],
        "delete_task": lambda 
        self, index: (
            (
                self.tasks.pop(index),
                self.save_tasks()
            ) if 0 <= index < len(self.tasks) else (
                print("Invalid task index.")
            ),
            None
        )[-1]
    }
); 
manager = TaskManager(DATA_FILE);
main = lambda: any(
    (
        (
            print("\n--- Task Manager ---"),
            print("1. Add task"),
            print("2. List tasks"),
            print("3. Mark task as done"),
            print("4. Delete task"),
            print("5. Exit")
        ),
        (choice := input("Choose option: ")),
        (
            (
                (
                    (title := input("Title: ")),
                    (description := input("Description: ")),
                    (priority := int(input("Priority (1-5): "))),
                    manager.add_task(title, description, priority),
                    None
                )[-1]
            ) if choice == "1" else (
                (
                    manager.list_tasks(),
                    None
                )[-1]
            ) if choice == "2" else (
                (
                    manager.list_tasks(),
                    (index := int(input("Task number to mark as done: ")) - 1),
                    manager.mark_done(index),
                    None
                )[-1]
            ) if choice == "3" else (
                (
                    manager.list_tasks(),
                    (index := int(input("Task number to delete: ")) - 1),
                    manager.delete_task(index),
                    None
                )[-1]
            ) if choice == "4" else (
                (
                    print("Goodbye!"),
                    1
                )[-1]
            ) if choice == "5" else (
                print("Invalid option.")
            )
        )
    )[-1]
    for _ in iter(int, 1)
); 
main() if __name__ == "__main__" else None