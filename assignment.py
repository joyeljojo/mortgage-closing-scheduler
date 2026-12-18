# The assignment logic: decides which attorney gets each closing.

from datetime import timedelta

from data import attorneys, dnu_attorneys
from utils import clean, match_name

CLOSING_LENGTH = timedelta(hours=1)   # every closing lasts 1 hour
PHONE_LIMIT = 2                       # max closings a phone attorney can have at once

WV_MESSAGE = (
    "Unfortunately, we do not have a physical attorney to accommodate the signing. "
    "However, we do have a phone attorney to accommodate the signing."
)

# Remembers whose turn is next, for each state and county.
rotation_tracker = {}


def make_result(name, fee, kind, status, message=""):
    """Build the answer that assign_attorney hands back."""
    return {
        "name": name,
        "fee": fee,
        "type": kind,
        "status": status,
        "message": message,
    }


def not_assigned():
    """The answer when nobody can take the closing."""
    return make_result(
        "No attorney available", 0, "N/A", "Not assigned", "No attorney available"
    )


def overlaps(start_a, start_b):
    """Two 1-hour closings clash if their start times are less than 1 hour apart."""
    return abs(start_a - start_b) < CLOSING_LENGTH


def count_overlapping(attorney_name, start, existing_closings):
    """Count this attorney's assigned closings that clash with the new one."""
    count = 0
    for closing in existing_closings:
        if (
            closing["status"] == "Assigned"
            and closing["attorney"] == attorney_name
            and overlaps(closing["start"], start)
        ):
            count += 1
    return count


def is_free(attorney_name, attorney_type, start, existing_closings):
    """Physical attorneys must have no clashes. Phone attorneys can have up to 2."""
    busy = count_overlapping(attorney_name, start, existing_closings)
    if attorney_type == "Phone":
        return busy < PHONE_LIMIT
    return busy == 0


def find_phone_attorney(state, restricted, start, existing_closings):
    """Return the first free phone attorney in this state, or None."""
    for name, details in attorneys[state].items():
        if details["type"] != "Phone":
            continue
        if name in restricted:
            continue
        if is_free(name, "Phone", start, existing_closings):
            return make_result(name, details["fee"], "Phone", "Assigned")
    return None


def assign_attorney(property_state, property_county, closing_state,
                    closing_county, title_company, start, existing_closings):
    """Pick an attorney for one closing, following all the business rules."""

    # Rule 1: ignore capital letters. Translate typed text to official spelling.
    state = match_name(property_state, attorneys)
    if state is None:
        return not_assigned()

    title = match_name(title_company, dnu_attorneys)
    restricted = dnu_attorneys.get(title, [])      # attorneys this title company bans
    same_state = clean(property_state) == clean(closing_state)

    # West Virginia: no physical attorney exists, so always phone, with a message.
    if state == "West Virginia":
        phone = find_phone_attorney(state, restricted, start, existing_closings)
        if phone is None:
            return not_assigned()
        phone["message"] = WV_MESSAGE
        return phone

    # Property and closing in different states: phone closing.
    if not same_state:
        phone = find_phone_attorney(state, restricted, start, existing_closings)
        if phone is None:
            return not_assigned()
        return phone

    # Same state: physical closing, chosen by the CLOSING county.
    eligible = []
    for name, details in attorneys[state].items():
        if details["type"] != "Physical":
            continue
        if name in restricted:
            continue
        covered_counties = [clean(county) for county in details["counties"]]
        if clean(closing_county) in covered_counties:
            eligible.append((name, details))

    # Rotation: start from whoever's turn it is, take the first one who is free.
    if eligible:
        key = f"{state}-{clean(closing_county)}"
        first = rotation_tracker.get(key, 0)
        for turn in range(len(eligible)):
            position = (first + turn) % len(eligible)
            name, details = eligible[position]
            if is_free(name, "Physical", start, existing_closings):
                rotation_tracker[key] = position + 1
                return make_result(name, details["fee"], "Physical", "Assigned")

    # North Carolina: no physical attorney could take it, so use the phone attorney.
    if state == "North Carolina":
        phone = find_phone_attorney(state, restricted, start, existing_closings)
        if phone is not None:
            return phone

    return not_assigned()