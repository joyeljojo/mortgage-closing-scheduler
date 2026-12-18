# Small helper tools used across the project.

from datetime import datetime


def clean(text):
    """Make text easy to compare: remove extra spaces and ignore capital letters."""
    return text.strip().lower()


def match_name(user_text, options):
    """
    Find which official name the user meant, ignoring capital letters.

    Example: match_name("georgia", ["Georgia", "Massachusetts"]) returns "Georgia".
    Returns None if nothing matches.
    """
    for option in options:
        if clean(option) == clean(user_text):
            return option
    return None


def parse_datetime(date_text, time_text):
    """
    Turn typed date and time into a real date-and-time value.

    Date format: DD-MM-YYYY (example 01-01-2027)
    Time format: HH:MM in 24-hour time (example 14:30)
    Returns None if the text isn't in that format.
    """
    try:
        return datetime.strptime(
            f"{date_text.strip()} {time_text.strip()}", "%d-%m-%Y %H:%M"
        )
    except ValueError:
        return None