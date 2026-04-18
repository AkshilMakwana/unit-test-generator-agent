import argparse  # Import argparse so this script can accept CLI arguments.

from analyzer import analyze_function  # Import function analysis step from Project 1.
from approval_gate import present_for_approval  # Import human approval gate display/input step.
from feedback_logger import log_decision  # Import decision logging utility for feedback tracking.
from recommender import generate_recommendation  # Import recommendation generator powered by Claude.
from runner import run_tests  # Import pytest runner for executing approved test files.


def run_project2_pipeline(file_path: str, function_name: str) -> None:
    # Define the main Project 2 pipeline function for one target function.
    print("Step 1: Analyzing function...")
    # Print step label before analyzing function details.
    _ = analyze_function(file_path, function_name)
    # Call analyze_function as requested for Step 1 (result is validated by successful execution).

    print("Step 2: Generating recommendation...")
    # Print step label before generating recommendation with Claude.
    recommendation = generate_recommendation(file_path, function_name)
    # Call generate_recommendation to get generated tests + scoring + recommendation details.

    print("Step 3: Presenting for human approval...")
    # Print step label before showing recommendation to the human.
    decision_result = present_for_approval(recommendation)
    # Call present_for_approval and capture returned human decision details.

    print("Step 4: Logging decision...")
    # Print step label before writing decision data into feedback_log.json.
    log_decision(
        function_name=function_name,
        file_path=file_path,
        recommendation=recommendation.get("recommendation", ""),
        decision=decision_result.get("decision", ""),
        confidence_score=float(recommendation.get("confidence_score", 0.0)),
        override=bool(decision_result.get("override", False)),
        reason=decision_result.get("reason", ""),
    )
    # Log full decision context so approval behavior can be analyzed later.

    decision = decision_result.get("decision", "")
    # Read normalized decision string from human approval result dictionary.

    if decision in {"APPROVED", "OVERRIDE"}:
        # Run tests only when the human approved or explicitly overrode.
        print("Step 5: Running tests...")
        # Print step label before executing pytest on saved test file.
        test_file_path = f"test_{function_name}.py"
        # Build expected test file name saved by the approval gate.
        results = run_tests(test_file_path)
        # Execute pytest and collect pass/fail/error summary dictionary.
        print(f"✅ PASSED: {results['passed']} tests")
        # Print final passed test count in requested summary format.
        print(f"❌ FAILED: {results['failed']} tests")
        # Print final failed test count in requested summary format.
    else:
        # Handle the rejection path where tests should not be run.
        print("Tests not run - file was rejected.")
        # Print requested message indicating test execution was skipped.
        print(f"Reason: {decision_result.get('reason', '')}")
        # Print rejection reason provided by the human reviewer.


if __name__ == "__main__":
    # Execute this block only when running main_p2.py directly from terminal.
    parser = argparse.ArgumentParser(
        description="Project 2 pipeline with recommendation, approval gate, and logging."
    )
    # Create CLI parser to accept target file/function inputs.
    parser.add_argument("--file", required=True, help="Path to Python file")
    # Add required --file argument for the source module path.
    parser.add_argument("--function", required=True, help="Name of function to test")
    # Add required --function argument for the function under test.
    args = parser.parse_args()
    # Parse command-line arguments into the args namespace.
    run_project2_pipeline(args.file, args.function)
    # Start the full Project 2 pipeline using provided CLI arguments.
