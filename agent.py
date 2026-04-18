import ast  # Import ast so we can validate generated Python syntax safely.
import os  # Import os to read environment variables and file path details.

from anthropic import Anthropic  # Import Anthropic client to call Claude API.

from analyzer import analyze_function  # Import step-1 analyzer helper function.
from prompt_builder import build_prompt  # Import step-2 prompt builder helper function.


def _strip_code_fences(text: str) -> str:
    # Define a helper that removes markdown code fence lines before saving files.
    cleaned_lines = []
    # Create a list that will collect only lines we want to keep.
    for line in text.splitlines():
        # Loop through each line from Claude's raw response.
        if line.strip().startswith("```"):
            # Skip any line that starts with a markdown code fence marker.
            continue
        # Continue to next line without adding this fence line.
        cleaned_lines.append(line)
        # Keep normal lines as part of the Python test file content.
    return "\n".join(cleaned_lines).strip() + "\n"
    # Return cleaned content with one trailing newline for valid file formatting.


def generate_tests(file_path: str, function_name: str) -> None:
    # Define the main function that generates and saves pytest tests for one function.
    function_info = analyze_function(file_path, function_name)
    # Step 1: analyze the target function and extract metadata dictionary fields.

    module_name = os.path.splitext(os.path.basename(file_path))[0]
    # Derive the module name from the file path (for example, math_utils.py -> math_utils).
    function_info["module"] = module_name
    # Add the module name into function_info so build_prompt can use the correct import line.

    prompt = build_prompt(function_info)
    # Step 2: build the full prompt string to send to Claude.

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    # Read the Anthropic API key from environment variables as requested.
    if not api_key:
        # Validate that we actually have an API key before making API calls.
        raise ValueError("ANTHROPIC_API_KEY is not set")
        # Stop execution with a clear error if the key is missing.

    client = Anthropic(api_key=api_key)
    # Create an Anthropic client instance using the retrieved API key.

    output_file = f"test_{function_name}.py"
    # Build the output filename in the exact requested format.
    message_text = prompt
    # Store the current message content; this may be updated with retry error feedback.

    for attempt in range(1, 4):
        # Step 6: run up to 3 total attempts to get syntactically valid test code.
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4000,
            messages=[{"role": "user", "content": message_text}],
        )
        # Step 3: call Claude with the current prompt or retry-fix instruction.

        generated_text = ""
        # Prepare an empty string for collected text blocks from Claude's response.
        for block in response.content:
            # Loop through returned content blocks (Claude can return multiple blocks).
            if getattr(block, "type", None) == "text":
                # Keep only plain text blocks that contain code output.
                generated_text += block.text
                # Append each text block into one final response string.

        cleaned_code = _strip_code_fences(generated_text)
        # Step 5: remove markdown code fence lines from Claude's returned text.

        with open(output_file, "w", encoding="utf-8") as file:
            # Open the output test file in write mode using UTF-8.
            file.write(cleaned_code)
            # Step 4: save Claude's cleaned response as test_{function_name}.py.

        try:
            # Try parsing the generated file content to detect syntax errors immediately.
            ast.parse(cleaned_code)
            # Parse succeeds only if the generated Python code has valid syntax.
            print(f"Test file saved: {output_file}")
            # Step 7: print the required success message when generation is valid.
            return
            # Exit early because we have successfully generated a valid file.
        except SyntaxError as error:
            # Handle invalid Python syntax by preparing a correction retry prompt.
            if attempt == 3:
                # If this was the third and final attempt, stop retrying.
                print("Could not generate valid tests after 3 attempts")
                # Print the required failure message after all retries fail.
                return
                # Exit function because no attempts remain.
            message_text = (
                f"{prompt}\n\n"
                f"Your previous output had invalid Python syntax.\n"
                f"Fix this error: {error}\n"
                f"Return only valid Python code."
            )
            # Send the original prompt plus required error feedback for the next attempt.


if __name__ == "__main__":
    # Run this block only when agent.py is executed directly as a script.
    try:
        # Wrap execution in try/except so local test runs fail gracefully with clear output.
        generate_tests("math_utils.py", "add")
        # Run the requested bottom test invocation on math_utils.py for function "add".
    except Exception as exc:
        # Catch runtime issues such as missing API key or network/API errors.
        print(f"Error: {exc}")
        # Print the error so you can quickly diagnose what blocked generation.
