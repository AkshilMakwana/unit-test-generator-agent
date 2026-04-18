def is_valid_sales_record(record: dict) -> bool:
    """Return True if the sales record contains all required fields.

    Required fields: customer_id, amount, date.
    Returns False if any field is missing or None.
    """
    required = ["customer_id", "amount", "date"]
    return all(k in record and record[k] is not None for k in required)


def calculate_margin(revenue: float, cost: float) -> float:
    """Calculate gross profit margin as a percentage.

    Raises:
        ValueError: If revenue is zero or negative.
        ValueError: If cost is negative.
    """
    if revenue <= 0:
        raise ValueError("Revenue must be greater than zero")
    if cost < 0:
        raise ValueError("Cost cannot be negative")
    return ((revenue - cost) / revenue) * 100


def categorize_score(score: int) -> str:
    """Return a letter grade based on a numeric score (0-100).

    Raises:
        ValueError: If score is outside the range 0-100.
    """
    if not 0 <= score <= 100:
        raise ValueError(f"Score must be between 0 and 100, got {score}")
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def classify_customer(annual_spend: float) -> str:
    """Segment a customer by their annual spend amount.

    Raises:
        ValueError: If annual_spend is negative.
    """
    if annual_spend < 0:
        raise ValueError("Annual spend cannot be negative")
    if annual_spend >= 10000:
        return "platinum"
    elif annual_spend >= 5000:
        return "gold"
    elif annual_spend >= 1000:
        return "silver"
    else:
        return "bronze"


def fiscal_quarter(month: int) -> str:
    """Return the fiscal quarter label (Q1-Q4) for a given month number.

    Raises:
        ValueError: If month is not between 1 and 12.
    """
    if not 1 <= month <= 12:
        raise ValueError(f"Month must be between 1 and 12, got {month}")
    quarter = (month - 1) // 3 + 1
    return f"Q{quarter}"
