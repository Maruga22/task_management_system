from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

tasks = []


def add_task(title: str, description: str = None, due_date: str = None):
    title = validate_task_title(title)
    description = validate_task_description(description)
    due_date = validate_due_date(due_date) if due_date is not None else None

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    return task


def mark_task_as_complete(index):
    if isinstance(index, str):
        if not index.strip():
            raise ValueError("Task index or title must be non-empty.")
        try:
            index = int(index.strip())
        except ValueError:
            normalized_title = index.strip()
            for task in tasks:
                if task["title"] == normalized_title:
                    task["completed"] = True
                    return task
            raise ValueError(f"Task with title '{normalized_title}' not found.")

    if not isinstance(index, int):
        raise TypeError("Task index must be an integer.")
    if index < 0 or index >= len(tasks):
        raise IndexError("Task index out of range.")

    task = tasks[index]
    task["completed"] = True
    return task


def view_pending_tasks():
    return [task for task in tasks if not task["completed"]]


def calculate_progress():
    if not tasks:
        return 0.0
    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100

__all__ = ["add_task", "mark_task_as_complete", "view_pending_tasks", "calculate_progress", "tasks"]
