# datetime_utils.py
from datetime import datetime

def get_current_date():
    """
    Returns the current date formatted as a human-readable string.
    Example output: Today's date is August 13, 2026.
    """
    now = datetime.now()
    # %B provides full month name, %d is the day, %Y is the full year
    return now.strftime("Today's date is %B %d, %Y.")

def get_current_time():
    """
    Returns the current system time formatted as a string.
    Example output: It's currently 08:40 AM.
    """
    now = datetime.now()
    # %I is the 12-hour clock, %M is minutes, %p is AM/PM
    return now.strftime("It's currently %I:%M %p.")