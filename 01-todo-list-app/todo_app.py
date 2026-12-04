import json
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load tasks from the JSON file, or return an empty list."""
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read tasks.json. Starting with an empty task list.")
        return []


def save_tasks(tasks):
    """Save all tasks to the JSON file."""
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    """Display all tasks with their completion status."""
    if not tasks:
        print("\nYour task list is empty.")
        return

    print("\n--- YOUR TASKS ---")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{index}. [{status}] {task['title']}")


def add_task(tasks):
    title = input("Enter a task: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return

    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added successfully!")


def mark_task_done(tasks):
    show_tasks(tasks)
    if not tasks:
        return

    try:
        task_number = int(input("Enter the task number to mark as done: "))
        if not 1 <= task_number <= len(tasks):
            raise ValueError
    except ValueError:
        print("Please enter a valid task number.")
        return

    tasks[task_number - 1]["done"] = True
    save_tasks(tasks)
    print("Task marked as done!")


def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return

    try:
        task_number = int(input("Enter the task number to delete: "))
        if not 1 <= task_number <= len(tasks):
            raise ValueError
    except ValueError:
        print("Please enter a valid task number.")
        return

    removed = tasks.pop(task_number - 1)
    save_tasks(tasks)
    print(f"Deleted: {removed['title']}")


def main():
    tasks = load_tasks()

    while True:
        print("\n====== PYTHON TO-DO LIST ======")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as done")
        print("4. Delete a task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye! Keep being productive.")
            break
        else:
            print("Invalid choice. Please choose 1-5.")


if __name__ == "__main__":
    main()
