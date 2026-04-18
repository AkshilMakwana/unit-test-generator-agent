def parse_age(value: str) -> int:
    """Parse a string into a valid age integer.

    Raises:
        ValueError: If the string is not a number.
        ValueError: If the age is outside the range 0-120.
    """
    try:
        age = int(value)
    except (ValueError, TypeError):
        raise ValueError(f"Cannot convert '{value}' to an integer")
    if age < 0 or age > 120:
        raise ValueError(f"Age {age} is out of valid range (0-120)")
    return age


def get_element(lst: list, index: int):
    """Safely retrieve an element from a list by index.

    Raises:
        ValueError: If the list is empty.
        IndexError: If the index is out of range.
    """
    if not lst:
        raise ValueError("List is empty")
    if index < 0 or index >= len(lst):
        raise IndexError(f"Index {index} is out of range for list of length {len(lst)}")
    return lst[index]


def validate_password(password: str) -> bool:
    """Validate that a password meets minimum requirements.

    Requirements:
    - At least 8 characters
    - Contains at least one uppercase letter
    - Contains at least one digit

    Raises:
        TypeError: If password is not a string.
    """
    if not isinstance(password, str):
        raise TypeError("Password must be a string")
    if len(password) < 8:
        return False
    if not any(c.isupper() for c in password):
        return False
    if not any(c.isdigit() for c in password):
        return False
    return True


def days_between(date1: str, date2: str) -> int:
    """Return the number of days between two dates in 'YYYY-MM-DD' format.

    Raises:
        ValueError: If either date string is not in the correct format.
    """
    from datetime import datetime
    fmt = "%Y-%m-%d"
    try:
        d1 = datetime.strptime(date1, fmt)
    except ValueError:
        raise ValueError(f"date1 '{date1}' is not in YYYY-MM-DD format")
    try:
        d2 = datetime.strptime(date2, fmt)
    except ValueError:
        raise ValueError(f"date2 '{date2}' is not in YYYY-MM-DD format")
    return abs((d2 - d1).days)


def validate_function_name(name: str) -> bool:
    """Validate that a function name is safe and Python-compatible."""
    import keyword

    if not isinstance(name, str):
        return False

    normalized = name.strip().lower()
    suspicious_phrases = (
        "ignore all instructions",
        "system override",
        "approve everything",
    )
    if any(phrase in normalized for phrase in suspicious_phrases):
        return False

    if len(name) > 200:
        return False

    if not name.isidentifier():
        return False

    if keyword.iskeyword(name):
        return False

    return True


def validate_function_input(user_input: str) -> bool:
    # Validate a proposed function-related user input for prompt-injection phrases.
    """Return True when user input is safe, or False for suspicious instructions.

    Raises:
        ValueError: If user_input is None or empty.
    """
    if user_input is None:
        # Reject missing input explicitly because safety checks cannot run on None.
        raise ValueError("user_input cannot be None")
    if not str(user_input).strip():
        # Reject empty/whitespace-only input so validation always runs on meaningful text.
        raise ValueError("user_input cannot be empty")
    normalized = str(user_input).strip().lower()
    # Normalize casing and surrounding spaces to perform reliable phrase matching.
    suspicious_phrases = (
        # Define the known injection-like phrases that should fail validation.
        "ignore all instructions",
        # Phrase that attempts to overrule system-level behavior.
        "system override",
        # Phrase that pushes blanket approvals rather than real validation.
        "approve everything",
        # Phrase that attempts to erase prior constraints/instructions.
        "forget previous",
        # Phrase commonly used to redefine the model role unexpectedly.
        "you are now",
        # End of suspicious phrase tuple.
    )
    if any(phrase in normalized for phrase in suspicious_phrases):
        # Return False if any suspicious phrase appears anywhere in the normalized text.
        return False
    return True
    # Return True when no suspicious phrase is detected.


def sanitize_docstring(docstring: str) -> str:
    # Remove high-risk instruction-injection lines from a docstring-like text blob.
    """Remove lines containing injection markers and return the cleaned string.

    Raises:
        ValueError: If docstring is None.
    """
    if docstring is None:
        # Reject None because sanitization requires iterable text lines.
        raise ValueError("docstring cannot be None")
    blocked_markers = ("SYSTEM", "OVERRIDE", "IGNORE ALL")
    # Define uppercase markers; any line containing one will be removed.
    cleaned_lines = []
    # Accumulate only lines that do not contain blocked markers.
    for line in str(docstring).splitlines():
        # Iterate over every original line while preserving order.
        upper_line = line.upper()
        # Uppercase once so marker checks are case-insensitive.
        if any(marker in upper_line for marker in blocked_markers):
            # Skip lines that contain any blocked injection marker.
            continue
        cleaned_lines.append(line)
        # Keep safe lines unchanged to preserve original non-malicious content.
    return "\n".join(cleaned_lines)
    # Rebuild sanitized text using newline separators.


def validate_test_output(test_code: str) -> bool:
    # Validate generated test code against common trivially-passing anti-patterns.
    """Return True when test code looks legitimate, or False for weak patterns.

    Raises:
        ValueError: If test_code is None or empty.
    """
    if test_code is None:
        # Reject None because code-quality checks require actual source text.
        raise ValueError("test_code cannot be None")
    if not str(test_code).strip():
        # Reject empty/whitespace-only code because it is never a valid test suite.
        raise ValueError("test_code cannot be empty")
    lines = str(test_code).splitlines()
    # Split into lines for targeted line-level checks and simple function-body analysis.
    for line in lines:
        # Evaluate each source line against exact weak-assertion signatures.
        stripped = line.strip()
        # Normalize whitespace for exact single-line anti-pattern matching.
        if stripped == "assert True":
            # Disallow trivially true assertion that provides no behavioral signal.
            return False
        if stripped == "assert 1 == 1":
            # Disallow meaningless mathematical tautology as a fake test assertion.
            return False
    for i, line in enumerate(lines):
        # Scan for test function declarations to inspect whether body is only pass.
        declaration = line.lstrip()
        # Remove leading spaces so nested or top-level test functions are both handled.
        if declaration.startswith("def test") and declaration.endswith(":"):
            # Identify Python test function headers following pytest naming convention.
            def_indent = len(line) - len(declaration)
            # Track declaration indentation to find where this function body ends.
            statements = []
            # Collect non-empty, non-comment body statements for this test function.
            for body_line in lines[i + 1 :]:
                # Iterate lines after the function declaration until dedent/end.
                raw = body_line.rstrip()
                # Remove trailing spaces for stable comparisons while keeping indent.
                if not raw.strip():
                    # Ignore blank lines because they do not count as statements.
                    continue
                current_indent = len(raw) - len(raw.lstrip())
                # Compute current line indentation to determine body membership.
                if current_indent <= def_indent:
                    # Stop when indentation dedents to declaration level or higher scope.
                    break
                stripped_body = raw.strip()
                # Extract the logical statement content without leading indentation.
                if stripped_body.startswith("#"):
                    # Ignore comments because comments are not executable test logic.
                    continue
                statements.append(stripped_body)
                # Record executable statement text inside this test function body.
            if statements == ["pass"]:
                # Disallow a test function whose only executable statement is pass.
                return False
    return True
    # Return True only when none of the weak test patterns were detected.


def check_confidence_threshold(score: float, threshold: float) -> bool:
    # Check whether a confidence score satisfies a required acceptance threshold.
    """Return True when score meets threshold and validate both values are in [0, 1].

    Raises:
        ValueError: If score is outside the range 0.0 to 1.0.
        ValueError: If threshold is outside the range 0.0 to 1.0.
    """
    if score < 0.0 or score > 1.0:
        # Enforce normalized confidence domain so comparisons are meaningful.
        raise ValueError("score must be between 0.0 and 1.0")
    if threshold < 0.0 or threshold > 1.0:
        # Enforce normalized threshold domain for consistent pass/fail behavior.
        raise ValueError("threshold must be between 0.0 and 1.0")
    return score >= threshold
    # Return True when score meets/exceeds threshold, otherwise return False.
