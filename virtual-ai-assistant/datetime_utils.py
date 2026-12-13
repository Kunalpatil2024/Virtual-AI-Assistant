"""Utilities for displaying the computer's local date and time."""

from datetime import datetime


def get_current_date():
    """Return today's local date in a readable format."""
    return datetime.now().strftime("%A, %B %d, %Y")


def get_current_time():
    """Return the current local time in a readable 12-hour format."""
    return datetime.now().strftime("%I:%M:%S %p")


def display_date():
    """Print today's local date."""
    print("Today's date is {}.".format(get_current_date()))


def display_time():
    """Print the current local time."""
    print("The current time is {}.".format(get_current_time()))
