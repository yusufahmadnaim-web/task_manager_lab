# task_utils.py

from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []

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
    return"Task added successfully"


def mark_task_as_complete(index):
    """
    Mark task as complete.
    """
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print(f"Task '{tasks[index]['title']}' marked as complete.")
        return f"Task '{tasks[index]['title']}' marked as complete."
    else:
        print("Invalid task index.")
        return "Invalid task index."



def view_pending_tasks(tasks):
    """
    View all pending tasks.
    """

    pending_tasks = []

    for i, task in enumerate(tasks):

        if task["completed"] is False:

            pending_tasks.append(task)

            print(f"\nTask #{i}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")

    if len(pending_tasks) == 0:
        print("No pending tasks.")


def calculate_progress(tasks):
    """
    Calculate and display task progress.
    """

    if len(tasks) == 0:
        return 0

    completed_tasks = 0

    for task in tasks:

        if task["completed"] is True:
            completed_tasks += 1

    progress = (completed_tasks / len(tasks)) * 100

    return progress