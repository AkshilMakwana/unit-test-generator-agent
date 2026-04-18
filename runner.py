import re  # Import regex helpers to extract pass/fail/error counts from pytest output.
import subprocess  # Import subprocess so we can execute pytest as a child process.


def run_tests(test_file_path: str) -> dict:
    # Define a function that runs pytest for one test file and returns structured results.
    command = ["pytest", test_file_path, "-v"]
    # Build the pytest command as a list for safe subprocess execution.

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
    )
    # Run pytest, capturing both stdout and stderr without raising on non-zero exit codes.

    output = (result.stdout or "") + (result.stderr or "")
    # Combine standard output and error output into one full output string.

    print(output)
    # Print the full pytest output to the terminal as requested.

    passed_match = re.search(r"(\d+)\s+passed", output)
    # Look for the number of passed tests in pytest's summary text.
    failed_match = re.search(r"(\d+)\s+failed", output)
    # Look for the number of failed tests in pytest's summary text.
    errors_match = re.search(r"(\d+)\s+error[s]?", output)
    # Look for the number of errors in pytest's summary text.

    passed = int(passed_match.group(1)) if passed_match else 0
    # Parse passed count from regex match or default to zero if not found.
    failed = int(failed_match.group(1)) if failed_match else 0
    # Parse failed count from regex match or default to zero if not found.
    errors = int(errors_match.group(1)) if errors_match else 0
    # Parse error count from regex match or default to zero if not found.

    success = failed == 0 and errors == 0
    # Set success to True only when there are no failures and no errors.

    return {
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "output": output,
        "success": success,
    }
    # Return the complete result dictionary in the requested format.


if __name__ == "__main__":
    # Run this block only when executing runner.py directly.
    summary = run_tests("test_add.py")
    # Execute the function on test_add.py as the requested bottom test call.
    print(summary)
    # Print the returned summary dictionary so you can inspect parsed values.
