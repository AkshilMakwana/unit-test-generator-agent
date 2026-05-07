"""Wrap Claude test generation as Agent 2 in the multi-agent system."""

import os  # Import os so the Anthropic API key can be read from environment variables.
import re  # Import re so generated pytest functions can be counted by name.
import time  # Import time so the agent can measure generation duration.
from pathlib import Path  # Import Path so output test filenames can be built safely.

from circuit_breaker import CircuitBreaker  # Import the safety wrapper that prevents repeated generator crashes.
from prompt_builder import build_prompt  # Import the project prompt builder that turns profiles into Claude instructions.
from system_logger import SystemLogger  # Import the logger that records every generator action to JSON.


MODEL_NAME = "claude-sonnet-4-6"  # Store the requested Claude model name in one reusable constant.
MAX_TOKENS = 4000  # Store the requested maximum output token limit in one reusable constant.
INPUT_COST_PER_TOKEN = 3.00 / 1_000_000  # Estimate Sonnet input cost at three dollars per million tokens.
OUTPUT_COST_PER_TOKEN = 15.00 / 1_000_000  # Estimate Sonnet output cost at fifteen dollars per million tokens.


def call_claude_api(prompt):
    """Send the prompt to Claude and return generated code plus usage metadata."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")  # Read the API key from the environment as requested.

    if not api_key:  # Stop early when the key is missing because the API call cannot succeed.
        raise ValueError("ANTHROPIC_API_KEY is not set")  # Raise a clear setup error for the circuit breaker to catch.

    from anthropic import Anthropic  # Import Anthropic only when needed so the module can load without the package installed.

    client = Anthropic(api_key=api_key)  # Create the Anthropic client using the configured API key.
    response = client.messages.create(  # Send one user message to Claude and wait for a complete response.
        model=MODEL_NAME,  # Use the exact model requested for this generator agent.
        max_tokens=MAX_TOKENS,  # Limit the generated pytest file to the requested token budget.
        messages=[{"role": "user", "content": prompt}],  # Pass the finished prompt as Claude's user instruction.
    )

    text_parts = []  # Collect all text blocks returned by Claude.
    for block in response.content:  # Walk each response content block from the Anthropic SDK.
        if hasattr(block, "text"):  # Keep only blocks that expose text content.
            text_parts.append(block.text)  # Add the generated text to the output list.

    generated_text = "\n".join(text_parts)  # Join all text blocks into one generated pytest module string.
    tokens_in = response.usage.input_tokens  # Read the input token count from Claude usage metadata.
    tokens_out = response.usage.output_tokens  # Read the output token count from Claude usage metadata.

    return {  # Return both the generated text and accounting information to the agent.
        "generated_text": generated_text,  # Include the raw generated text before cleanup.
        "tokens_in": tokens_in,  # Include prompt token usage.
        "tokens_out": tokens_out,  # Include completion token usage.
    }


def strip_markdown_fences(text):
    """Remove surrounding markdown code fences from Claude output."""
    cleaned = text.strip()  # Trim leading and trailing whitespace before checking for fences.

    if cleaned.startswith("```"):  # Only strip fences when Claude wrapped the answer in a markdown block.
        lines = cleaned.splitlines()  # Split the response into lines so fence lines can be removed cleanly.

        if lines and lines[0].strip().startswith("```"):  # Check whether the first line is an opening fence.
            lines = lines[1:]  # Remove the opening fence such as ```python.

        if lines and lines[-1].strip().startswith("```"):  # Check whether the final line is a closing fence.
            lines = lines[:-1]  # Remove the closing fence.

        cleaned = "\n".join(lines).strip()  # Rejoin the remaining code and trim extra blank edges.

    return cleaned + "\n"  # Return code with one final newline for normal Python file formatting.


def count_tests(generated_code):
    """Count pytest test functions in generated code."""
    return len(re.findall(r"^def test_", generated_code, flags=re.MULTILINE))  # Count top-level pytest functions.


def calculate_cost(tokens_in, tokens_out):
    """Estimate total Claude API cost from token usage."""
    return (tokens_in * INPUT_COST_PER_TOKEN) + (tokens_out * OUTPUT_COST_PER_TOKEN)  # Combine input and output costs.


class GeneratorAgent:
    """Agent 2 that turns a data profile into a pytest test file."""

    def __init__(self) -> None:
        """Create the generator agent with its safety and logging helpers."""
        self.name = "generator"  # Store the fixed name used in logs and circuit breaker messages.
        self.circuit_breaker = CircuitBreaker("generator")  # Create a circuit breaker dedicated to this agent.
        self.logger = SystemLogger()  # Create a logger for this agent's current run session.

    def run(self, data_profile, pdf_rules=None):
        """Generate pytest tests from an analyzer data profile."""
        try:  # Wrap the whole run so unexpected generator-level errors are logged instead of crashing the system.
            start_time = time.perf_counter()  # Record a high-resolution start time for duration calculation.
            file_path = data_profile["file_path"]  # Pull the source data filename from the analyzer profile.
            self.logger.log(  # Log that the generator is beginning work for this dataset.
                self.name,
                "start_generation",
                "STARTED",
                f"Generating tests for {file_path}",
            )

            prompt = build_prompt(data_profile)  # Build the base Claude prompt from the analyzer data profile.

            if pdf_rules:  # Add extra business requirements only when a PDF rules string was provided.
                prompt += (  # Append the requested requirements section to the end of the prompt.
                    "\n\nADDITIONAL BUSINESS RULES FROM REQUIREMENTS DOCUMENT:\n"
                    f"{pdf_rules}\n"
                    "Make sure to add extra tests that validate these specific rules."
                )

            api_result = self.circuit_breaker.call(call_claude_api, prompt)  # Safely call Claude through the circuit breaker.

            if api_result is None:  # Treat None as either a blocked circuit or a failed Claude call.
                self.logger.log_error(  # Record the failed generation in the system log.
                    self.name,
                    "generate_tests",
                    f"Test generation failed for {file_path}",
                )
                return None  # Stop here because no test file was generated.

            generated_code = strip_markdown_fences(api_result["generated_text"])  # Remove markdown fences from Claude output.
            test_file_path = f"test_{Path(file_path).stem}.py"  # Build the requested pytest filename from the data filename.
            Path(test_file_path).write_text(generated_code, encoding="utf-8")  # Save the generated pytest code to disk.

            test_count = count_tests(generated_code)  # Count generated pytest functions for the return summary.
            tokens_in = api_result["tokens_in"]  # Pull input token usage from the API result.
            tokens_out = api_result["tokens_out"]  # Pull output token usage from the API result.
            cost = calculate_cost(tokens_in, tokens_out)  # Estimate generation cost from token usage.
            duration_ms = int((time.perf_counter() - start_time) * 1000)  # Convert elapsed seconds into milliseconds.

            self.logger.log(  # Record successful generation with useful accounting details.
                self.name,
                "generate_tests",
                "SUCCESS",
                f"Generated {test_count} tests, cost ${cost:.4f}",
                duration_ms,
            )

            return {  # Return the requested structured generation summary.
                "test_file_path": test_file_path,  # Include the generated pytest file path.
                "test_count": test_count,  # Include the number of generated pytest functions.
                "tokens_in": tokens_in,  # Include input token usage.
                "tokens_out": tokens_out,  # Include output token usage.
                "cost": round(cost, 4),  # Include cost rounded to four decimal places.
            }

        except Exception as error:  # Catch any unexpected error from prompt building, saving, or result handling.
            self.logger.log_error(  # Record the unexpected error in the system log.
                self.name,
                "generate_tests",
                str(error),
            )
            return None  # Return None so the multi-agent system can continue safely.


if __name__ == "__main__":  # Run this test only when the file is executed directly.
    from agent_analyzer import AnalyzerAgent  # Import Agent 1 so the generator can receive a real data profile.

    analyzer_agent = AnalyzerAgent()  # Create the analyzer agent for the sample CSV.
    data_profile = analyzer_agent.run("sample_sales.csv")  # Analyze the sample sales file before generating tests.
    generator_agent = GeneratorAgent()  # Create the generator agent for Claude test generation.

    if data_profile is None:  # Stop the demo if Agent 1 could not produce a profile.
        print("Generator skipped because analyzer returned None")  # Explain why generation did not run.
    else:  # Continue only when a valid profile dictionary exists.
        result = generator_agent.run(data_profile)  # Generate pytest tests from the analyzer profile.
        print("Agent returned:")  # Print a label before showing the compact generator result.
        print(result)  # Print the generator return dictionary or None if generation failed.

    generator_agent.circuit_breaker.status()  # Print the generator circuit breaker status after the test run.
    generator_agent.logger.print_session_summary()  # Print the generator logger summary for this test session.
