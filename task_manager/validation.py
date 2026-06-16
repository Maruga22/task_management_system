import datetime

__all__ = ["validate_task_title", "validate_task_description", "validate_due_date"]


def _validate_string_field(value, field_name, max_length, allow_empty=False):
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string.")

    value = value.strip()
    if not value and not allow_empty:
        raise ValueError(f"{field_name} cannot be empty.")

    if len(value) > max_length:
        raise ValueError(f"{field_name} cannot exceed {max_length} characters.")

    return value


def validate_task_title(title):
    """Validate a task title."""
    return _validate_string_field(title, "Title", 100)


def validate_task_description(description):
    """Validate a task description."""
    if description is None:
        return ""
    return _validate_string_field(description, "Description", 1000, allow_empty=True)


def validate_due_date(due_date):
    """Validate a due date in YYYY-MM-DD format."""
    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date must be a non-empty string in YYYY-MM-DD format.")

    due_date = due_date.strip()
    try:
        parsed = datetime.datetime.strptime(due_date, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")

    if parsed < datetime.date.today():
        raise ValueError("Due date cannot be in the past.")

    return parsed.isoformat()
