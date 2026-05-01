import os  # Import os for environment variable access when configuring Anthropic credentials.
import re  # Import re to parse generated test code with regex checks.

from pathlib import Path  # Import Path to normalize dataset paths and stems across analyzer/prompt flows.

from anthropic import Anthropic  # Import Anthropic client to call Claude API.

from analyzer import analyze_data_file  # Import tabular profiler output consumed by build_prompt (replaces analyze_function).
from prompt_builder import build_prompt  # Import prompt builder that serializes analyzer dictionaries for Claude.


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
    # Define a helper that reports data-quality edge themes common in pandas validation tests.

    found = []
    # Create a list for human-readable edge-case labels.

    lowered = generated_tests.lower()
    # Create a lowercase copy for case-insensitive keyword checks.

    if (
        "none" in lowered
        or "null" in lowered
        or ".isna()" in lowered
        or ".isnull()" in lowered
        or "isna(" in lowered
        or "isnull(" in lowered
    ):
        # Detect null/NA coverage without substring hits on unrelated tokens like pandas/name.

        found.append("null/NA handling")
        # Record broad missing-value edge coverage.

    if "[]" in generated_tests or "empty" in lowered or "duplicate" in lowered:
        # Detect empty structures or duplicate-row checks typical in dataframe QA tests.

        found.append("empty/duplicate awareness")
        # Record structural edge awareness.

    if re.search(r"(?<![\w.])-?0(\.0+)?(?![\w.])", generated_tests):
        # Detect zero-related values such as 0 or 0.0 inside assertions.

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


def generate_recommendation(file_path: str) -> dict:
    # Produce Claude-powered pytest suggestions for CSV/XLS validation suites instead of Python unit tests.

    resolved_path = str(Path(file_path).resolve())
    # Resolve filesystem location once so analyzer IO matches CLI-relative paths reliably.

    analysis = analyze_data_file(resolved_path)
    # Step 1: analyze tabular columns/statistics feeding deterministic portions of the Claude brief.

    prompt = build_prompt(analysis)
    # Step 2: translate analyzer dictionary into narrative instructions identical to agent.generate_tests upstream logic.

    dataset_stem = Path(file_path).stem
    # Remember basename stem because downstream approval_gate still keys saved tests off this legacy identifier field.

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
    # Step 3: ask Claude to generate pandas/pytest validations using the dataset-oriented prompt.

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
    # Identify dataframe QA edge themes inferred from textual cues instead of legacy None/empty-list patterns only.

    exceptions_tested = _collect_exceptions_tested(cleaned_generated)
    # Extract exception names covered by pytest.raises tests.

    data_basename = analysis["file_path"]
    # Read analyzer-provided basename so we check loader strings embed the identical literal filename token.

    import_is_correct = (
        "import pandas as pd" in cleaned_generated and data_basename in cleaned_generated
    )
    # Replace legacy module/function import checks with pandas import plus dataset filename references inside loaders.

    confidence_score = 0.5
    # Start confidence score at the required base value.

    if test_count > 10:
        # Add score when test volume indicates broader scenario coverage.

        confidence_score += 0.1
        # Increase by the requested amount for test_count > 10.

    if edge_cases_found:
        # Reward any detected dataframe QA edge themes rather than an obsolete fixed keyword checklist.

        confidence_score += 0.1
        # Increase when heuristic edge-case tagging finds at least one bucket.

    if "pytest.raises(" in cleaned_generated:
        # Add score when exception-focused tests are present.

        confidence_score += 0.1
        # Increase by the requested amount for pytest.raises coverage.

    if import_is_correct:
        # Add score when pandas import plus workbook basename appear inside generated tests.

        confidence_score += 0.1
        # Increase by the requested amount for loader/import correctness.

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
        f"Generated {test_count} tests; edge themes: "
        f"{', '.join(edge_cases_found) if edge_cases_found else 'none'}; "
        f"exceptions tested: {', '.join(exceptions_tested) if exceptions_tested else 'none'}."
    )
    # Summarize dataframe QA coverage signals feeding the categorical recommendation tier.

    return {
        "function_name": dataset_stem,
        # Preserve legacy dictionary key consumed by approval_gate when naming test_{stem}.py outputs after humans approve.
        "file_path": file_path,
        "generated_tests": cleaned_generated,
        "test_count": test_count,
        "confidence_score": round(confidence_score, 2),
        "edge_cases_found": edge_cases_found,
        "exceptions_tested": exceptions_tested,
        "recommendation": recommendation,
        "reasoning": reasoning,
    }
    # Step 4: return structured recommendation metadata identical to former schema aside from semantic shifts above.


if __name__ == "__main__":
    # Run this block only when recommender.py is executed directly.

    try:
        # Wrap local test run to handle missing API key or API failures gracefully.

        recommendation = generate_recommendation("sample_sales.csv")
        # Smoke-test recommender against bundled CSV aligned with analyzer/prompt_builder fixtures.

        print(recommendation)
        # Print the full recommendation dictionary for human review.

    except Exception as exc:
        # Catch runtime exceptions so script still provides actionable feedback.

        print(f"Error: {exc}")
        # Print encountered error details to aid debugging.

