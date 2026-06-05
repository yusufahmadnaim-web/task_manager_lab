# task_utils.py

from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []

def add_task(title, description, due_date):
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
        print("Task marked as complete.")
        return "Task marked as complete."
    else:
        return "Invalid task index."



def view_pending_tasks():
    """
    View all pending tasks.
    """

    pending_tasks = []

    for task in tasks:

        if task["completed"] is False:

            pending_tasks.append(task)

    return pending_tasks


def calculate_progress():
    """
    Calculate and display task progress.
    """

    if len(tasks) == 0:
        return 0

    completed = 0

    for task in tasks:

        if task["completed"] is True:
            completed += 1

    progress = (completed / len(tasks)) * 100

    return progress