"""Command-line entry point for the Project 3 multi-agent system."""

import argparse  # Import argparse so command-line file and PDF arguments can be parsed.

from orchestrator import Orchestrator  # Import the orchestrator that coordinates all project agents.


def parse_args():
    """Parse command-line arguments for the Project 3 pipeline."""
    parser = argparse.ArgumentParser(  # Create an argument parser for this command-line script.
        description="Run the Project 3 multi-agent unit test generation pipeline.",
    )
    parser.add_argument(  # Add the required data file argument.
        "--file",
        required=True,
        help="Path to the CSV or XLS file to analyze and test.",
    )
    parser.add_argument(  # Add the optional PDF requirements argument.
        "--pdf",
        default=None,
        help="Optional path to a PDF requirements document.",
    )
    return parser.parse_args()  # Parse and return the command-line arguments.


def main():
    """Run the full Project 3 pipeline from command-line arguments."""
    args = parse_args()  # Read the user's command-line arguments.
    print("==========================================")  # Print the top application header border.
    print("UNIT TEST GENERATION AGENT - PROJECT 3")  # Print the project name header.
    print("Multi-Agent Orchestration System")  # Print the system description header.
    print("==========================================")  # Print the bottom application header border.
    print(f"Processing file: {args.file}")  # Print which CSV or XLS file will be processed.

    if args.pdf:  # Check whether the user provided a PDF requirements document.
        print(f"Using PDF requirements document: {args.pdf}")  # Print the PDF path when one is provided.
    else:  # Handle the case where no PDF requirements document was provided.
        print("No PDF requirements document provided")  # Print that the pipeline will run without PDF rules.

    orchestrator = Orchestrator()  # Create the orchestrator that owns all multi-agent pipeline steps.
    result = orchestrator.run(args.file, args.pdf)  # Run the pipeline with the requested file and optional PDF.

    if result is None:  # Check whether the pipeline failed at any step.
        print("Pipeline failed - check system_log.json")  # Tell the user where to inspect detailed logs.
    else:  # Handle the successful pipeline case.
        print("Pipeline complete successfully")  # Print the requested success message.


if __name__ == "__main__":  # Run main only when this file is executed directly.
    main()  # Start the command-line entry point.
