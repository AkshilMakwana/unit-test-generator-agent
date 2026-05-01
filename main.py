import argparse  # Import argparse to parse CLI flags for the data-driven test generator.

from pathlib import Path  # Import Path to pass absolute pytest targets when filenames sit beside CSV workbooks.

from agent import generate_tests  # Import orchestration entry that already chains analyzer, prompt, and Claude.

from runner import run_tests  # Import pytest subprocess wrapper capturing pass/fail summaries.


def main() -> None:
    # Wire a thin CLI around generate_tests plus optional pytest execution afterwards.

    parser = argparse.ArgumentParser(
        description="Generate and run pytest tests for a CSV or Excel data file.",
    )
    # Document the refreshed pipeline purpose directly in the help banner string.

    parser.add_argument(
        "--file",
        required=True,
        help="Path to a .csv, .xlsx, or .xls data file.",
    )
    # Require explicit dataset location so analyzer and Claude always target the same workbook.

    args = parser.parse_args()
    # Materialize Namespace with validated user inputs for downstream orchestration calls.

    print("Step 1-3: Analyzing data, building prompt, calling Claude...")
    # Summarize bundled work previously split across discrete logs for brevity.

    saved_test_path = generate_tests(args.file)
    # Produce test module on disk and receive its absolute location for pytest invocation.

    print("Step 4: Running tests...")
    # Announce pytest phase before streaming verbose subprocess output via runner helper.

    results = run_tests(saved_test_path)
    # Execute pytest against the exact file Claude emitted, regardless of working directory quirks.

    print(f"PASSED: {results['passed']} tests")
    # Report total passing tests parsed from pytest combined output stream.

    print(f"FAILED: {results['failed']} tests")
    # Report failing tests tally for quick health inspection.

    print(f"Test file: {Path(saved_test_path).name}")
    # Echo basename so logs mirror historical summaries without dumping absolute paths.


if __name__ == "__main__":
    main()
    # Delegate execution to structured CLI routine when launched as an executable script.

