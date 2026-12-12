def split_bill(total_amount: float, people: int) -> float:
    """Split a restaurant bill equally among people."""
    # BUG: Crashes with ZeroDivisionError when people <= 0,
    # and does not round to 2 decimal places
    return total_amount / people
