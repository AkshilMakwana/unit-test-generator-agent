"""Wrap the data analyzer as Agent 1 in the multi-agent system."""

import time  # Import time so the agent can measure how long analysis takes.

from analyzer import analyze_data_file  # Import the core data profiling function this agent controls.
from circuit_breaker import CircuitBreaker  # Import the safety wrapper that prevents repeated analyzer crashes.
from system_logger import SystemLogger  # Import the logger that records every agent action to JSON.


class AnalyzerAgent:
    """Agent 1 that reads CSV/XLS files and returns a data profile."""

    def __init__(self) -> None:
        """Create the analyzer agent with its safety and logging helpers."""
        self.name = "analyzer"  # Store the fixed name used in logs and circuit breaker messages.
        self.circuit_breaker = CircuitBreaker("analyzer")  # Create a circuit breaker dedicated to this agent.
        self.logger = SystemLogger()  # Create a logger for this agent's current run session.

    def run(self, file_path):
        """Analyze a data file safely and return its profile dictionary."""
        try:  # Wrap the whole run so unexpected agent-level errors are logged instead of crashing the system.
            start_time = time.perf_counter()  # Record a high-resolution start time for duration calculation.
            self.logger.log(  # Log that the analyzer is beginning work on the requested file.
                self.name,
                "start_analysis",
                "STARTED",
                f"Starting analysis of {file_path}",
            )

            result = self.circuit_breaker.call(  # Ask the circuit breaker to safely run the analyzer function.
                analyze_data_file,
                file_path,
            )

            if result is None:  # Treat None as either a blocked circuit or a failed analyzer call.
                self.logger.log_error(  # Record the failed analysis in the system log.
                    self.name,
                    "analyze_file",
                    f"Analysis failed for {file_path}",
                )
                return None  # Stop here because there is no data profile to return.

            duration_ms = int((time.perf_counter() - start_time) * 1000)  # Convert elapsed seconds into milliseconds.
            details = (  # Build a concise success message using the profile summary fields.
                f"Analyzed {file_path} - "
                f"{result['total_rows']} rows, "
                f"{result['total_columns']} columns"
            )
            self.logger.log(  # Record the successful analysis with duration and summary details.
                self.name,
                "analyze_file",
                "SUCCESS",
                details,
                duration_ms,
            )
            return result  # Return the full data profile dictionary to the caller.

        except Exception as error:  # Catch any unexpected error from timing, logging, or result handling.
            self.logger.log_error(  # Record the unexpected error in the system log.
                self.name,
                "analyze_file",
                str(error),
            )
            return None  # Return None so the multi-agent system can continue safely.


if __name__ == "__main__":  # Run this test only when the file is executed directly.
    agent = AnalyzerAgent()  # Create the analyzer agent with its logger and circuit breaker.
    result = agent.run("sample_sales.csv")  # Analyze the sample sales CSV through the agent.
    print("Agent returned:")  # Print a label before showing the compact result summary.

    if result is None:  # Handle failed analysis without trying to read missing dictionary keys.
        print(None)  # Print None so it is clear the agent did not return a profile.
    else:  # Handle successful analysis by printing only the requested summary fields.
        summary = {  # Build a small dictionary instead of printing the full profile.
            "file_path": result["file_path"],  # Include the analyzed file name.
            "total_rows": result["total_rows"],  # Include the number of rows found.
            "total_columns": result["total_columns"],  # Include the number of columns found.
        }
        print(summary)  # Print the compact summary dictionary.

    agent.circuit_breaker.status()  # Print the circuit breaker status after the test run.
    agent.logger.print_session_summary()  # Print the logger summary for this test session.
