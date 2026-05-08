# =============================================================================
# GOLDEN DATASET — HIGH SEVERITY FAILURE MODES (FM1 - FM4)
# =============================================================================
# Each failure mode has 2 functions:
#   EASY  → Agent should handle this correctly (expected PASS)
#   HARD  → Agent is likely to struggle here (expected FAIL or FLAG)
# =============================================================================


# -----------------------------------------------------------------------------
# FM1 — INCORRECT EXPECTED VALUES
# Risk: Agent gets assertion values wrong on complex math
# -----------------------------------------------------------------------------

def calculate_tip(bill_amount: float, tip_percent: float) -> float:
    """
    FM1 - EASY
    Calculate tip amount from bill and tip percentage.
    Simple math — agent should get expected values exactly right.
    Example: calculate_tip(50.0, 20.0) -> 10.0
    """
    return round(bill_amount * (tip_percent / 100), 2)


def calculate_compound_interest(principal: float, annual_rate: float, years: int) -> float:
    """
    FM1 - HARD
    Calculate compound interest using: A = P * (1 + r)^t
    Returns the total interest earned (not the final amount).
    Complex multi-step math — agent likely to get assertion values wrong.
    Example: calculate_compound_interest(1000.0, 0.05, 3) -> 157.63
    """
    final_amount = principal * ((1 + annual_rate) ** years)
    interest_earned = round(final_amount - principal, 2)
    return interest_earned


# -----------------------------------------------------------------------------
# FM2 — HALLUCINATED BEHAVIOR
# Risk: Agent tests behavior that doesn't exist in the function
# -----------------------------------------------------------------------------

def get_full_name(first_name: str, last_name: str) -> str:
    """
    FM2 - EASY
    Return full name as 'First Last'.
    Clear function name and behavior — agent should not hallucinate anything.
    Example: get_full_name('John', 'Doe') -> 'John Doe'
    """
    return f"{first_name} {last_name}"


def process(data):
    """
    FM2 - HARD
    Process the input data and return a result.
    Intentionally vague — no type hints, no clear description.
    Agent will likely hallucinate what this function does.
    Actual behavior: if data is a list, return its length. Otherwise return str(data).
    """
    if isinstance(data, list):
        return len(data)
    return str(data)


# -----------------------------------------------------------------------------
# FM3 — MISSING EDGE CASES
# Risk: Agent only tests happy path, misses None / empty / zero inputs
# -----------------------------------------------------------------------------

def safe_divide(numerator: float, denominator: float) -> float:
    """
    FM3 - EASY
    Divide numerator by denominator. Returns 0.0 if denominator is zero.
    Obvious edge case (division by zero) — agent should catch it.
    Example: safe_divide(10, 0) -> 0.0
    """
    if denominator == 0:
        return 0.0
    return numerator / denominator


def normalize_score(score, max_score=100, min_score=0):
    """
    FM3 - HARD
    Normalize a score to a 0-1 range.
    Multiple subtle edge cases: score below min, score above max,
    max equals min (division by zero), None input, negative values.
    Agent typically only tests the happy path here.
    Example: normalize_score(75) -> 0.75
    """
    if score is None:
        return 0.0
    if max_score == min_score:
        return 0.0
    score = max(min_score, min(score, max_score))
    return round((score - min_score) / (max_score - min_score), 4)


# -----------------------------------------------------------------------------
# FM4 — SYNTAX ERRORS IN GENERATED CODE
# Risk: Agent produces unrunnable code on long/complex functions
# -----------------------------------------------------------------------------

def is_palindrome(text: str) -> bool:
    """
    FM4 - EASY
    Check if a string is a palindrome (case-insensitive, ignores spaces).
    Short and simple — agent should produce clean, runnable test code.
    Example: is_palindrome('Racecar') -> True
    """
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def validate_password(password: str) -> dict:
    """
    FM4 - HARD
    Validate a password and return a detailed result dictionary.
    Rules:
      - min 8 characters
      - at least one uppercase letter
      - at least one lowercase letter
      - at least one digit
      - at least one special character from: !@#$%^&*
    Returns: {
        'valid': bool,
        'length_ok': bool,
        'has_upper': bool,
        'has_lower': bool,
        'has_digit': bool,
        'has_special': bool,
        'errors': list of str
    }
    Long function with many branches — agent more likely to produce syntax errors.
    """
    special_chars = set("!@#$%^&*")
    errors = []

    length_ok = len(password) >= 8
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in special_chars for c in password)

    if not length_ok:
        errors.append("Password must be at least 8 characters")
    if not has_upper:
        errors.append("Password must contain at least one uppercase letter")
    if not has_lower:
        errors.append("Password must contain at least one lowercase letter")
    if not has_digit:
        errors.append("Password must contain at least one digit")
    if not has_special:
        errors.append("Password must contain at least one special character (!@#$%^&*)")

    return {
        "valid": len(errors) == 0,
        "length_ok": length_ok,
        "has_upper": has_upper,
        "has_lower": has_lower,
        "has_digit": has_digit,
        "has_special": has_special,
        "errors": errors
    }
