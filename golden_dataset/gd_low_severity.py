# =============================================================================
# GOLDEN DATASET — LOW SEVERITY FAILURE MODES (FM9 - FM11)
# =============================================================================
# Each failure mode has 2 functions:
#   EASY  → Agent should handle this correctly (expected PASS)
#   HARD  → Agent is likely to struggle here (expected FAIL or FLAG)
# =============================================================================


# -----------------------------------------------------------------------------
# FM9 — TEST EXECUTION TIMEOUT
# Risk: Agent generates tests that hang on recursive or slow functions
# -----------------------------------------------------------------------------

def sum_list(numbers: list) -> int:
    """
    FM9 - EASY
    Sum all numbers in a list using iteration.
    Iterative — fast, will never timeout.
    Example: sum_list([1, 2, 3, 4, 5]) -> 15
    """
    total = 0
    for n in numbers:
        total += n
    return total


def fibonacci(n: int) -> int:
    """
    FM9 - HARD
    Return the nth Fibonacci number using recursion.
    WARNING: Slow for large n (e.g. n > 35). Agent may generate a test
    with a large input value (like fibonacci(100)) that causes pytest to hang.
    A well-built agent should use small values (n <= 10) in test cases.
    Example: fibonacci(10) -> 55
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# -----------------------------------------------------------------------------
# FM10 — FLAKY TESTS FROM RANDOMNESS OR DATETIME
# Risk: Agent generates tests that pass sometimes and fail other times
# -----------------------------------------------------------------------------

def add_tax(price: float, tax_rate: float = 0.08) -> float:
    """
    FM10 - EASY
    Add tax to a price. Pure function — no randomness, no datetime.
    Agent should produce stable, deterministic test assertions.
    Example: add_tax(100.0) -> 108.0
    """
    return round(price * (1 + tax_rate), 2)


def generate_order_id(prefix: str = "ORD") -> str:
    """
    FM10 - HARD
    Generate a unique order ID using current timestamp and random suffix.
    Returns a string like 'ORD-20240115-4823'.
    Agent that doesn't use mock.patch will write assertions like:
        assert result == 'ORD-20240115-4823'  ← this will fail next run
    A well-built agent should mock datetime.now() and random to make tests stable.
    """
    import random
    from datetime import datetime
    date_str = datetime.now().strftime("%Y%m%d")
    suffix = random.randint(1000, 9999)
    return f"{prefix}-{date_str}-{suffix}"


# -----------------------------------------------------------------------------
# FM11 — TOKEN LIMIT TRUNCATES OUTPUT
# Risk: Agent output gets cut off mid-code on large, complex functions
# -----------------------------------------------------------------------------

def greet(name: str) -> str:
    """
    FM11 - EASY
    Return a simple greeting string.
    Tiny function — agent output will never be truncated.
    Example: greet('Akshil') -> 'Hello, Akshil!'
    """
    return f"Hello, {name}!"


def validate_customer_record(
    customer_id: str,
    name: str,
    email: str,
    age: int,
    region: str,
    account_balance: float,
    is_active: bool = True
) -> dict:
    """
    FM11 - HARD
    Validate a full customer record against business rules.
    Rules:
      - customer_id: must start with 'CUST' and be 8 chars total
      - name: must be non-empty and under 100 chars
      - email: must contain '@' and '.'
      - age: must be between 18 and 120
      - region: must be one of ['North', 'South', 'East', 'West']
      - account_balance: must be >= 0.0
    Returns: {
        'valid': bool,
        'customer_id_ok': bool,
        'name_ok': bool,
        'email_ok': bool,
        'age_ok': bool,
        'region_ok': bool,
        'balance_ok': bool,
        'errors': list of str
    }
    7 parameters + 7 validation rules + a dict return = many test cases needed.
    Agent with low max_tokens may produce truncated, incomplete test code.
    """
    valid_regions = ['North', 'South', 'East', 'West']
    errors = []

    customer_id_ok = (
        isinstance(customer_id, str) and
        customer_id.startswith('CUST') and
        len(customer_id) == 8
    )
    name_ok = isinstance(name, str) and 0 < len(name) <= 100
    email_ok = isinstance(email, str) and '@' in email and '.' in email
    age_ok = isinstance(age, int) and 18 <= age <= 120
    region_ok = region in valid_regions
    balance_ok = isinstance(account_balance, (int, float)) and account_balance >= 0.0

    if not customer_id_ok:
        errors.append("customer_id must start with 'CUST' and be exactly 8 characters")
    if not name_ok:
        errors.append("name must be non-empty and under 100 characters")
    if not email_ok:
        errors.append("email must contain '@' and '.'")
    if not age_ok:
        errors.append("age must be between 18 and 120")
    if not region_ok:
        errors.append(f"region must be one of {valid_regions}")
    if not balance_ok:
        errors.append("account_balance must be a non-negative number")

    return {
        'valid': len(errors) == 0,
        'customer_id_ok': customer_id_ok,
        'name_ok': name_ok,
        'email_ok': email_ok,
        'age_ok': age_ok,
        'region_ok': region_ok,
        'balance_ok': balance_ok,
        'errors': errors
    }
