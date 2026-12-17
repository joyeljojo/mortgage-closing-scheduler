# Small helper tools used across the project.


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