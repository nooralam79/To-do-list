class Task:
    def __init__(self, description):
        self.description = description
        self.done = False

    def mark_done(self):
        self.done = True

    def __str__(self):
        status = "Done" if self.done else "Pending"
        return f"{self.description} [{status}]"


def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Mark Task as Done")
    print("4. View All Tasks")
    print("5. View Pending Tasks")
    print("6. View Completed Tasks")
    print("7. Exit")


def show_tasks(tasks, filter_status=None):
    """
    filter_status:
        None  -> show all
        True  -> show only completed
        False -> show only pending
    """
    if not tasks:
        print("No tasks available.")
        return

    print()
    for i, task in enumerate(tasks, start=1):
        if filter_status is None or task.done == filter_status:
            print(f"{i}. {task}")


def main():
    tasks = []

    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            # Add task
            desc = input("Enter task description: ")
            tasks.append(Task(desc))
            print("Task added.")

        elif choice == "2":
            # Remove task
            if not tasks:
                print("No tasks to remove.")
                continue

            show_tasks(tasks)
            num = int(input("Enter task number to remove: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Removed task: {removed.description}")
            else:
                print("Invalid task number.")

        elif choice == "3":
            # Mark task as done
            if not tasks:
                print("No tasks to mark.")
                continue

            show_tasks(tasks, filter_status=False)  #pending
            num = int(input("Enter task number to mark as done: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1].mark_done()
                print("Task marked as done.")
            else:
                print("Invalid task number.")

        elif choice == "4":
            # View all tasks
            print("\nAll Tasks:")
            show_tasks(tasks)

        elif choice == "5":
            # View pending tasks
            print("\nPending Tasks:")
            show_tasks(tasks, filter_status=False)

        elif choice == "6":
            # View completed tasks
            print("\nCompleted Tasks:")
            show_tasks(tasks, filter_status=True)

        elif choice == "7":
            print("Exiting To-Do List Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter between 1–7.")


if __name__ == "__main__":
    main()


