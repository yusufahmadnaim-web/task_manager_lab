# validation.py

from datetime import datetime


def validate_task_title(title):
    """
    Validate task title.
    """

    if len(title.strip()) == 0:
        raise ValueError(" Task title cannot be empty.")
    return True




def validate_task_description(description):
    """
    Validate task description.
    """

    if len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")
    
    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters.")
    return True




def validate_due_date(due_date):
    """
    Validate due date format (YYYY-MM-DD).
    """
    if len(due_date.strip()) == 0:
        raise ValueError("Due date cannot be empty.")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True

    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")