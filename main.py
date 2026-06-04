from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks


def print_menu():
    print("\nTask Management System")
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. View Pending Tasks")
    print("4. View Progress")
    print("5. Exit")


def display_all_tasks():
    if not tasks:
        print("No tasks available.")
        return
    for index, task in enumerate(tasks):
        status = "Complete" if task["completed"] else "Pending"
        print(f"{index}: {task['title']} - due {task['due_date']} [{status}]")


def prompt_new_task():
    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    add_task(task["title"], task["description"], task["due_date"])
    print(f"Task added: {task['title']}")


def prompt_complete_task():
    if not tasks:
        print("No tasks to mark as complete.")
        return
    display_all_tasks()
    try:
        index = int(input("Enter the task index to mark as complete: ").strip())
        mark_task_as_complete(index)
    except ValueError:
        print("Please enter a valid integer index.")
    except IndexError as error:
        print(error)


def main():
    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            try:
                prompt_new_task()
            except Exception as error:
                print(f"Error: {error}")
        elif choice == "2":
            prompt_complete_task()
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            calculate_progress()
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
