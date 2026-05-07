"""Run generated pytest files as Agent 3 in the multi-agent system."""

import re  # Import re so pytest summary text can be parsed for result counts.
import subprocess  # Import subprocess so pytest can run as an external command.
import sys  # Import sys so pytest runs with the same Python interpreter as this script.
import time  # Import time so the agent can measure test execution duration.
from pathlib import Path  # Import Path so test filenames can be normalized for reports.

from circuit_breaker import CircuitBreaker  # Import the safety wrapper that prevents repeated runner crashes.
from system_logger import SystemLogger  # Import the logger that records every runner action to JSON.


def run_pytest(test_file_path):
    """Run pytest for one test file and return the completed process."""
    return subprocess.run(  # Execute pytest and wait for it to finish.
        [sys.executable, "-m", "pytest", test_file_path],  # Use the active Python interpreter to launch pytest.
        capture_output=True,  # Capture stdout and stderr so the caller can store full output.
        text=True,  # Decode process output into strings instead of bytes.
        check=False,  # Do not raise on failing tests because failures are normal runner results.
    )


def parse_pytest_output(output, return_code):
    """Extract passed, failed, and error counts from pytest output."""
    passed = 0  # Start with zero passed tests until the summary says otherwise.
    failed = 0  # Start with zero failed tests until the summary says otherwise.
    errors = 0  # Start with zero errors until the summary says otherwise.
    summary_matches = re.findall(  # Find pytest summary fragments like "24 passed" or "6 failed".
        r"(\d+)\s+(passed|failed|error|errors)",
        output,
        flags=re.IGNORECASE,
    )

    for count_text, label in summary_matches:  # Walk every count found in the pytest output.
        count = int(count_text)  # Convert the matched count from text to an integer.
        label = label.lower()  # Normalize the label so singular and plural cases are easy to compare.

        if label == "passed":  # Handle the pytest passed count.
            passed = count  # Store how many tests passed.
        elif label == "failed":  # Handle the pytest failed count.
            failed = count  # Store how many tests failed.
        elif label in ("error", "errors"):  # Handle pytest collection or runtime errors.
            errors = count  # Store how many pytest errors occurred.

    if return_code != 0 and passed == 0 and failed == 0 and errors == 0:  # Handle setup failures without a normal summary.
        errors = 1  # Count the abnormal pytest exit as one error so success is not reported incorrectly.

    return passed, failed, errors  # Return the three parsed result counts to the caller.


class RunnerAgent:
    """Agent 3 that runs a generated pytest file and summarizes results."""

    def __init__(self) -> None:
        """Create the runner agent with its safety and logging helpers."""
        self.name = "runner"  # Store the fixed name used in logs and circuit breaker messages.
        self.circuit_breaker = CircuitBreaker("runner")  # Create a circuit breaker dedicated to this agent.
        self.logger = SystemLogger()  # Create a logger for this agent's current run session.

    def run(self, test_file_path):
        """Run pytest safely and return a structured result dictionary."""
        try:  # Wrap the whole run so unexpected runner-level errors are logged instead of crashing the system.
            start_time = time.perf_counter()  # Record a high-resolution start time for duration calculation.
            self.logger.log(  # Log that the runner is beginning work on the requested test file.
                self.name,
                "start_tests",
                "STARTED",
                f"Running tests in {test_file_path}",
            )

            completed = self.circuit_breaker.call(run_pytest, test_file_path)  # Safely run pytest through the circuit breaker.

            if completed is None:  # Treat None as either a blocked circuit or a failed subprocess call.
                self.logger.log_error(  # Record the failed pytest run in the system log.
                    self.name,
                    "run_tests",
                    f"Test run failed for {test_file_path}",
                )
                return None  # Stop here because no pytest result is available.

            output = completed.stdout + completed.stderr  # Combine stdout and stderr into the requested full output string.
            passed, failed, errors = parse_pytest_output(output, completed.returncode)  # Parse pytest counts from output.
            duration_ms = int((time.perf_counter() - start_time) * 1000)  # Convert elapsed seconds into milliseconds.
            total = passed + failed + errors  # Compute the total number of parsed outcomes.
            pass_rate = (passed / total) * 100 if total > 0 else 0.0  # Avoid division by zero when pytest ran no tests.
            success = failed == 0 and errors == 0  # Mark success only when no failures or errors were found.

            self.logger.log(  # Record the completed pytest run with its summary and duration.
                self.name,
                "run_tests",
                "SUCCESS",
                f"Tests complete: {passed} passed, {failed} failed in {duration_ms}ms",
                duration_ms,
            )

            return {  # Return the requested structured test result.
                "test_file": Path(test_file_path).name,  # Include only the test filename in the summary.
                "passed": passed,  # Include the parsed passed test count.
                "failed": failed,  # Include the parsed failed test count.
                "errors": errors,  # Include the parsed pytest error count.
                "pass_rate": round(pass_rate, 1),  # Include pass rate rounded to one decimal place.
                "duration_ms": duration_ms,  # Include the measured runtime in milliseconds.
                "output": output,  # Include the full pytest output string for debugging.
                "success": success,  # Include whether the test run had zero failures and zero errors.
            }

        except Exception as error:  # Catch any unexpected error from running or parsing pytest.
            self.logger.log_error(  # Record the unexpected error in the system log.
                self.name,
                "run_tests",
                str(error),
            )
            return None  # Return None so the multi-agent system can continue safely.


if __name__ == "__main__":  # Run this test only when the file is executed directly.
    runner = RunnerAgent()  # Create the runner agent with its logger and circuit breaker.
    result = runner.run("test_sample_sales.py")  # Run the generated sample sales pytest file.
    print("Runner returned:")  # Print a label before showing the compact runner result.

    if result is None:  # Handle complete runner failure without trying to copy dictionary keys.
        print(None)  # Print None so it is clear the runner did not return a result dictionary.
    else:  # Handle a completed pytest run by omitting the long output field.
        result_without_output = result.copy()  # Copy the dictionary so the original full output remains intact.
        result_without_output.pop("output", None)  # Remove the full pytest output for a compact console display.
        print(result_without_output)  # Print the compact result dictionary.

    runner.circuit_breaker.status()  # Print the circuit breaker status after the test run.
    runner.logger.print_session_summary()  # Print the logger summary for this test session.
