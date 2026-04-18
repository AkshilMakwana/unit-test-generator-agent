def clean_name(name: str) -> str:
    """Strip whitespace and convert to title case.

    Raises:
        ValueError: If name is empty or only whitespace.
    """
    if not name or not name.strip():
        raise ValueError("Name cannot be empty")
    return name.strip().title()


def is_valid_email(email: str) -> bool:
    """Return True if the email contains '@' and a '.' after it."""
    if not email:
        return False
    at_pos = email.find("@")
    if at_pos < 1:
        return False
    domain = email[at_pos + 1:]
    return "." in domain and len(domain) > 2


def truncate(text: str, max_length: int) -> str:
    """Truncate text to max_length characters, appending '...' if cut.

    Raises:
        ValueError: If max_length is less than 1.
    """
    if max_length < 1:
        raise ValueError("max_length must be at least 1")
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


def count_words(sentence: str) -> int:
    """Return the number of words in a sentence."""
    if not sentence or not sentence.strip():
        return 0
    return len(sentence.strip().split())


def reverse_string(s: str) -> str:
    """Return the reversed version of a string."""
    return s[::-1]


def normalize_column_name(col: str) -> str:
    """Convert a column header like 'Total Sales $' to 'total_sales'.

    Strips special characters and replaces spaces with underscores.
    """
    import re
    col = col.lower().strip()
    col = re.sub(r"[^a-z0-9\s]", "", col)
    col = re.sub(r"\s+", "_", col)
    return col.strip("_")
