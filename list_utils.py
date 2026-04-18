def safe_average(numbers: list) -> float:
    """Return the average of a list of numbers.

    Raises:
        ValueError: If the list is empty.
        TypeError: If any element is not a number.
    """
    if not numbers:
        raise ValueError("List cannot be empty")
    for n in numbers:
        if not isinstance(n, (int, float)):
            raise TypeError(f"All elements must be numbers, got {type(n)}")
    return sum(numbers) / len(numbers)


def remove_duplicates(items: list) -> list:
    """Return a new list with duplicates removed, preserving order."""
    return list(dict.fromkeys(items))


def flatten(nested: list) -> list:
    """Flatten a nested list into a single list.

    Example:
        flatten([1, [2, 3], [4, [5]]]) -> [1, 2, 3, 4, 5]
    """
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def top_n(items: list, n: int) -> list:
    """Return the top N largest values from a list.

    Raises:
        ValueError: If n is less than 1.
        ValueError: If the list is empty.
    """
    if not items:
        raise ValueError("List cannot be empty")
    if n < 1:
        raise ValueError("n must be at least 1")
    return sorted(items, reverse=True)[:n]


def count_occurrences(items: list) -> dict:
    """Return a dictionary of each item and how many times it appears."""
    result = {}
    for item in items:
        result[item] = result.get(item, 0) + 1
    return result
