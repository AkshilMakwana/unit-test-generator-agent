"""Log every agent action into a JSON file for debugging and tracing."""

import json  # Import JSON helpers so logs can be saved in system_log.json.
import sys  # Import sys so console output can be configured for the arrow character.
from datetime import datetime  # Import datetime so session IDs and timestamps can be generated.
from pathlib import Path  # Import Path so file existence and reading are easy to handle.

sys.stdout.reconfigure(encoding="utf-8")  # Use UTF-8 output so the requested arrow character prints on Windows.


class SystemLogger:
    """Collect and persist agent action logs for one run session."""

    def __init__(self, log_file: str = "system_log.json") -> None:
        """Create a logger with a fresh timestamp-based session ID."""
        self.log_file = log_file  # Store the JSON filename where all logs will be saved.
        self.session_id = datetime.now().strftime("session_%Y%m%d_%H%M%S")  # Generate a unique readable session ID.
        self.logs = []  # Start with an empty list for the current session's log entries.

    def log(self, agent_name, action, status, details="", duration_ms=0) -> None:
        """Record one agent action and save it immediately."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Capture the current time for this log entry.
        entry = {  # Build the structured log entry as a dictionary.
            "session_id": self.session_id,  # Include the current session ID on every entry.
            "timestamp": timestamp,  # Include the exact time this action was logged.
            "agent_name": agent_name,  # Store which agent performed the action.
            "action": action,  # Store what the agent tried to do.
            "status": status,  # Store whether the action succeeded or failed.
            "details": details,  # Store extra context about the action.
            "duration_ms": duration_ms,  # Store how long the action took in milliseconds.
        }

        self.logs.append(entry)  # Add the new entry to the current session's in-memory logs.
        self.save()  # Persist the logs immediately so progress is not lost after each action.
        print(f"[{agent_name}] {action} → {status} ({duration_ms}ms)")  # Print a readable status line for the user.

    def log_error(self, agent_name, action, error_message) -> None:
        """Record an error action using the standard error status."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Capture the current time for this error entry.
        entry = {  # Build the structured error log entry as a dictionary.
            "session_id": self.session_id,  # Include the current session ID on the error entry.
            "timestamp": timestamp,  # Include the exact time this error was logged.
            "agent_name": agent_name,  # Store which agent had the error.
            "action": action,  # Store what the agent was trying to do.
            "status": "ERROR",  # Store the fixed error status required for error logs.
            "details": error_message,  # Store the error message as the entry details.
            "duration_ms": 0,  # Store zero duration because this helper does not receive timing information.
        }

        self.logs.append(entry)  # Add the error entry to the current session's in-memory logs.
        self.save()  # Persist the error immediately so it can be debugged even if the run stops.
        print(f"[{agent_name}] {action} → ERROR: {error_message}")  # Print an error-focused line with the message.

    def save(self) -> None:
        """Append the current session logs to the JSON log file."""
        log_path = Path(self.log_file)  # Convert the configured filename into a Path object.
        existing_logs = []  # Start with no previous logs in case the file does not exist yet.

        if log_path.exists():  # Only read the file when it already exists.
            with log_path.open("r", encoding="utf-8") as file:  # Open the existing JSON file for reading.
                existing_logs = json.load(file)  # Load all previously saved log entries.

        other_session_logs = [  # Keep old entries that are not from this current session.
            entry for entry in existing_logs if entry.get("session_id") != self.session_id
        ]
        all_logs = other_session_logs + self.logs  # Combine old sessions with the latest current session state.

        with log_path.open("w", encoding="utf-8") as file:  # Open the JSON file for writing the full log history.
            json.dump(all_logs, file, indent=2)  # Save readable formatted JSON back to disk.

    def print_session_summary(self) -> None:
        """Print a readable summary for the current session."""
        total_steps = len(self.logs)  # Count every action logged during this session.
        successful = sum(1 for entry in self.logs if entry["status"] == "SUCCESS")  # Count successful log entries.
        errors = sum(1 for entry in self.logs if entry["status"] == "ERROR")  # Count error log entries.
        total_duration = sum(entry["duration_ms"] for entry in self.logs)  # Add all durations for the session.

        print("==========================================")  # Print the top summary border.
        print("SESSION SUMMARY")  # Print the summary title.
        print(f"Session ID  : {self.session_id}")  # Print the generated session ID.
        print(f"Total steps : {total_steps}")  # Print how many steps were logged.
        print(f"Successful  : {successful}")  # Print how many steps succeeded.
        print(f"Errors      : {errors}")  # Print how many steps failed.
        print(f"Duration    : {total_duration:,}ms total")  # Print the total duration with comma formatting.
        print("==========================================")  # Print the bottom summary border.


if __name__ == "__main__":  # Run this demo only when the file is executed directly.
    logger = SystemLogger()  # Create a logger that writes to the default system_log.json file.
    logger.log("analyzer", "analyze_file", "SUCCESS", "Analyzed sales.csv - 50 rows, 8 columns", 245)  # Log a fake success.
    logger.log("builder", "build_prompt", "SUCCESS", "Created unit test prompt", 180)  # Log another fake success.
    logger.log_error("tester", "run_tests", "pytest failed with 1 assertion error")  # Log one fake error.
    logger.log("reporter", "write_report", "SUCCESS", "Saved test summary report", 820)  # Log a final fake success.
    logger.print_session_summary()  # Print the summary for the four fake actions.
