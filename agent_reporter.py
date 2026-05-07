"""Create the final formatted report as Agent 4 in the multi-agent system."""

import json  # Import JSON helpers so the final report can be saved as a .json file.
import re  # Import re so failed pytest test names can be extracted from runner output.
import time  # Import time so the agent can measure report generation duration.
from pathlib import Path  # Import Path so report filenames can be built safely from data filenames.

from circuit_breaker import CircuitBreaker  # Import the safety wrapper that prevents repeated reporter crashes.
from system_logger import SystemLogger  # Import the logger that records every reporter action to JSON.


def extract_failed_test_names(runner_result):
    """Pull failed test names from the full pytest output string."""
    output = runner_result.get("output", "")  # Read the full pytest output, or use an empty string if it is missing.
    failed_names = []  # Start with an empty list of failed test names.
    patterns = [  # Store common pytest failure formats that include test function names.
        r"FAILED\s+\S+::(test_[\w_]+)",  # Match lines like FAILED file.py::test_name.
        r"_{2,}\s+(test_[\w_]+)\s+_{2,}",  # Match section headers like ____ test_name ____.
    ]

    for pattern in patterns:  # Try each known pytest failure name pattern.
        for match in re.findall(pattern, output):  # Find every test name matching the current pattern.
            if match not in failed_names:  # Avoid duplicate names when multiple patterns find the same test.
                failed_names.append(match)  # Add the newly found failed test name.

    if not failed_names and runner_result.get("failed", 0) > 0:  # Provide a fallback when counts exist but names are unavailable.
        failed_names.append("failed_tests_not_listed_in_output")  # Add a clear placeholder for missing failure names.

    return failed_names  # Return the list of extracted or fallback issue names.


def choose_overall_status(pass_rate):
    """Choose the report status from the pass rate."""
    if pass_rate == 100:  # A perfect pass rate means every generated test passed.
        return "PASSED"  # Return the passing status requested by the report spec.

    if pass_rate >= 70:  # A partial pass between seventy and ninety-nine percent means fixable quality issues.
        return "DATA QUALITY ISSUES FOUND"  # Return the warning status requested by the report spec.

    return "CRITICAL DATA ISSUES"  # Return the critical status for pass rates below seventy percent.


def build_report(data_profile, generator_result, runner_result):
    """Build and save the final report dictionary."""
    file_name = data_profile["file_path"]  # Pull the analyzed data filename from the analyzer profile.
    pass_rate = runner_result["pass_rate"]  # Pull the pass rate computed by the runner agent.
    failed_tests = extract_failed_test_names(runner_result)  # Extract failed test names for the issues list.
    tokens_used = generator_result["tokens_in"] + generator_result["tokens_out"]  # Combine input and output tokens.
    report = {  # Build the final report dictionary requested by the project spec.
        "file_analyzed": file_name,  # Store the source file that was analyzed.
        "total_rows": data_profile["total_rows"],  # Store the analyzer row count.
        "total_columns": data_profile["total_columns"],  # Store the analyzer column count.
        "tests_generated": generator_result["test_count"],  # Store how many tests the generator created.
        "tests_passed": runner_result["passed"],  # Store how many tests passed.
        "tests_failed": runner_result["failed"],  # Store how many tests failed.
        "pass_rate": pass_rate,  # Store the runner pass rate percentage.
        "cost": generator_result["cost"],  # Store the generator API cost.
        "tokens_used": tokens_used,  # Store the total Claude token usage.
        "data_quality_issues": failed_tests,  # Store the failed test names as data quality issues.
        "overall_status": choose_overall_status(pass_rate),  # Store the status derived from the pass rate.
        "recommendation": "Review and fix the flagged issues before using this dataset",  # Store the recommended action.
    }
    report_path = Path(f"report_{Path(file_name).stem}.json")  # Build the requested report filename.
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")  # Save readable JSON to disk.
    return report  # Return the report dictionary to the caller.


def print_formatted_summary(report):
    """Print the report in a human-friendly format."""
    print("==========================================")  # Print the top report border.
    print(f"FINAL REPORT - {report['file_analyzed']}")  # Print the report title with the analyzed filename.
    print("==========================================")  # Print the title separator border.
    print(f"Rows analyzed     : {report['total_rows']}")  # Print the number of rows analyzed.
    print(f"Columns analyzed  : {report['total_columns']}")  # Print the number of columns analyzed.
    print(f"Tests generated   : {report['tests_generated']}")  # Print the number of generated tests.
    print(f"Tests passed      : {report['tests_passed']}")  # Print the number of passing tests.
    print(f"Tests failed      : {report['tests_failed']}")  # Print the number of failing tests.
    print(f"Pass rate         : {report['pass_rate']}%")  # Print the pass rate percentage.
    print(f"Cost              : ${report['cost']:.4f}")  # Print the generation cost to four decimal places.
    print(f"Status            : {report['overall_status']}")  # Print the overall status text.
    print("==========================================")  # Print the separator before issue details.
    print("Issues found:")  # Print the issues section label.

    if report["data_quality_issues"]:  # Print each issue when failed test names are available.
        for issue in report["data_quality_issues"]:  # Walk every failed test name in the report.
            print(f"- {issue}")  # Print the failed test name as a bullet.
    else:  # Handle the clean case where no data quality issues were found.
        print("- none")  # Print a simple placeholder showing there are no issues.

    print("==========================================")  # Print the separator before the recommendation.
    print(f"Recommendation: {report['recommendation']}")  # Print the recommended next step.
    print("==========================================")  # Print the bottom report border.


class ReporterAgent:
    """Agent 4 that combines all previous agent results into a final report."""

    def __init__(self) -> None:
        """Create the reporter agent with its safety and logging helpers."""
        self.name = "reporter"  # Store the fixed name used in logs and circuit breaker messages.
        self.circuit_breaker = CircuitBreaker("reporter")  # Create a circuit breaker dedicated to this agent.
        self.logger = SystemLogger()  # Create a logger for this agent's current run session.

    def run(self, data_profile, generator_result, runner_result):
        """Generate, save, print, and return the final report."""
        try:  # Wrap the whole run so unexpected reporter-level errors are logged instead of crashing the system.
            start_time = time.perf_counter()  # Record a high-resolution start time for duration calculation.
            file_path = data_profile["file_path"]  # Pull the analyzed file path for logging.
            self.logger.log(  # Log that the reporter is beginning work for this dataset.
                self.name,
                "start_report",
                "STARTED",
                f"Generating report for {file_path}",
            )

            report = self.circuit_breaker.call(  # Safely build and save the report through the circuit breaker.
                build_report,
                data_profile,
                generator_result,
                runner_result,
            )

            if report is None:  # Treat None as either a blocked circuit or a failed report build.
                self.logger.log_error(  # Record the failed report generation in the system log.
                    self.name,
                    "generate_report",
                    f"Report generation failed for {file_path}",
                )
                return None  # Stop here because no report dictionary is available.

            print_formatted_summary(report)  # Print the requested formatted report summary.
            duration_ms = int((time.perf_counter() - start_time) * 1000)  # Convert elapsed seconds into milliseconds.
            self.logger.log(  # Record successful report generation with the final status.
                self.name,
                "generate_report",
                "SUCCESS",
                f"Generated report for {file_path} with status {report['overall_status']}",
                duration_ms,
            )
            return report  # Return the final report dictionary to the caller.

        except Exception as error:  # Catch any unexpected error from logging, printing, or result handling.
            self.logger.log_error(  # Record the unexpected error in the system log.
                self.name,
                "generate_report",
                str(error),
            )
            return None  # Return None so the multi-agent system can continue safely.


if __name__ == "__main__":  # Run this test only when the file is executed directly.
    sample_data_profile = {  # Create hardcoded sample output like AnalyzerAgent would return.
        "file_path": "sample_sales.csv",  # Include the analyzed file name.
        "total_rows": 50,  # Include the sample row count.
        "total_columns": 8,  # Include the sample column count.
    }
    sample_generator_result = {  # Create hardcoded sample output like GeneratorAgent would return.
        "test_file_path": "test_sample_sales.py",  # Include the generated test file path.
        "test_count": 29,  # Include the sample number of generated tests.
        "tokens_in": 1750,  # Include sample input token usage.
        "tokens_out": 2395,  # Include sample output token usage.
        "cost": 0.0417,  # Include sample generation cost.
    }
    sample_runner_result = {  # Create hardcoded sample output like RunnerAgent would return.
        "test_file": "test_sample_sales.py",  # Include the test file that was run.
        "passed": 23,  # Include the sample passed test count.
        "failed": 6,  # Include the sample failed test count.
        "errors": 0,  # Include the sample pytest error count.
        "pass_rate": 79.3,  # Include the sample pass rate.
        "duration_ms": 850,  # Include the sample runner duration.
        "output": (  # Include sample pytest output with failed test names.
            "FAILED test_sample_sales.py::test_no_duplicate_rows\n"
            "FAILED test_sample_sales.py::test_amount_no_negative_values\n"
            "FAILED test_sample_sales.py::test_quantity_strictly_positive\n"
        ),
        "success": False,  # Include the sample overall runner success flag.
    }
    reporter = ReporterAgent()  # Create the reporter agent with its logger and circuit breaker.
    result = reporter.run(sample_data_profile, sample_generator_result, sample_runner_result)  # Generate the sample report.
    print("Reporter returned:")  # Print a label before showing the returned report dictionary.
    print(result)  # Print the returned report dictionary.
    reporter.circuit_breaker.status()  # Print the reporter circuit breaker status after the test run.
    reporter.logger.print_session_summary()  # Print the logger summary for this test session.
