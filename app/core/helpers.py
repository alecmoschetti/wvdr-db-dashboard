"""
A module for shared helper functions
"""

import datetime


def get_today_date():
    return datetime.date.today()


def validate_reg_date(reg_date: str) -> str | None:
    """
    Helper to validate that the passed registration date is not after today.
    Returns None on success, error message string on failure.
    """
    if datetime.date.strptime(reg_date, "%Y-%m-%d") > get_today_date():
        return "Registration date cannot be after the current date."
    return None
