def _confidence_label(score: float) -> str:
    # Define a helper that converts numeric confidence into a human-readable level.
    if score >= 0.80:
        # Treat scores at or above 0.80 as high confidence.
        return "HIGH"
        # Return HIGH label for top confidence range.
    if score >= 0.60:
        # Treat scores from 0.60 to 0.79 as medium confidence.
        return "MEDIUM"
        # Return MEDIUM label for mid confidence range.
    return "LOW"
    # Return LOW label for scores below 0.60.


def present_for_approval(recommendation: dict) -> dict:
    # Define the main function that shows recommendation details and asks for human input.
    function_name = recommendation.get("function_name", "unknown_function")
    # Read function name from recommendation dictionary with a safe fallback.
    file_path = recommendation.get("file_path", "unknown_file.py")
    # Read file path from recommendation dictionary with a safe fallback.
    generated_tests = recommendation.get("generated_tests", "")
    # Read generated test code text that may be saved after approval.
    test_count = recommendation.get("test_count", 0)
    # Read detected number of tests from the recommendation dictionary.
    confidence_score = float(recommendation.get("confidence_score", 0.0))
    # Read confidence score and convert to float for consistent formatting.
    decision = recommendation.get("recommendation", "REVIEW")
    # Read the agent's recommendation decision string.
    reasoning = recommendation.get("reasoning", "")
    # Read concise reasoning text that explains the recommendation.
    edge_cases = recommendation.get("edge_cases_found", [])
    # Read list of edge cases covered by generated tests.
    exceptions_tested = recommendation.get("exceptions_tested", [])
    # Read list of exception types covered by pytest.raises tests.

    print("============================================")
    # Print top border for recommendation summary block.
    print("AGENT RECOMMENDATION")
    # Print summary title exactly as requested.
    print("============================================")
    # Print bottom border for recommendation title area.
    print(f"Function    : {function_name}")
    # Print function name line in requested aligned style.
    print(f"File        : {file_path}")
    # Print source file path line in requested aligned style.
    print(f"Tests found : {test_count}")
    # Print total tests detected line in requested aligned style.
    print(f"Confidence  : {confidence_score:.2f} ({_confidence_label(confidence_score)})")
    # Print confidence score and confidence label (HIGH, MEDIUM, or LOW).
    print(f"Decision    : {decision}")
    # Print agent recommendation decision line.
    print(f"Reasoning   : {reasoning}")
    # Print recommendation reasoning line.
    print()
    # Add a blank line before edge-case section.

    print("Edge cases covered:")
    # Print heading for edge-case coverage list.
    if edge_cases:
        # Check whether there are edge cases to show.
        for item in edge_cases:
            # Loop through each edge-case label in the list.
            print(f"  - {item}")
            # Print one bullet line for each edge case.
    else:
        # Handle case where no edge cases were found.
        print("  - none")
        # Print a fallback bullet showing no edge-case coverage.
    print()
    # Add a blank line before exceptions section.

    print("Exceptions tested:")
    # Print heading for tested exceptions list.
    if exceptions_tested:
        # Check whether exception test data exists.
        for item in exceptions_tested:
            # Loop through each tested exception name.
            print(f"  - {item}")
            # Print one bullet line for each exception type.
    else:
        # Handle case where no exceptions were detected.
        print("  - none")
        # Print a fallback bullet showing no exception tests.
    print()
    # Add a blank line before preview section.

    print("============================================")
    # Print border before test preview section.
    print("PREVIEW (first 20 lines of generated tests):")
    # Print preview section title exactly as requested.
    print("============================================")
    # Print border under preview section title.
    preview_lines = generated_tests.splitlines()
    # Split generated test code into individual lines for preview slicing.
    for line in preview_lines[:20]:
        # Loop through only the first 20 lines for preview output.
        print(line)
        # Print each preview line exactly as generated.
    print()
    # Add a blank line after the preview content.
    print("============================================")
    # Print final border line to close the full recommendation display.

    user_input = input("Do you approve this test file? (yes / no / override): ").strip().lower()
    # Ask the human for approval decision and normalize casing/whitespace.

    output_file = f"test_{function_name}.py"
    # Build output filename using requested naming format.

    if user_input == "yes":
        # Handle explicit human approval path.
        with open(output_file, "w", encoding="utf-8") as file:
            # Open output test file in write mode using UTF-8.
            file.write(generated_tests)
            # Save generated tests because the human approved.
        print("Approved. Test file saved.")
        # Print approval confirmation message exactly as requested.
        return {"decision": "APPROVED", "override": False}
        # Return structured approval result dictionary.

    if user_input == "no":
        # Handle explicit human rejection path.
        reason = input("Reason for rejection (type it): ").strip()
        # Ask the human to provide rejection reason text.
        print("Rejected. File not saved.")
        # Print rejection confirmation message exactly as requested.
        return {"decision": "REJECTED", "override": False, "reason": reason}
        # Return structured rejection result dictionary including reason.

    if user_input == "override":
        # Handle explicit human override path.
        with open(output_file, "w", encoding="utf-8") as file:
            # Open output test file in write mode using UTF-8.
            file.write(generated_tests)
            # Save generated tests even though user selected override.
        reason = input("Override reason (type it): ").strip()
        # Ask the human to provide reason for override action.
        print("Override applied. File saved with override flag.")
        # Print override confirmation message exactly as requested.
        return {"decision": "OVERRIDE", "override": True, "reason": reason}
        # Return structured override result dictionary including reason.

    print("Invalid choice. Treating as rejection. File not saved.")
    # Handle unexpected input by falling back to a safe no-save outcome.
    return {"decision": "REJECTED", "override": False, "reason": "Invalid input"}
    # Return a rejection-style dictionary for invalid responses.
