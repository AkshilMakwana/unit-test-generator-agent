import json  # Import json so we can read and write structured log data.
from collections import Counter  # Import Counter to compute the most common rejection reason.
from datetime import datetime  # Import datetime to timestamp each human decision.
from typing import Optional  # Import Optional for optional start_date typing on print_summary.
from pathlib import Path  # Import Path for simple cross-platform file handling.


def _normalize_decision_label(label: str) -> str:
    # Define a helper that maps similar decision words to one canonical form.
    text = (label or "").strip().upper()
    # Convert the input label to a clean uppercase string for consistent matching.
    if text in {"APPROVE", "APPROVED"}:
        # Treat APPROVE and APPROVED as the same decision category.
        return "APPROVED"
        # Return canonical approved label.
    if text in {"REVIEW", "REVIEWED"}:
        # Treat REVIEW variants as one category.
        return "REVIEW"
        # Return canonical review label.
    if text in {"REJECT", "REJECTED"}:
        # Treat REJECT and REJECTED as the same decision category.
        return "REJECTED"
        # Return canonical rejected label.
    return text
    # Return the original normalized text if it does not match known aliases.


def _is_agreement(recommendation: str, decision: str) -> bool:
    # Define a helper that checks whether agent recommendation matches human decision.
    rec = _normalize_decision_label(recommendation)
    # Normalize the agent recommendation string into a canonical form.
    dec = _normalize_decision_label(decision)
    # Normalize the human decision string into a canonical form.
    if rec == "APPROVED" and dec == "APPROVED":
        # Compare approved recommendation with approved human decision.
        return True
        # Return agreement when both represent approval.
    if rec == "REVIEW" and dec == "REVIEW":
        # Compare review recommendation with review human decision.
        return True
        # Return agreement when both represent review.
    if rec == "REJECTED" and dec == "REJECTED":
        # Compare rejected recommendation with rejected human decision.
        return True
        # Return agreement when both represent rejection.
    return False
    # Return disagreement for all other combinations.


def log_decision(
    function_name: str,
    file_path: str,
    recommendation: str,
    decision: str,
    confidence_score: float,
    override: bool,
    reason: str,
) -> None:
    # Define the main logging function with all requested input fields.
    log_path = Path("feedback_log.json")
    # Point to the JSON log file name requested by the project.

    if log_path.exists():
        # Check whether the log file already exists before reading.
        with log_path.open("r", encoding="utf-8") as file:
            # Open existing log file in read mode.
            existing_data = json.load(file)
            # Parse existing JSON content into Python objects.
        if not isinstance(existing_data, list):
            # Guard against malformed logs that are not list-shaped.
            existing_data = []
            # Reset to an empty list so appending entries still works safely.
    else:
        # Handle first-run case where no log file exists yet.
        existing_data = []
        # Start with an empty list that will become the new JSON log.

    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "function_name": function_name,
        "file_path": file_path,
        "agent_recommendation": recommendation,
        "human_decision": decision,
        "confidence_score": float(confidence_score),
        "agreement": _is_agreement(recommendation, decision),
        "override": bool(override),
        "reason": reason,
    }
    # Build one structured log entry matching the requested schema.

    existing_data.append(entry)
    # Add the new entry to the end of the historical log list.

    with log_path.open("w", encoding="utf-8") as file:
        # Open the log file in write mode to save updated history.
        json.dump(existing_data, file, indent=2)
        # Write all log entries as pretty-printed JSON.

    print("Decision logged.")
    # Print the confirmation message required by the prompt.


def print_summary(start_date: Optional[str] = None) -> None:
    # Define a reporting function that prints aggregate decision statistics.
    # Optional start_date limits counts to entries on or after that calendar day (YYYY-MM-DD).
    log_path = Path("feedback_log.json")
    # Point to the decision log file used by log_decision.
    if not log_path.exists():
        # Check if there is any log data available to summarize.
        print("No feedback_log.json found.")
        # Inform the user that summary cannot be computed yet.
        return
        # Exit early because no log file exists.

    with log_path.open("r", encoding="utf-8") as file:
        # Open the existing log file for reading.
        entries = json.load(file)
        # Load all historical decision entries from JSON.
    if not isinstance(entries, list):
        # Validate expected log structure before computing metrics.
        print("feedback_log.json is invalid.")
        # Inform the user that the log format cannot be summarized.
        return
        # Exit early because data shape is not what we expect.

    if start_date is not None:
        # Branch: user asked to restrict the summary to a date range starting at start_date.
        filter_start = datetime.strptime(start_date, "%Y-%m-%d").date()
        # Parse the cutoff date string into a date object for comparison with entry timestamps.
        filtered_entries = []
        # Prepare a new list that will hold only entries on or after filter_start.
        for item in entries:
            # Walk every raw log entry when building the filtered subset.
            ts = str(item.get("timestamp", ""))
            # Read the stored timestamp string (format YYYY-MM-DD HH:MM:SS) from the entry.
            if len(ts) < 10:
                # Skip entries whose timestamp is too short to contain a full YYYY-MM-DD prefix.
                continue
                # Move on without counting this row toward the filtered summary.
            try:
                # Begin parsing the calendar date portion of the timestamp safely.
                entry_date = datetime.strptime(ts[:10], "%Y-%m-%d").date()
                # Convert the first ten characters of the timestamp into a date object.
            except ValueError:
                # Handle malformed timestamps that do not match the expected date format.
                continue
                # Ignore unparseable rows so they do not skew filtered statistics.
            if entry_date >= filter_start:
                # Keep entries whose decision date is the cutoff day or later.
                filtered_entries.append(item)
                # Add this entry to the in-range list used for counting.
        entries = filtered_entries
        # Replace the full history with only the entries that satisfy the date filter.

    if start_date is None:
        # Branch: no filter was requested, so describe the range as all stored decisions.
        print("Date filter: all dates (no start date specified)")
        # Tell the user the summary includes every logged decision regardless of date.
    else:
        # Branch: a filter was applied, so echo the inclusive lower bound of the range.
        print(f"Date filter: from {start_date} onward (inclusive)")
        # Tell the user only decisions on or after this YYYY-MM-DD are included in the counts.

    total = len(entries)
    # Count total number of logged decisions (after optional date filtering).
    approved = 0
    # Initialize approved decision counter.
    rejected = 0
    # Initialize rejected decision counter.
    overridden = 0
    # Initialize overridden decision counter.
    agreement_count = 0
    # Initialize counter for matches between agent and human decisions.
    rejection_reasons = []
    # Initialize a list to collect rejection/override reasons for frequency analysis.

    for item in entries:
        # Iterate through each recorded decision entry.
        decision = _normalize_decision_label(str(item.get("human_decision", "")))
        # Normalize human decision label for consistent counting.
        if decision == "APPROVED":
            # Detect approved decisions.
            approved += 1
            # Increase approved counter.
        if decision == "REJECTED":
            # Detect rejected decisions.
            rejected += 1
            # Increase rejected counter.
        if bool(item.get("override", False)):
            # Detect entries marked as overridden by a human.
            overridden += 1
            # Increase overridden counter.
        if bool(item.get("agreement", False)):
            # Detect entries where recommendation matched human decision.
            agreement_count += 1
            # Increase agreement counter.
        reason = str(item.get("reason", "")).strip()
        # Read and clean reason text from each entry.
        if reason:
            # Include only non-empty reasons in reason-frequency analysis.
            rejection_reasons.append(reason.lower())
            # Append lowercase reason so similar reasons group together.

    agreement_rate = (agreement_count / total * 100) if total > 0 else 0.0
    # Divide agreements by total to get a fraction, scale to percent, or zero if no rows.
    most_common_reason = (
        Counter(rejection_reasons).most_common(1)[0][0]
        # Build frequency counts and read the text of the single most common reason.
        if rejection_reasons
        # Only call most_common when at least one reason exists to avoid index errors.
        else "none"
        # Use a readable placeholder when no rejection reasons were collected.
    )
    # Assign the modal reason string (or 'none') for the final summary line.

    print(f"Total decisions: {total}")
    # Emit the headline count of decisions included in this summary.
    print(f"Approved: {approved}")
    # Emit how many normalized human decisions were approvals.
    print(f"Rejected: {rejected}")
    # Emit how many normalized human decisions were rejections.
    print(f"Overridden: {overridden}")
    # Emit how many entries had the override flag set to true.
    print(f"Agent agreement rate: {agreement_rate:.0f}%")
    # Emit the agreement percentage with no decimal places for readability.
    print(f"Most common rejection reason: {most_common_reason}")
    # Emit the lowercase reason that appeared most often across logged entries.
