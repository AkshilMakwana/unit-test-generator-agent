"""Build a natural-language prompt that asks Claude to generate pytest tests for tabular data."""

# Visual spacer keeps the module overview separated from callable definitions following PEP 8 guidance.


def build_prompt(data_analysis: dict) -> str:
    """Turn analyze_data_file output into instructions for synthesizing a pytest pandas test module."""

    # Begin extracting analyzer keys immediately because downstream prompt fragments reference each statistic repeatedly.

    file_name = data_analysis["file_path"]  # Pull the basename so the generated tests open the correct on-disk file.
    file_type = data_analysis["file_type"]  # Know whether pandas should use read_csv versus read_excel with a specific engine.
    total_rows = data_analysis["total_rows"]  # Communicate dataset height for expectations about non-empty frames.
    total_columns = data_analysis["total_columns"]  # Communicate width so tests can validate the full schema.
    columns_info = data_analysis["columns"]  # Iterate per-column diagnostics (types, bounds, categories, samples).
    duplicate_rows_reported = data_analysis["duplicate_rows"]  # Surface how many duplicated rows the analyzer already observed.
    completely_empty_reported = data_analysis["completely_empty_rows"]  # Surface blank-row faults the tests should forbid.

    if file_type == "csv":  # CSV files should stick to the user's required read_csv template.
        load_lines = f'df = pd.read_csv("{file_name}")\n'  # Match the user's required loader line without extra inline comments for Claude.
    elif file_type == "xlsx":  # Modern Excel workbooks require openpyxl as the pandas I/O engine.
        load_lines = f'df = pd.read_excel("{file_name}", engine="openpyxl")\n'  # Mirror analyze_data_file's XLSX engine without extra commentary noise.
    else:  # Legacy .xls spreadsheets still flow through pandas but use the xlrd engine instead.
        load_lines = f'df = pd.read_excel("{file_name}", engine="xlrd")\n'  # Mirror analyze_data_file's legacy XLS engine choice for faithful IO parity.

    column_sections = []  # Collect one human-readable stanza per column for the LLM context block.
    for col in columns_info:  # Walk the list of dictionaries produced by analyze_data_file in file order.
        name = col["column_name"]  # Identify the Series name that tests will reference through df[str].
        dtype = col["data_type"]  # Show pandas dtype text so Claude can pick appropriate assertions.
        null_ct = col["null_count"]  # Quantify absolute missing cells for each field.
        null_pct = col["null_percentage"]  # Provide percentage missing already rounded inside the analyzer output.
        vmin = col["min_value"]  # Numeric lower bound when applicable, otherwise None for categorical/string paths.
        vmax = col["max_value"]  # Numeric upper bound when applicable, mirroring analyzer semantics.
        tops = col["top_categories"]  # Carry modal categorical labels (may be empty for numeric columns).
        samples = col["sample_values"]  # Offer illustrative literals useful when drafting parameterized expectations.
        is_num = col["is_numeric"]  # Flag quantitative columns needing range-focused assertions.
        is_cat = col["is_categorical"]  # Flag categorical/text columns needing membership assertions.

        section_lines = [
            f'  - Column "{name}":',  # Begin an indented bullet describing this dataframe column.
            f"      pandas dtype: {dtype}",  # Communicate inferred dtype strings such as float64 or object.
            f"      null_count: {null_ct}",  # Encode missing-value totals exactly as analyzer computed them.
            f"      null_percentage: {null_pct}",  # Encode missing percentages with consistent rounding context.
            f"      min_value: {vmin}",  # Share numeric minimums or literal None when undefined for non-numeric fields.
            f"      max_value: {vmax}",  # Share numeric maximums or None placeholders for categorical-like columns.
            f"      top_categories (most frequent labels, may be empty): {tops}",  # Provide modal strings for whitelist-style checks.
            f"      sample_values (examples): {samples}",  # Offer concrete literals so pytest expectations stay grounded.
            f"      flags - is_numeric={is_num}, is_categorical={is_cat}",  # Encode analyzer hints guiding happy-path categorization.
        ]
        column_sections.append("\n".join(section_lines))  # Flatten each column subsection before joining later blocks.

    columns_block = "\n\n".join(column_sections)  # Separate distinct column narratives with blank lines for readability.

    prompt = (
        "You are an expert Python automation engineer helping validate a rectangular dataset with pytest and pandas.\n\n"
        # Establish Claude's persona plus domain focus before diving into specifics.
        "TASK:\n"
        # Label the upcoming imperative instructions block so Claude parses hierarchy cleanly.
        "Write a complete pytest test file that validates the supplied dataset after loading it from disk.\n\n"
        # Demand an entire module rather than snippets so downstream tooling can save one file.
        "STRUCTURAL REQUIREMENTS FOR THE GENERATED FILE:\n"
        # Separate boilerplate mandates from behavioral testing bullets.
        '1. Start the file exactly with:\n'
        # Mirror the user's insistence that pandas appears before anything else.
        "import pandas as pd\n\n"
        # Satisfy the literal import constraint without introducing unrelated imports unless strictly necessary.
        "2. Immediately after imports, load the dataset using this exact pattern (keep the quoted filename unchanged):\n"
        # Tie loader lines to the dataset basename injected earlier so paths stay deterministic.
        f"{load_lines.strip()}\n\n"
        # Ensure newline separation between loader code and forthcoming pytest functions per PEP 8 readability.
        "3. Implement pytest functions (prefer descriptive names such as test_* grouped by scenario).\n\n"
        # Ask for idiomatic pytest naming without prescribing exact identifiers beyond test_* convention.
        "COVERAGE YOU MUST IMPLEMENT - FOR EVERY COLUMN:\n\n"
        # Preface grouped requirement sections covering happy path, exceptions, and edges per column collectively.
        "HAPPY PATH tests:\n"
        # Positive assertions verifying nominal behaviors Claude should prioritize before negative checks.
        "- Assert the dataframe loaded successfully (no exceptions) AND len(df) > 0.\n"
        # Satisfy non-empty dataframe stipulation paired with successful ingestion semantics.
        "- Assert df.columns contains exactly these names in order:\n"
        # Demand positional awareness through enumeration pulled dynamically below.
        f"  [{', '.join(repr(c['column_name']) for c in columns_info)}]\n"
        # Serialize Python repr strings so commas/quotes remain explicit inside the prompt body.
        "- For each column flagged is_numeric=true in the metadata below: assert every non-null value lies between "
        # Continue the numeric bound sentence on the next line because the instruction string is long.
        "that column's min_value and max_value (inclusive). Skip bounds assertions when min/max are None.\n"
        # Tie numeric ranges directly to analyzer-supplied bounds rather than invented thresholds.
        "- For each column flagged is_categorical=true: assert every non-null value is in the allowed set derived "
        # Continue categorical instructions so Claude receives one coherent bullet without awkward wrapping artifacts.
        "from top_categories PLUS any additional distinct values implied by sample_values (union them before deduping).\n"
        # Provide deterministic guidance for categorical membership checks grounded in analyzer signals.

        "\nEXCEPTION / BAD DATA tests:\n"
        # Negative-path assertions highlighting dirty-data constraints supplied by the user brief.
        "- For EACH column individually: assert null_percentage strictly stays below 5% "
        # Split the null-threshold bullet across two literals to keep each source line comfortably short.
        "(compute (df[col].isna().sum() / len(df)) * 100).\n"
        # Encode per-column null ceilings consistent with QA expectations even when metadata disagrees transiently.
        "- Assert df.duplicated().sum() == 0 (zero duplicate rows).\n"
        # Demand duplicate freedom regardless of analyzer duplicate_rows preview which documents existing faults.
        '- For EVERY numeric column whose lowercase name contains "amount" OR "price": '
        # Pair the monetary substring rule with its non-negative assertion clause on the following line.
        "assert all non-null values are >= 0 (no negatives).\n"
        # Catch monetary leakage specifically via substring detection per instructions.
        '- For EVERY numeric column whose lowercase name contains "quantity" OR "count": '
        # Pair the quantity substring rule with strict positivity expectations on the following line.
        "assert all non-null values are strictly > 0 (never zero or negative).\n"
        # Encode quantity/count sanitation expectations separately from generic numeric ranges.

        "\nEDGE CASE tests:\n"
        # Boundary-focused assertions guarding structural cleanliness beyond pure column stats.
        "- Assert there are zero completely empty rows: not df.isna().all(axis=1).any().\n"
        # Mirror analyzer semantics forbidding blank rows spanning every column simultaneously.
        '- For EVERY column whose lowercase name contains "date": '
        # Continue date-format validation guidance referencing regex structure emitted for Claude verbatim.
        "assert non-null entries match YYYY-MM-DD via regex ^\\d{4}-\\d{2}-\\d{2}$ after converting with astype(str).\n"
        # Provide deterministic pattern enforcement only where temporal semantics appear in column naming.
        '- For EVERY column whose lowercase name equals "id" OR ends with "_id" OR contains "order_id": '
        # Continue uniqueness guidance tying pandas nunique semantics to duplicate detection expectations.
        "assert df[col].nunique(dropna=True) == df[col].notna().sum() (no duplicated IDs among present rows).\n"
        # Encode uniqueness guarantees on identifier-like columns identified through lightweight heuristics.
        "- For EVERY column flagged is_categorical=true: assert "
        # Demand Boolean reductions over trimmed comparisons so whitespace regressions surface deterministically.
        "(df[col].dropna().astype(str) == df[col].dropna().astype(str).str.strip()).all() "
        "(no leading/trailing whitespace on textual categorical cells).\n"
        # Guarantee textual cleanliness using pandas string accessors applied only on non-null rows.

        "\nCONTEXT FROM AUTOMATED ANALYSIS (GROUND TRUTH FOR COLUMN STATS):\n"
        # Transition into injected empirical facts Claude must cite while drafting thresholds/tests.
        f'- Dataset file name (basename): "{file_name}"\n'
        # Echo basename explicitly because pytest path references rely on this literal token.
        f"- Detected file_type from ingestion pipeline: {file_type}\n"
        # Clarify csv versus excel subtype so Claude chooses consistent loader reasoning if extending snippets.
        f"- Reported total_rows: {total_rows}\n"
        # Reinforce dataset row cardinality drawn straight from analyzer totals.
        f"- Reported total_columns: {total_columns}\n"
        # Reinforce dataset column cardinality mirroring analyzer measurements.
        f"- Analyzer duplicate_rows snapshot (dataset may currently violate expectations): {duplicate_rows_reported}\n"
        # Preview duplicates counted upstream so Claude understands failing tests correspond to fixable QA defects.
        f"- Analyzer completely_empty_rows snapshot (must become zero after cleanup): {completely_empty_reported}\n"
        # Highlight analyzer empty-row tally aligning with forbidden-row assertions requested earlier.

        "\nPer-column metadata (use verbatim numbers while drafting assertions):\n"
        # Introduce detailed structured breakdown assembled earlier line-by-line.
        f"{columns_block}\n\n"
        # Append newline padding before closing mandate so Claude finishes cleanly.

        "Return only valid Python pytest code. No markdown, no explanation."
        # Deliver exact closing phrase mandated by project stakeholders controlling LLM formatting outputs.
    )

    return prompt  # Surface fully assembled prompt text ready for Claude invocation APIs.


# Guard manual demos so importing prompt_builder elsewhere avoids accidental analyzer execution overhead.


if __name__ == "__main__":
    # Demonstrate realistic prompt emission using analyzer-driven fixtures when executed manually.

    from pathlib import Path  # Resolve sibling CSV paths relative to this module without hard-coded OS separators.

    from analyzer import analyze_data_file  # Reuse canonical analyzer output structure instead of fabricating mocks.

    sample_path = Path(__file__).resolve().parent / "sample_sales.csv"  # Choose bundled realistic sales ledger present in repo root area.

    analysis_dict = analyze_data_file(str(sample_path))  # Produce dictionary adhering to analyze_data_file schema.

    example_prompt = build_prompt(analysis_dict)  # Feed analyzer dictionary through prompt builder for preview printing.

    print("=== Example prompt (first 2200 chars) ===")  # Label stdout clearly because full prompts become lengthy strings.

    print(example_prompt[:2200])  # Emit truncated preview preserving readability inside terminals while illustrating tone.

    print("\n... [truncated] ...\n")  # Notify readers remainder continues beyond excerpt boundaries intentionally.

    print("=== Final line (must match specification exactly) ===")  # Separate footer preview verifying mandated suffix phrase presence.

    print(example_prompt.strip().splitlines()[-1])  # Emit closing sentence proving terminator matches specification byte-for-byte intent.
