import os  # Import os for file-path handling and environment variable access.
import re  # Import re to parse generated test code with regex checks.

from anthropic import Anthropic  # Import Anthropic client to call Claude API.

from analyzer import analyze_function  # Import analyzer step to extract function metadata.
from prompt_builder import build_prompt  # Import prompt builder step to create Claude prompt.


def _extract_text_from_response(response) -> str:
    # Define a helper that converts Claude content blocks into one text string.
    collected = []
    # Create a list to store text blocks from Claude's response.
    for block in response.content:
        # Loop through every content block returned by the API.
        if getattr(block, "type", None) == "text":
            # Keep only blocks that are plain text.
            collected.append(block.text)
            # Append each text block into our list.
    return "".join(collected)
    # Join all text blocks into one output string.


def _strip_code_fence_lines(text: str) -> str:
    # Define a helper that removes markdown code-fence lines from generated output.
    lines = []
    # Create a list that will keep only non-fence lines.
    for line in text.splitlines():
        # Iterate through every line in the generated output.
        if line.strip().startswith("```"):
            # Skip any line that starts with markdown fence markers.
            continue
        # Continue loop without adding this fence line.
        lines.append(line)
        # Keep all normal lines in the final test code.
    return "\n".join(lines).strip() + "\n"
    # Return cleaned code with a trailing newline.


def _collect_edge_cases(generated_tests: str) -> list[str]:
    # Define a helper that reports which important edge-case categories appear in tests.
    found = []
    # Create a list for human-readable edge-case labels.
    lowered = generated_tests.lower()
    # Create a lowercase copy for case-insensitive keyword checks.

    if "none" in lowered:
        # Detect None input checks via textual presence.
        found.append("None input")
        # Record the None edge-case category.
    if "[]" in generated_tests or "empty" in lowered:
        # Detect empty list style edge-case checks.
        found.append("empty list")
        # Record the empty-list edge-case category.
    if re.search(r"(?<![\w.])-?0(\.0+)?(?![\w.])", generated_tests):
        # Detect zero-related values such as 0 or 0.0.
        found.append("zero")
        # Record the zero edge-case category.
    if "-" in generated_tests or "negative" in lowered:
        # Detect negative-number usage using minus signs or the word negative.
        found.append("negative numbers")
        # Record the negative-numbers edge-case category.

    return found
    # Return all detected edge-case categories.


def _collect_exceptions_tested(generated_tests: str) -> list[str]:
    # Define a helper that extracts exception names used inside pytest.raises calls.
    matches = re.findall(r"pytest\.raises\(\s*([A-Za-z_][A-Za-z0-9_\.]*)", generated_tests)
    # Find all exception class tokens passed as the first pytest.raises argument.
    exceptions = []
    # Create a list for unique exception names while preserving order.
    for item in matches:
        # Iterate through detected exception names.
        short_name = item.split(".")[-1]
        # Normalize fully-qualified names to the base class name.
        if short_name not in exceptions:
            # Keep only unique exception names.
            exceptions.append(short_name)
            # Append this unique exception to final list.
    return exceptions
    # Return extracted exceptions that are explicitly tested.


def generate_recommendation(file_path: str, function_name: str) -> dict:
    # Define the main function that produces a review recommendation dictionary.
    function_info = analyze_function(file_path, function_name)
    # Step 1: analyze the target function to gather source, args, return type, and docstring.

    module_name = os.path.splitext(os.path.basename(file_path))[0]
    # Derive module name from the source file path (for example, math_utils.py -> math_utils).
    function_info["module"] = module_name
    # Add module info so prompt generation can include the correct import instruction.

    prompt = build_prompt(function_info)
    # Step 2: build the Claude prompt from analyzed function metadata.

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    # Read the API key from environment variables as required.
    if not api_key:
        # Validate the API key before making a network call.
        raise ValueError("ANTHROPIC_API_KEY is not set")
        # Stop immediately with a clear message if key is missing.

    client = Anthropic(api_key=api_key)
    # Create an Anthropic client configured with the user's API key.

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}],
    )
    # Step 3: ask Claude to generate tests using the built prompt.

    raw_generated = _extract_text_from_response(response)
    # Convert Claude response blocks into one raw output string.
    has_markdown_fences = any(
        line.strip().startswith("```") for line in raw_generated.splitlines()
    )
    # Detect whether Claude included markdown code fences in its raw output.
    cleaned_generated = _strip_code_fence_lines(raw_generated)
    # Remove markdown fences so returned test code is clean and runnable.

    test_count = len(re.findall(r"^\s*def\s+test_[A-Za-z0-9_]*\s*\(", cleaned_generated, re.MULTILINE))
    # Count discovered pytest test functions using "def test_*" pattern.
    edge_cases_found = _collect_edge_cases(cleaned_generated)
    # Identify which required edge-case categories appear in generated tests.
    exceptions_tested = _collect_exceptions_tested(cleaned_generated)
    # Extract exception names covered by pytest.raises tests.

    expected_import = f"from {module_name} import {function_name}"
    # Build the exact import statement we expect to see in generated test code.
    import_is_correct = expected_import in cleaned_generated
    # Check whether the generated tests include the exact expected import statement.

    confidence_score = 0.5
    # Start confidence score at the required base value.
    if test_count > 10:
        # Add score when test volume indicates broader scenario coverage.
        confidence_score += 0.1
        # Increase by the requested amount for test_count > 10.
    if any(item in edge_cases_found for item in ["None input", "empty list", "zero", "negative numbers"]):
        # Add score when at least one required edge-case category is present.
        confidence_score += 0.1
        # Increase by the requested amount for detected edge cases.
    if "pytest.raises(" in cleaned_generated:
        # Add score when exception-focused tests are present.
        confidence_score += 0.1
        # Increase by the requested amount for pytest.raises coverage.
    if import_is_correct:
        # Add score when generated import line matches expected module/function.
        confidence_score += 0.1
        # Increase by the requested amount for import correctness.
    if not has_markdown_fences:
        # Add score when raw model output contains no markdown fences.
        confidence_score += 0.1
        # Increase by the requested amount for no markdown fences.

    confidence_score = min(confidence_score, 1.0)
    # Clamp score to the required maximum of 1.0.

    if confidence_score >= 0.80:
        # Choose top recommendation tier for high-confidence output.
        recommendation = "APPROVE"
        # Set recommendation to APPROVE for score >= 0.80.
    elif confidence_score >= 0.60:
        # Choose middle recommendation tier for moderate-confidence output.
        recommendation = "REVIEW"
        # Set recommendation to REVIEW for score between 0.60 and 0.79.
    else:
        # Choose lowest recommendation tier for low-confidence output.
        recommendation = "REJECT"
        # Set recommendation to REJECT for score below 0.60.

    reasoning = (
        f"Generated {test_count} tests; edge cases found: "
        f"{', '.join(edge_cases_found) if edge_cases_found else 'none'}; "
        f"exceptions tested: {', '.join(exceptions_tested) if exceptions_tested else 'none'}."
    )
    # Build a concise reasoning string describing coverage signals behind recommendation.

    return {
        "function_name": function_name,
        "file_path": file_path,
        "generated_tests": cleaned_generated,
        "test_count": test_count,
        "confidence_score": round(confidence_score, 2),
        "edge_cases_found": edge_cases_found,
        "exceptions_tested": exceptions_tested,
        "recommendation": recommendation,
        "reasoning": reasoning,
    }
    # Step 4: return a structured recommendation dictionary without saving any file.


if __name__ == "__main__":
    # Run this block only when recommender.py is executed directly.
    try:
        # Wrap local test run to handle missing API key or API failures gracefully.
        recommendation = generate_recommendation("math_utils.py", "add")
        # Call recommender on math_utils.py and add as requested in the prompt.
        print(recommendation)
        # Print the full recommendation dictionary for human review.
    except Exception as exc:
        # Catch runtime exceptions so script still provides actionable feedback.
        print(f"Error: {exc}")
        # Print encountered error details to aid debugging.
