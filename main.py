from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks


def safe_input(prompt):
    try:
        return input(prompt)
    except EOFError:
        return None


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
        due = task["due_date"] if task["due_date"] else "No due date"
        print(f"{index}: {task['title']} - due {due} [{status}]")


def prompt_new_task():
    title_input = safe_input("Enter task title: ")
    if title_input is None:
        raise EOFError
    title = title_input.strip()

    description_input = safe_input("Enter task description: ")
    if description_input is None:
        raise EOFError
    description = description_input.strip() or None

    due_date_input = safe_input("Enter due date (YYYY-MM-DD) [optional]: ")
    if due_date_input is None:
        raise EOFError
    due_date = due_date_input.strip() or None

    add_task(title, description, due_date)
    print("Task added successfully!")


def prompt_complete_task():
    if not tasks:
        print("No tasks to mark as complete.")
        return
    display_all_tasks()
    index_input = safe_input("Enter the task index to mark as complete: ")
    if index_input is None:
        raise EOFError

    try:
        index = int(index_input.strip())
        mark_task_as_complete(index)
    except ValueError:
        print("Please enter a valid integer index.")
        return
    except IndexError as error:
        print(error)
        return

    print("Task marked as complete!")


def main():
    while True:
        print_menu()
        choice_input = safe_input("Enter your choice (1-5): ")
        if choice_input is None:
            print("Exiting the program...")
            break
        choice = choice_input.strip()

        if choice == "1":
            try:
                prompt_new_task()
            except EOFError:
                print("Exiting the program...")
                break
            except Exception as error:
                print(f"Error: {error}")
        elif choice == "2":
            try:
                prompt_complete_task()
            except EOFError:
                print("Exiting the program...")
                break
        elif choice == "3":
            pending = view_pending_tasks()
            if not pending:
                print("No pending tasks.")
            else:
                print("\nPending tasks:")
                for index, task in enumerate(pending):
                    due = task["due_date"] if task["due_date"] is not None else "No due date"
                    print(f"{index}: {task['title']} - due {due}")
        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress:.2f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
1
