# Automated tests for the mortgage closing scheduler.
# Run them with:  python -m pytest

import pytest

from assignment import assign_attorney, rotation_tracker, WV_MESSAGE
from utils import parse_datetime, match_name


@pytest.fixture(autouse=True)
def reset_rotation():
    """Wipe the rotation notebook before every test so tests don't affect each other."""
    rotation_tracker.clear()


def book(closings, p_state="Georgia", p_county="Cobb", c_state="Georgia",
         c_county="Fulton", title="ABC Title", date="01-01-2027", time="10:00"):
    """Add one closing, the same way the menu does, and return the chef's answer."""
    start = parse_datetime(date, time)
    result = assign_attorney(p_state, p_county, c_state, c_county, title, start, closings)
    closings.append(
        {"attorney": result["name"], "start": start, "status": result["status"]}
    )
    return result


# ---------- Rotation ----------

def test_first_closing_goes_to_first_attorney():
    closings = []
    result = book(closings)
    assert result["name"] == "Scott Reid"
    assert result["type"] == "Physical"
    assert result["fee"] == 225


def test_rotation_moves_to_next_attorney():
    closings = []
    book(closings)
    result = book(closings)
    assert result["name"] == "Spencer Smith"


def test_rotation_uses_closing_county():
    # The bug in the original script: rotation used the PROPERTY county.
    # Here the property counties differ, but the closing county is the same.
    closings = []
    first = book(closings, p_county="Cobb")
    second = book(closings, p_county="Dekalb")
    assert first["name"] == "Scott Reid"
    assert second["name"] == "Spencer Smith"


# ---------- Availability and the 1-hour rule ----------

def test_both_busy_means_not_assigned():
    closings = []
    book(closings)
    book(closings)
    result = book(closings)
    assert result["status"] == "Not assigned"
    assert result["name"] == "No attorney available"


def test_different_time_frees_attorney():
    closings = []
    book(closings)
    book(closings)
    result = book(closings, time="14:00")
    assert result["name"] == "Scott Reid"


def test_half_hour_overlap_blocks():
    closings = []
    book(closings)
    book(closings)
    result = book(closings, time="10:30")
    assert result["status"] == "Not assigned"


def test_exactly_one_hour_apart_is_allowed():
    closings = []
    book(closings)
    book(closings)
    result = book(closings, time="11:00")
    assert result["status"] == "Assigned"
    assert result["name"] == "Scott Reid"


# ---------- Capital letters ----------

def test_capital_letters_ignored():
    closings = []
    result = book(closings, p_state="georgia", c_state="GEORGIA", c_county="fulton")
    assert result["name"] == "Scott Reid"


# ---------- DNU (Do Not Use) ----------

def test_dnu_attorney_skipped():
    closings = []
    result = book(closings, title="First American Title")
    assert result["name"] == "Spencer Smith"


def test_dnu_ignores_capital_letters():
    closings = []
    result = book(closings, title="first american title")
    assert result["name"] == "Spencer Smith"


# ---------- Phone closings ----------

def test_different_states_gets_phone_attorney():
    closings = []
    result = book(closings, c_state="South Carolina", c_county="Richland")
    assert result["name"] == "Romario Cruz"
    assert result["type"] == "Phone"
    assert result["message"] == ""     # the special message is for West Virginia only


def test_phone_attorney_limit():
    closings = []
    first = book(closings, c_state="South Carolina", c_county="Richland", time="09:00")
    second = book(closings, c_state="South Carolina", c_county="Richland", time="09:00")
    third = book(closings, c_state="South Carolina", c_county="Richland", time="09:00")
    assert first["name"] == "Romario Cruz"
    assert second["name"] == "Romario Cruz"
    assert third["status"] == "Not assigned"


# ---------- Special states ----------

def test_west_virginia_gets_phone_attorney_and_message():
    closings = []
    result = book(closings, p_state="west virginia", p_county="Kanawha",
                  c_state="west virginia", c_county="Kanawha")
    assert result["name"] == "Steve Smith"
    assert result["type"] == "Phone"
    assert result["message"] == WV_MESSAGE
    assert "do not have a physical attorney" in result["message"]


def test_unsupported_state_not_assigned():
    closings = []
    result = book(closings, p_state="Texas", p_county="Harris",
                  c_state="Texas", c_county="Harris")
    assert result["status"] == "Not assigned"


def test_north_carolina_phone_fallback():
    # No physical attorney covers Mecklenburg, so North Carolina falls back to phone.
    closings = []
    result = book(closings, p_state="North Carolina", p_county="Mecklenburg",
                  c_state="North Carolina", c_county="Mecklenburg")
    assert result["name"] == "Paul David"
    assert result["type"] == "Phone"


# ---------- Helper functions ----------

def test_parse_datetime_valid():
    start = parse_datetime("01-01-2027", "14:30")
    assert start is not None
    assert start.year == 2027
    assert start.hour == 14
    assert start.minute == 30


def test_parse_datetime_invalid():
    assert parse_datetime("banana", "10:00") is None
    assert parse_datetime("01-01-2027", "25:99") is None
    assert parse_datetime("", "") is None


def test_match_name_ignores_capitals():
    assert match_name("  gEoRgIa ", ["Georgia", "Massachusetts"]) == "Georgia"
    assert match_name("Texas", ["Georgia", "Massachusetts"]) is None