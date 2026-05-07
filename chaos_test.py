"""Deliberately break agents to prove graceful failure handling."""

from agent_analyzer import AnalyzerAgent  # Import the analyzer agent so its run method can be monkey patched.
from agent_generator import GeneratorAgent  # Import the generator agent so its run method can be monkey patched.
from agent_pdf_reader import PDFReaderAgent  # Import the PDF reader agent so all agents are available in this test file.
from agent_reporter import ReporterAgent  # Import the reporter agent so all agents are available in this test file.
from agent_runner import RunnerAgent  # Import the runner agent so its run method can be monkey patched.
from orchestrator import Orchestrator  # Import the orchestrator that runs the full multi-agent pipeline.
from system_logger import SystemLogger  # Import the logger so chaos testing can be traced like the rest of the system.


def test_analyzer_failure():
    """Break the AnalyzerAgent and verify the pipeline returns None."""
    print("CHAOS TEST 1: Breaking the Analyzer Agent")  # Print the name of the first chaos test.
    original_run = AnalyzerAgent.run  # Save the original AnalyzerAgent.run method so it can be restored afterward.

    def broken_analyzer(self, file_path):  # Define a replacement analyzer method that always crashes.
        raise Exception("Simulated analyzer crash")  # Raise the requested simulated analyzer failure.

    AnalyzerAgent.run = broken_analyzer  # Monkey patch AnalyzerAgent.run with the crashing version.

    try:  # Use try/finally so the original method is restored even if the test has problems.
        orchestrator = Orchestrator()  # Create a fresh orchestrator after applying the monkey patch.
        result = orchestrator.run("sample_sales.csv")  # Run the full pipeline on the sample CSV.
    finally:  # Always restore the analyzer method before leaving this test.
        AnalyzerAgent.run = original_run  # Put AnalyzerAgent.run back to its original implementation.

    if result is None:  # Check whether the pipeline failed gracefully as expected.
        print("RESULT: Pipeline handled analyzer failure gracefully")  # Print the passing result message.
        return True  # Return True so the final summary can mark this chaos test as passed.

    print("RESULT: Pipeline unexpectedly succeeded")  # Print the failing result message.
    return False  # Return False so the final summary can mark this chaos test as failed.


def test_generator_failure():
    """Break the GeneratorAgent and verify the pipeline returns None."""
    print("CHAOS TEST 2: Breaking the Generator Agent")  # Print the name of the second chaos test.
    original_run = GeneratorAgent.run  # Save the original GeneratorAgent.run method so it can be restored afterward.

    def broken_generator(self, data_profile, pdf_rules=None):  # Define a replacement generator method that always crashes.
        raise Exception("Simulated generator crash")  # Raise the requested simulated generator failure.

    GeneratorAgent.run = broken_generator  # Monkey patch GeneratorAgent.run with the crashing version.

    try:  # Use try/finally so the original method is restored even if the test has problems.
        orchestrator = Orchestrator()  # Create a fresh orchestrator after applying the monkey patch.
        result = orchestrator.run("sample_sales.csv")  # Run the full pipeline on the sample CSV.
    finally:  # Always restore the generator method before leaving this test.
        GeneratorAgent.run = original_run  # Put GeneratorAgent.run back to its original implementation.

    if result is None:  # Check whether the pipeline failed gracefully as expected.
        print("RESULT: Pipeline handled generator failure gracefully")  # Print the passing result message.
        return True  # Return True so the final summary can mark this chaos test as passed.

    print("RESULT: Pipeline unexpectedly succeeded")  # Print the failing result message.
    return False  # Return False so the final summary can mark this chaos test as failed.


def test_runner_failure():
    """Break the RunnerAgent and verify the pipeline returns None."""
    print("CHAOS TEST 3: Breaking the Runner Agent")  # Print the name of the third chaos test.
    original_generator_run = GeneratorAgent.run  # Save the original GeneratorAgent.run method for restoration.
    original_runner_run = RunnerAgent.run  # Save the original RunnerAgent.run method for restoration.

    def fake_generator(self, data_profile, pdf_rules=None):  # Define a fake generator method to avoid a live Claude call.
        return {  # Return the same shape that GeneratorAgent.run normally returns.
            "test_file_path": "test_sample_sales.py",  # Provide a test file path so the orchestrator reaches the runner.
            "test_count": 1,  # Provide a small fake generated test count.
            "tokens_in": 10,  # Provide fake input token usage.
            "tokens_out": 20,  # Provide fake output token usage.
            "cost": 0.0003,  # Provide a fake generation cost.
        }

    def broken_runner(self, test_file_path):  # Define a replacement runner method that always crashes.
        raise Exception("Simulated runner crash")  # Raise the requested simulated runner failure.

    GeneratorAgent.run = fake_generator  # Monkey patch GeneratorAgent.run so the test isolates runner failure.
    RunnerAgent.run = broken_runner  # Monkey patch RunnerAgent.run with the crashing version.

    try:  # Use try/finally so both original methods are restored even if the test has problems.
        orchestrator = Orchestrator()  # Create a fresh orchestrator after applying the monkey patches.
        result = orchestrator.run("sample_sales.csv")  # Run the full pipeline on the sample CSV.
    finally:  # Always restore patched methods before leaving this test.
        GeneratorAgent.run = original_generator_run  # Put GeneratorAgent.run back to its original implementation.
        RunnerAgent.run = original_runner_run  # Put RunnerAgent.run back to its original implementation.

    if result is None:  # Check whether the pipeline failed gracefully as expected.
        print("RESULT: Pipeline handled runner failure gracefully")  # Print the passing result message.
        return True  # Return True so the final summary can mark this chaos test as passed.

    print("RESULT: Pipeline unexpectedly succeeded")  # Print the failing result message.
    return False  # Return False so the final summary can mark this chaos test as failed.


def test_bad_file():
    """Pass a missing file and verify the pipeline returns None."""
    print("CHAOS TEST 4: Passing a non-existent file")  # Print the name of the fourth chaos test.
    orchestrator = Orchestrator()  # Create a fresh orchestrator for the bad input test.
    result = orchestrator.run("fake_file.csv")  # Run the pipeline on a file that does not exist.

    if result is None:  # Check whether the pipeline failed gracefully as expected.
        print("RESULT: Pipeline handled bad file input gracefully")  # Print the passing result message.
        return True  # Return True so the final summary can mark this chaos test as passed.

    print("RESULT: Pipeline unexpectedly succeeded")  # Print the failing result message.
    return False  # Return False so the final summary can mark this chaos test as failed.


def print_chaos_summary(results):
    """Print the final chaos test summary."""
    print("==========================================")  # Print the top summary border.
    print("CHAOS TEST SUMMARY")  # Print the summary title.
    print("==========================================")  # Print the title separator border.
    print(f"Test 1 - Analyzer failure    : {'PASSED' if results[0] else 'FAILED'}")  # Print Test 1 status.
    print(f"Test 2 - Generator failure   : {'PASSED' if results[1] else 'FAILED'}")  # Print Test 2 status.
    print(f"Test 3 - Runner failure      : {'PASSED' if results[2] else 'FAILED'}")  # Print Test 3 status.
    print(f"Test 4 - Bad file input      : {'PASSED' if results[3] else 'FAILED'}")  # Print Test 4 status.
    print("==========================================")  # Print the separator before the overall message.

    if all(results):  # Check whether every chaos test passed.
        print("All chaos tests passed.")  # Print the requested all-passed message.
        print("System degrades gracefully under failure.")  # Print the requested graceful degradation message.
    else:  # Handle the case where at least one chaos test failed.
        print("Some chaos tests failed.")  # Print a clear failure summary message.
        print("Review system_log.json for failure details.")  # Point to the system log for debugging details.

    print("==========================================")  # Print the bottom summary border.


if __name__ == "__main__":  # Run all chaos tests only when this file is executed directly.
    chaos_logger = SystemLogger()  # Create a logger instance so this file uses the same logging system import.
    chaos_logger.log("chaos_test", "start", "STARTED", "Starting chaos test suite")  # Log the chaos suite start.
    chaos_results = [  # Run all four chaos tests one by one and collect their boolean results.
        test_analyzer_failure(),  # Run Test 1 and store whether it passed.
        test_generator_failure(),  # Run Test 2 and store whether it passed.
        test_runner_failure(),  # Run Test 3 and store whether it passed.
        test_bad_file(),  # Run Test 4 and store whether it passed.
    ]
    chaos_logger.log("chaos_test", "complete", "SUCCESS", "Completed chaos test suite")  # Log the chaos suite completion.
    print_chaos_summary(chaos_results)  # Print the final chaos test summary.
