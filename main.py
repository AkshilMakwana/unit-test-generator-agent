import argparse  # Import argparse to parse --file and --function command-line inputs.

from analyzer import *  # Import everything from analyzer.py as requested.
from prompt_builder import *  # Import everything from prompt_builder.py as requested.
from agent import *  # Import everything from agent.py as requested.
from runner import *  # Import everything from runner.py as requested.


def main() -> None:
    # Define the program entry function that orchestrates the full pipeline.
    parser = argparse.ArgumentParser(
        description="Generate and run pytest tests for a target function."
    )
    # Create a command-line argument parser with a short description.
    parser.add_argument(
        "--file",
        required=True,
        help="Path to the Python source file (example: math_utils.py)",
    )
    # Add required --file argument for the source file path.
    parser.add_argument(
        "--function",
        required=True,
        help="Name of the function to test (example: add)",
    )
    # Add required --function argument for the target function name.
    args = parser.parse_args()
    # Parse user-provided CLI arguments into the args object.

    print("Step 1: Reading function...")
    # Print step message before analyzing the target function.
    function_info = analyze_function(args.file, args.function)
    # Call analyze_function to read and extract metadata for the target function.

    print("Step 2: Building prompt...")
    # Print step message before building the model prompt text.
    function_info["module"] = args.file.rsplit("\\", 1)[-1].rsplit("/", 1)[-1].replace(
        ".py", ""
    )
    # Add a module name derived from file path so the import line can be accurate.
    prompt = build_prompt(function_info)
    # Call build_prompt using the analyzed function metadata.
    _ = prompt
    # Keep the prompt result in scope so this step is explicitly executed.

    print("Step 3: Asking Claude to write tests...")
    # Print step message before generating tests through the Claude workflow.
    generate_tests(args.file, args.function)
    # Call generate_tests, which saves output into test_{function_name}.py.

    print("Step 4: Running tests...")
    # Print step message before executing pytest on the generated file.
    test_file = f"test_{args.function}.py"
    # Build the expected generated test file name.
    results = run_tests(test_file)
    # Run pytest on the generated file and capture structured run results.

    print(f"✅ PASSED: {results['passed']} tests")
    # Print final passed test count in the requested summary format.
    print(f"❌ FAILED: {results['failed']} tests")
    # Print final failed test count in the requested summary format.
    print(f"Test file: {test_file}")
    # Print the generated test file path in the requested summary format.


if __name__ == "__main__":
    # Run main() only when executing this file directly.
    main()
    # Invoke the full CLI pipeline.
