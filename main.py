# Import functions from task_manager.task_utils package
# main.py

from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
)

tasks = []  # Global list to store tasks


def main():
    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. Track Progress")
        print("5. Exit")

        choice = input("Enter your choice:(1-5) ")

# choice 1
        if choice == "1":
            try:
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                due_date = input("Enter due date (YYYY-MM-DD): ")

                add_task(tasks, title, description, due_date)
            except ValueError as e:
                print(e)


# choice 2
        elif choice == "2":
            try:
                index = int(input("Enter task index: ")) 
                mark_task_as_complete(tasks, index)
            except ValueError:
                print("Please enter a valid task index.")


# choice 3
        elif choice == "3":
            # view_pending_tasks prints pending tasks
            pending = view_pending_tasks(tasks)

            if len(pending) == 0:
                print("No pending tasks found.")
            else:
                for i, task in enumerate(pending):
                    print(
                        f"{i}. {task['title']} - Due: {task['due_date']} - Description: {task['description']}"
                    )


# choice 4
        elif choice == "4":
            progress = calculate_progress(tasks)
            print(f"Progress: {progress:.2f}%")


# choice 5
        elif choice == "5":
            print("Exiting Task Program...")
            break

        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()
