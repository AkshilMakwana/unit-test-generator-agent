import ast  # Import ast so syntax validation mirrors Python's official grammar checks via ast.parse.

import os  # Import os to fetch ANTHROPIC_API_KEY from the runtime environment securely.

from pathlib import Path  # Import Path so output filenames resolve beside the dataset deterministically.

from anthropic import Anthropic  # Import Anthropic SDK client factory used for Claude Messages API calls.

from analyzer import analyze_data_file  # Import tabular profiler feeding structured stats into downstream prompting.

from prompt_builder import build_prompt  # Import prompt composer translating analyzer dicts into Claude instructions.


def _strip_code_fences(text: str) -> str:
    """Remove Markdown fence lines so saved modules contain pure Python."""

    cleaned_lines = []  # Accumulate retained lines while skipping Markdown delimiter noise.

    for line in text.splitlines():  # Iterate raw Claude output without preserving trailing newline semantics yet.

        if line.strip().startswith("```"):  # Detect Markdown code fences regardless of indentation amount.

            continue  # Omit fence markers entirely because pytest files cannot execute Markdown tokens.

        cleaned_lines.append(line)  # Preserve substantive Python or blank contributor lines verbatim.

    return "\n".join(cleaned_lines).strip() + "\n"  # Normalize trailing newline expectations for editors and parsers.


def generate_tests(file_path: str) -> str:
    """Analyze a CSV/XLS workbook, prompt Claude, save pytest output, retry until syntax-valid or attempts exhausted."""

    data_path = Path(file_path)  # Normalize incoming string paths into pathlib semantics for sibling IO placement.

    analysis = analyze_data_file(str(data_path.resolve()))  # Step 1: profile dataframe columns via shared analyzer utility.

    prompt = build_prompt(analysis)  # Step 2: convert profiling dictionary into Claude-ready narrative instructions.

    api_key = os.environ.get("ANTHROPIC_API_KEY")  # Fetch API secret ahead of Claude invocation per security requirements.

    if not api_key:  # Explicit guard avoids ambiguous HTTP failures later during Messages POST attempts.

        raise ValueError("ANTHROPIC_API_KEY is not set")  # Abort fast when deployment forgot secrets injection.

    client = Anthropic(api_key=api_key)  # Instantiate authenticated SDK wrapper targeting Claude endpoints.

    stem = data_path.stem  # Extract filename stem like sales from sales.csv for deterministic pytest filenames.

    output_path = data_path.resolve().parent / f"test_{stem}.py"  # Step 6 naming rule co-locates tests beside datasets.

    message_text = prompt  # Seed conversation text; retries swap in remediation guidance appended below original brief.

    total_input_tokens = 0  # Aggregate billed prompt tokens across every Claude invocation for transparency.

    total_output_tokens = 0  # Aggregate completion tokens similarly because pricing splits input versus output usage.

    cleaned_code = ""  # Track latest sanitized Python attempt so parsing logic references consistent memory.

    for attempt in range(1, 4):  # Step 7 implements capped retry ladder with inclusive upper bound three attempts total.

        print(f"Attempt {attempt}")  # Surface iteration visibility whenever stdout captures automation telemetry.

        response = client.messages.create(  # Step 3 issues synchronous Messages API request honoring Anthropic schemas.

            model="claude-sonnet-4-6",  # Honor explicitly requested flagship snapshot identifier per project brief.

            max_tokens=4000,  # Match user's ceiling balancing verbosity versus truncation risk.

            messages=[{"role": "user", "content": message_text}],  # Supply fresh user payload each retry iteration.

        )
        # Response envelope bundles multimodal blocks plus usage counters consumed below.

        usage = getattr(response, "usage", None)  # Defensively fetch usage metadata across SDK variants.

        if usage is not None:  # Skip accumulation only when SDK omits counters unexpectedly.

            total_input_tokens += getattr(usage, "input_tokens", 0)  # Prefer Anthropic's canonical prompt token counter field.

            total_output_tokens += getattr(usage, "output_tokens", 0)  # Prefer canonical completion token counter field.

        generated_text = ""  # Accumulator merges sequential text blocks because Claude may chunk replies.

        for block in response.content:  # Walk polymorphic content list emitted by Claude responses API.

            if getattr(block, "type", None) == "text":  # Restrict concatenation strictly to textual segments.

                generated_text += block.text  # Append decoded assistant prose destined for stripping logic.

        cleaned_code = _strip_code_fences(generated_text)  # Step 4 extracts assistant prose while Step 5 strips Markdown fences.

        output_path.write_text(cleaned_code, encoding="utf-8")  # Step 6 persists attempts beside the workbook for pytest pickup.

        try:  # Isolate grammar validation so SyntaxError triggers remediation instead of crashing the orchestrator.

            ast.parse(cleaned_code)  # Step 7 validates syntax immediately via ast.parse before declaring mission success.

            input_cost_component = total_input_tokens * 0.000003  # Multiply accumulated prompt tokens by $3 per million tokens.

            output_cost_component = total_output_tokens * 0.000015  # Multiply completion tokens by $15 per million tokens.

            total_cost = input_cost_component + output_cost_component  # Sum partial dollar estimates into single scalar.

            token_summary = (
                f"Tokens used: {total_input_tokens} in, {total_output_tokens} out | Cost: ${total_cost:.4f}"
            )
            print(token_summary)  # Step 8 prints aggregated billing telemetry using mandated formatting template string.

            print(f"Test file saved: test_{stem}.py")  # Step 9 announces basename-only success mirroring exemplar wording.

            return str(output_path.resolve())  # Return absolute filesystem location so callers chain workflows reliably.

        except SyntaxError as syntax_error:  # Capture structured compiler diagnostics for iterative remediation prompts.

            if attempt == 3:  # Exhaustion branch fires once final attempt still violates grammar constraints.

                input_cost_component = total_input_tokens * 0.000003  # Recompute economics even when failing after retries.

                output_cost_component = total_output_tokens * 0.000015  # Mirror successful-path accounting completeness.

                total_cost = input_cost_component + output_cost_component  # Provide transparency despite Syntax failure.

                failure_token_summary = (
                    f"Tokens used: {total_input_tokens} in, {total_output_tokens} out | Cost: ${total_cost:.4f}"
                )
                print(failure_token_summary)  # Still disclose spend because retries consumed billable tokens anyway.

                failure_message = "Could not generate syntactically valid tests after 3 attempts"

                raise RuntimeError(failure_message) from syntax_error  # Preserve causal chain while signaling terminal failure distinctly.

            message_text = (  # Craft deterministic remediation payload referencing canonical brief plus diagnostics.

                f"{prompt}\n\n"  # Reiterate entire dataset QA brief so Claude retains column constraints during fixes.

                "Your previous output had invalid Python syntax.\n"  # State plainly that prior transcript broke parsing rules.

                f"Fix this error: {syntax_error}\n"  # Embed concrete SyntaxError text including lineno details when present.

                "Return only valid Python pytest code. No markdown, no explanation."  # Mirror closing constraint from prompt_builder spec.

            )
            # Loop continues automatically feeding Claude enriched correction instructions immediately.


if __name__ == "__main__":

    try:  # Mirror guard patterns preventing raw tracebacks during informal smoke executions.

        generate_tests("sample_sales.csv")  # Exercise pipeline against bundled ledger residing beside repository utilities.

    except Exception as caught_exception:  # Catch missing keys, HTTP faults, analyzer failures, or retry exhaustion uniformly.

        print(f"Error: {caught_exception}")  # Provide actionable stderr messaging during interactive troubleshooting sessions.

