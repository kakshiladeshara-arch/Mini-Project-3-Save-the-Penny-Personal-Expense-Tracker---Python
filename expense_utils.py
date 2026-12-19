"""Helper functions for Save the Penny expense tracker."""
from datetime import date

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")


def validate_amount(value):
    """Convert an amount to float and ensure it is greater than zero."""
    try:
        amount = float(value)
    except (TypeError, ValueError):
        raise ValueError("Please enter a valid number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount


def validate_category(category):
    """Return the standard category spelling or raise an error."""
    for item in CATEGORIES:
        if item.casefold() == category.strip().casefold():
            return item
    raise ValueError("Invalid category. Choose Food, Travel, Study, Fun or Other.")


def today_string():
    return date.today().isoformat()
