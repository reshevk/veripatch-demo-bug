def format_username(first_name: str, last_name: str) -> str:
    """Create a clean lowercase handle like 'reshav.kumar'."""
    # BUG: Crashes with AttributeError if first_name or last_name is None,
    # and forgets to strip leading/trailing spaces
    clean_first = first_name.lower()
    clean_last = last_name.lower()
    return f"{clean_first}.{clean_last}"
