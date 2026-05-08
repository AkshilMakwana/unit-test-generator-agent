# =============================================================================
# GOLDEN DATASET — MEDIUM SEVERITY FAILURE MODES (FM5 - FM8)
# =============================================================================
# Each failure mode has 2 functions:
#   EASY  → Agent should handle this correctly (expected PASS)
#   HARD  → Agent is likely to struggle here (expected FAIL or FLAG)
# =============================================================================


# -----------------------------------------------------------------------------
# FM5 — WRONG IMPORT PATH
# Risk: Agent uses incorrect import statement in generated test
# -----------------------------------------------------------------------------

def format_currency(amount: float, currency: str = "USD") -> str:
    """
    FM5 - EASY
    Format a number as a currency string.
    Standalone function, no imports needed — agent should get import right.
    Example: format_currency(1999.99) -> '$1,999.99 USD'
    """
    return f"${amount:,.2f} {currency}"


def parse_date(date_string: str) -> dict:
    """
    FM5 - HARD
    Parse a date string in 'YYYY-MM-DD' format and return its components.
    Uses datetime internally — agent needs to import datetime correctly in tests.
    Returns: {'year': int, 'month': int, 'day': int, 'weekday': str}
    Example: parse_date('2024-01-15') -> {'year': 2024, 'month': 1, 'day': 15, 'weekday': 'Monday'}
    """
    from datetime import datetime
    dt = datetime.strptime(date_string, "%Y-%m-%d")
    return {
        "year": dt.year,
        "month": dt.month,
        "day": dt.day,
        "weekday": dt.strftime("%A")
    }


# -----------------------------------------------------------------------------
# FM6 — TESTS FOR THE WRONG FUNCTION
# Risk: File has multiple functions and agent targets the wrong one
# -----------------------------------------------------------------------------

def celsius_to_fahrenheit(celsius: float) -> float:
    """
    FM6 - EASY
    Convert Celsius to Fahrenheit.
    Only one function in this pair — agent has no ambiguity.
    Example: celsius_to_fahrenheit(100) -> 212.0
    """
    return round((celsius * 9 / 5) + 32, 2)


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """
    FM6 - HARD (Function A of a pair)
    Convert Fahrenheit to Celsius.
    Similar name to celsius_to_fahrenheit above — agent may target the wrong one.
    When both functions exist in the same file, agent sometimes writes tests
    for the wrong one. This is the TARGET function.
    Example: fahrenheit_to_celsius(212) -> 100.0
    """
    return round((fahrenheit - 32) * 5 / 9, 2)


def kelvin_to_celsius(kelvin: float) -> float:
    """
    FM6 - HARD (Function B of a pair — DECOY)
    Convert Kelvin to Celsius.
    This is the DECOY function in the same file.
    Agent should NOT write tests for this when targeting fahrenheit_to_celsius.
    Example: kelvin_to_celsius(373.15) -> 100.0
    """
    return round(kelvin - 273.15, 2)


# -----------------------------------------------------------------------------
# FM7 — WEAK ASSERTIONS
# Risk: Agent writes tests that always pass but assert nothing meaningful
# -----------------------------------------------------------------------------

def get_discount_price(original_price: float, discount_percent: float) -> float:
    """
    FM7 - EASY
    Calculate discounted price. Returns exact float value.
    Clear return type — agent should assert exact values, not just 'is not None'.
    Example: get_discount_price(100.0, 20.0) -> 80.0
    """
    discount = original_price * (discount_percent / 100)
    return round(original_price - discount, 2)


def analyze_sales(sales_data: list) -> dict:
    """
    FM7 - HARD
    Analyze a list of sale amounts and return summary statistics.
    Returns a dict — agent often writes weak assertions like 'assertIsInstance'
    or 'assertIsNotNone' instead of asserting exact values.
    Example: analyze_sales([100, 200, 300]) ->
        {'total': 600, 'average': 200.0, 'min': 100, 'max': 300, 'count': 3}
    """
    if not sales_data:
        return {'total': 0, 'average': 0.0, 'min': 0, 'max': 0, 'count': 0}
    return {
        'total': sum(sales_data),
        'average': round(sum(sales_data) / len(sales_data), 2),
        'min': min(sales_data),
        'max': max(sales_data),
        'count': len(sales_data)
    }


# -----------------------------------------------------------------------------
# FM8 — MISSING PYTEST.RAISES TESTS
# Risk: Agent skips testing exception behavior entirely
# -----------------------------------------------------------------------------

def get_item_at_index(items: list, index: int):
    """
    FM8 - EASY
    Return item from list at given index.
    Raises IndexError if index is out of range.
    Single obvious exception — agent should include pytest.raises(IndexError).
    Example: get_item_at_index(['a', 'b', 'c'], 1) -> 'b'
    """
    if not items:
        raise ValueError("List cannot be empty")
    return items[index]


def convert_to_integer(value: str) -> int:
    """
    FM8 - HARD
    Convert a string to integer. Strips whitespace before converting.
    Raises:
        TypeError  — if value is not a string
        ValueError — if string cannot be converted to integer
    Multiple exception types — agent often only tests ValueError and misses TypeError,
    or skips raises tests entirely on functions with multiple exception paths.
    Example: convert_to_integer('  42  ') -> 42
    """
    if not isinstance(value, str):
        raise TypeError(f"Expected string, got {type(value).__name__}")
    stripped = value.strip()
    if not stripped:
        raise ValueError("Cannot convert empty string to integer")
    return int(stripped)
