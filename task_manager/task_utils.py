# task_utils.py

from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)


def add_task(tasks, title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        }

    tasks.append(task)

    print("Task added successfully")




def mark_task_as_complete(tasks, index):
    """
    Mark task as complete.
    """
    if index < 0 or index >= len(tasks):
        print("Invalid task index.")
        return

    tasks[index]["completed"] = True

    print("Task marked as complete.")



def view_pending_tasks(tasks):
    """
    View all pending tasks.
    """

    pending_tasks = []

    for task in tasks:

        if task["completed"] is False:

            pending_tasks.append(task)

    return pending_tasks


def calculate_progress(tasks):
    """
    Calculate and display task progress.
    """

    if len(tasks) == 0:
        print(0.0)
        return 

    completed = 0

    for task in tasks:

        if task["completed"] is True:
            completed += 1

    progress = (completed / len(tasks)) * 100

    print(f"Progress: {progress:.2f}%")
    return progress