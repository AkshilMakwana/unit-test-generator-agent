import argparse  # Import argparse so this script can accept CLI arguments.

from pathlib import Path  # Import Path to derive dataset stems for test filenames and log fields tied to CSV/XLS sources.

from analyzer import analyze_data_file  # Import tabular analyzer used by the CSV/XLS pipeline (replaces analyze_function).
from approval_gate import present_for_approval  # Import human approval gate display/input step.
from feedback_logger import log_decision  # Import decision logging utility for feedback tracking.
from recommender import generate_recommendation  # Import recommendation generator powered by Claude (now data-aware).
from runner import run_tests  # Import pytest runner for executing approved test files.


def run_project2_pipeline(file_path: str) -> None:
    # Orchestrate Project 2 using a single data file path (no Python function name required anymore).

    print("Step 1: Analyzing data file...")
    # Relabel step text because Step 1 now profiles CSV/XLS columns instead of AST function metadata.

    _ = analyze_data_file(str(Path(file_path).resolve()))
    # Call analyze_data_file once to validate readability and satisfy the pipeline’s analysis stage.

    print("Step 2: Generating recommendation...")
    # Keep the step label while clarifying implicitly that Claude now targets dataset validation tests.

    recommendation = generate_recommendation(file_path)
    # Pass only the workbook path because recommender internally runs analyze_data_file plus build_prompt.

    print("Step 3: Presenting for human approval...")
    # Unchanged UX: human still reviews Claude’s generated pytest module before optional execution.

    decision_result = present_for_approval(recommendation)
    # Approval gate still consumes the same recommendation dict shape (see recommender compatibility fields).

    print("Step 4: Logging decision...")
    # Logging still runs after approval UI regardless of dataset versus function paradigm shift.

    dataset_stem = Path(file_path).stem
    # Capture filename without extension so log entries and filenames align with test_{stem}.py convention.

    log_decision(
        function_name=dataset_stem,
        # Reuse feedback_log.json’s function_name column to store dataset stem because schema stayed stable.
        file_path=file_path,
        recommendation=recommendation.get("recommendation", ""),
        decision=decision_result.get("decision", ""),
        confidence_score=float(recommendation.get("confidence_score", 0.0)),
        override=bool(decision_result.get("override", False)),
        reason=decision_result.get("reason", ""),
    )
    # Persist human/agent outcomes with identical keyword arguments expected by feedback_logger.

    decision = decision_result.get("decision", "")
    # Normalize downstream branching on APPROVED / OVERRIDE versus rejection outcomes.

    if decision in {"APPROVED", "OVERRIDE"}:
        # Execute pytest only after affirmative human decisions exactly like the legacy pipeline.

        print("Step 5: Running tests...")
        # Announce pytest phase matching prior numbering despite different artifact naming rules.

        test_file_path = f"test_{dataset_stem}.py"
        # Save/load naming now mirrors agent.py: sales.csv pairs with test_sales.py beside typical cwd layouts.

        results = run_tests(test_file_path)
        # Delegate subprocess pytest invocation identical to earlier Project 2 behavior.

        print(f"PASSED: {results['passed']} tests")
        # Emit pass tally mirroring runner summaries from earlier Project 2 revisions.

        print(f"FAILED: {results['failed']} tests")
        # Emit failure tally so operators immediately spot regressions in generated validations.

    else:
        # Preserve rejection messaging semantics when humans decline generated pytest modules.

        print("Tests not run - file was rejected.")
        # Explicitly note pytest was skipped due to decision outcome rather than tooling failure.

        print(f"Reason: {decision_result.get('reason', '')}")
        # Surface reviewer rationale strings whenever rejection paths populate them.


if __name__ == "__main__":
    # Execute this block only when running main_p2.py directly from terminal.

    parser = argparse.ArgumentParser(
        description="Project 2 pipeline with recommendation, approval gate, and logging.",
    )
    # Keep parser description accurate while narrowing accepted inputs to tabular datasets only.

    parser.add_argument(
        "--file",
        required=True,
        help="Path to a CSV or Excel data file (.csv, .xlsx, .xls)",
    )
    # Replace generic Python-file help text with formats analyzer.analyze_data_file actually supports.

    args = parser.parse_args()
    # Parse CLI arguments after stripping obsolete --function handling entirely.

    run_project2_pipeline(args.file)
    # Invoke orchestrator with only the dataset path consistent with argparse simplification.

