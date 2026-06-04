try:
    from task_manager.task_utils import *  # type: ignore[import]
except ImportError as error:
    raise ImportError("Could not import task_manager.task_utils. Ensure the package is installed and available on sys.path.") from error

tasks = []


def add_task(title: str, due_date: str = None):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title must be a non-empty string.")
    if due_date is not None and not isinstance(due_date, str):
        raise ValueError("Due date must be a string if provided.")

    task = {
        "title": title.strip(),
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    return task


def mark_task_as_complete(title: str):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title must be a non-empty string.")

    normalized_title = title.strip()
    for task in tasks:
        if task["title"] == normalized_title:
            task["completed"] = True
            return task

    raise ValueError(f"Task with title '{normalized_title}' not found.")


def view_pending_tasks():
    return [task for task in tasks if not task["completed"]]


def calculate_progress():
    if not tasks:
        return 0.0
    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100

__all__ = ["add_task", "mark_task_as_complete", "view_pending_tasks", "calculate_progress", "tasks"]
