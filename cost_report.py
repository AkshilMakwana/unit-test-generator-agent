"""Summarize estimated API spend from human decision logs (Project 2)."""

import json  # Deserialize feedback_log.json entries produced by feedback_logger.log_decision.

from pathlib import Path  # Resolve log path relative to this module for portable execution.

from feedback_logger import _normalize_decision_label  # Reuse canonical decision strings identical to logging semantics.


# Hardcoded Anthropic-style averages because historical logs omit per-run token usage fields.
INPUT_TOKENS_AVG = 1750  # Typical prompt token volume attributed to analyzer plus prompt_builder payloads.

OUTPUT_TOKENS_AVG = 2200  # Typical completion token volume for a full pytest module response.

# Pricing matches agent.generate_tests: dollars per token (input cheaper than output).
INPUT_RATE_PER_TOKEN = 0.000003  # Multiply input tokens by this micro-dollar rate before summing output costs.

OUTPUT_RATE_PER_TOKEN = 0.000015  # Multiply output tokens by this higher completion rate per token.

# Single blended estimate for every CLI/recommender invocation regardless of approval outcome.
COST_PER_RUN = (INPUT_TOKENS_AVG * INPUT_RATE_PER_TOKEN) + (OUTPUT_TOKENS_AVG * OUTPUT_RATE_PER_TOKEN)


def generate_cost_report() -> None:
    """Load feedback_log.json and print a human-readable cost rollup with business framing."""

    log_path = Path(__file__).resolve().parent / "feedback_log.json"  # Anchor logs beside cost_report.py in project root.

    if not log_path.is_file():  # Abort early when no historical decisions exist yet to avoid crashing callers.

        print("No feedback_log.json found — run the approval pipeline before generating a cost report.")
        # Inform operators clearly instead of raising so automation scripts exit zero when logs missing.

        return  # Stop execution because required input file is absent from disk.

    with log_path.open("r", encoding="utf-8") as log_file:  # Read UTF-8 JSON array appended over multiple sessions.

        entries = json.load(log_file)  # Parse entire decision history into Python list structures.

    if not isinstance(entries, list):  # Guard against corrupted logs that are not list-shaped JSON.

        print("feedback_log.json is not a JSON array — cannot summarize costs.")
        # Surface malformed logs distinctly from missing-file scenario above.

        return  # Avoid iterating invalid structures that would raise downstream exceptions.

    total_runs = len(entries)  # Count every logged human decision row as one billable agent interaction proxy.

    approved = 0  # Accumulate rows where reviewers accepted generated pytest artifacts outright.

    rejected = 0  # Accumulate rows where reviewers declined saving recommended tests.

    for entry in entries:  # Walk chronological decision records regardless of dataset era (legacy Python vs CSV).

        decision = _normalize_decision_label(str(entry.get("human_decision", "")))  # Map aliases onto canonical tokens.

        if decision in {"APPROVED", "OVERRIDE"}:  # Treat explicit approvals plus overrides as successful acceptance buckets.

            approved += 1  # Increment acceptance tally because reviewer kept Claude output on disk.

        elif decision == "REJECTED":  # Isolate negative outcomes separately for rejection-cost attribution.

            rejected += 1  # Increment rejection tally mirroring approval_gate rejection pathway counts.

        else:  # Capture REVIEW or unexpected tokens without double-counting approved/rejected buckets incorrectly.

            pass  # Ignore ambiguous rows so totals remain transparently derived from primary buckets only.

    csv_runs = sum(  # Count dataset-oriented sessions via simple filename heuristic after CSV migration.

        1

        for entry in entries

        if str(entry.get("file_path", "")).lower().endswith(".csv")

    )
    # Restrict CSV-specific averages to files explicitly ending with .csv extension text.

    approved_cost = approved * COST_PER_RUN  # Scale acceptance volume by uniform per-run estimate from token math.

    rejected_cost = rejected * COST_PER_RUN  # Scale rejection volume equally because API spend precedes human verdict.

    total_cost = approved_cost + rejected_cost  # Combine both cohorts into aggregate dollar exposure estimate.

    avg_cost_csv = COST_PER_RUN if csv_runs > 0 else 0.0  # Each CSV session assumes one agent call so average equals blended rate.

    issues_hint = rejected  # Proxy “issues caught” using rejection frequency because reasons vary widely per reviewer.

    cost_per_issue = total_cost / issues_hint if issues_hint > 0 else 0.0  # Derive rough economics per flagged rejection.

    # --- stdout formatting mirrors stakeholder template spacing for executive skim readability ---

    print()  # Leading blank line separates shell prompt clutter from boxed banner output below.

    print("  ==========================================")  # Print top decorative border exactly two-space indented.

    print("  COST SUMMARY REPORT")  # Emit fixed title line matching requested capitalization pattern.

    print("  Unit Test Generation Agent - Project 2")  # Clarify project phase aligning with CSV/XLS migration branding.

    print("  ==========================================")  # Close header banner symmetrically for visual closure.

    print()  # Blank spacer isolating banner from numeric statistics section below.

    print(f"  Total runs logged       : {total_runs}")  # Echo exhaustive decision count sourced directly from JSON length.

    print(f"  Approved                : {approved}")  # Report aggregate approvals plus overrides once normalized earlier.

    print(f"  Rejected                : {rejected}")  # Report aggregate rejection outcomes for transparency.

    print()  # Separate decision counts from synthetic token section heading upcoming next.

    print("  TOKEN USAGE (estimated from approved runs):")  # Clarify estimates stem from defaults rather than persisted telemetry.

    print(f"  Average input tokens    : {INPUT_TOKENS_AVG:,}")  # Thousands separators improve glance legibility for token averages.

    print(f"  Average output tokens   : {OUTPUT_TOKENS_AVG:,}")  # Pair output estimate underneath input for scanning symmetry.

    print(f"  Average cost per run    : ${COST_PER_RUN:.4f}")  # Four decimals expose nuance beyond rounded marketing figures.

    print()  # Blank line introduces monetary rollups without crowding token averages above.

    print("  TOTAL COST ESTIMATE:")  # Label combined dollar section matching template uppercase emphasis style.

    print(

        f"  Approved runs cost      : ${approved_cost:.2f}  ({approved} x ${COST_PER_RUN:.4f})"

    )
    # Show multiplication breakdown tying cohort count back to derived micro-dollar rate precisely.

    print(

        f"  Rejected runs cost      : ${rejected_cost:.2f}  ({rejected} x ${COST_PER_RUN:.4f})"

    )
    # Mirror approved math so finance reviewers reconcile partial totals intuitively.

    print(f"  Total API cost          : ${total_cost:.2f}")  # Sum partial estimates into headline budget figure.

    print()  # Insert whitespace before dataset-specific CSV subsection requested next.

    print("  COST BY FILE TYPE:")  # Transition heading describing extension-focused breakout metrics below.

    print(f"  CSV files tested        : {csv_runs}")  # Enumerate CSV-backed experiments inferred purely from suffix checks.

    print(f"  Average cost per CSV    : ${avg_cost_csv:.4f}")  # Spread aggregate spend across CSV rows heuristically when nonzero.

    print()  # Separate finance metrics from qualitative business narrative closing remarks.

    print("  BUSINESS VALUE:")  # Begin qualitative justification section still aligned left template indentation.

    print(

        f"  Data quality issues caught : estimated from rejection reasons (~{issues_hint} rejections logged)"

    )
    # Tie qualitative statement to concrete rejection tally for credibility without parsing free-text reasons deeply.

    print(

        f"  Cost per issue found       : ${cost_per_issue:.4f} per file"

        if issues_hint > 0

        else "  Cost per issue found       : n/a (no rejections logged)"

    )
    # Avoid division-by-zero messaging while still printing intuitive dollars-per-issue when data exists.

    print("  Manual review time saved   : ~30 mins per file")  # Static operational assumption supplied by product brief.

    print()  # Blank spacer before closing banner mirroring opening aesthetics.

    print("  ==========================================")  # Print symmetrical footer border completing executive summary box.


if __name__ == "__main__":
    # Allow running `python cost_report.py` to dump report immediately without extra orchestration glue.

    generate_cost_report()  # Invoke summary printer when module executes as top-level script entry point.

