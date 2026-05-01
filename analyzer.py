"""Analyze CSV and Excel tabular files and summarize column statistics."""

from pathlib import Path  # Use pathlib for portable file paths and suffix checks.

import pandas as pd  # Import pandas for reading CSV/XLS/XLSX and computing stats.


def analyze_data_file(file_path: str) -> dict:
    """Load a CSV or Excel file and return row/column statistics plus per-column profiles."""

    path = Path(file_path)  # Convert the input string into a Path object for easier checks.

    if not path.is_file():  # Verify that the path exists and refers to a regular file (not a folder).
        raise FileNotFoundError(file_path)  # Signal missing files using Python's standard exception type.

    suffix = path.suffix.lower()  # Normalize the extension so comparisons work for mixed-case names like FILE.CSV.

    if suffix == ".csv":  # Branch for comma-separated values text format.
        file_type = "csv"  # Record the logical type label requested in the output dictionary.
        dataframe = pd.read_csv(path)  # Parse CSV into a DataFrame using pandas' default inference rules.

    elif suffix in (".xlsx", ".xls"):  # Branch for modern and legacy Excel workbook formats.
        file_type = "xlsx" if suffix == ".xlsx" else "xls"  # Keep distinct labels so callers know which Excel variant was used.
        engine = "openpyxl" if suffix == ".xlsx" else "xlrd"  # Pick an engine pandas can use for each binary Excel flavor.
        dataframe = pd.read_excel(path, engine=engine)  # Load sheets using the chosen backend (first sheet by default).

    else:  # Reject any extension outside the supported tabular formats.
        raise ValueError("Only CSV and XLS/XLSX files are supported")  # Match the user's exact validation message.

    total_rows = len(dataframe)  # Count dataframe rows including duplicates and partially empty rows.

    total_columns = len(dataframe.columns)  # Count columns after ingestion (duplicate header names remain distinct columns).

    duplicate_rows = int(dataframe.duplicated().sum())  # Count duplicate rows (first occurrence excluded per pandas semantics).

    completely_empty_rows = int(dataframe.isna().all(axis=1).sum())  # Rows where every column is missing count as blank rows.

    columns_output = []  # Accumulate one metadata dictionary per column in document order.

    for column_name in dataframe.columns:  # Iterate columns preserving their order in the file.
        series = dataframe[column_name]  # Pull the column as a Series for dtype-aware statistics.

        dtype_obj = series.dtype  # Capture pandas dtype object before converting to string for reporting.

        data_type = str(dtype_obj)  # Serialize dtype exactly like "float64" or "object" for the JSON-like summary.

        null_count = int(series.isna().sum())  # Count NaN/NA markers pandas treats as missing.

        null_percentage = (
            (null_count / total_rows) * 100.0 if total_rows > 0 else 0.0
        )  # Avoid division by zero when the sheet has zero rows.

        unique_values = int(series.nunique(dropna=True))  # Distinct non-null values (NaNs excluded from uniqueness).

        is_numeric_column = (
            pd.api.types.is_numeric_dtype(series) and not pd.api.types.is_bool_dtype(series)
        )  # Accept int/float dtypes while routing booleans through the categorical branch.

        if is_numeric_column:  # Numeric branch fills min/max/samples and omits category histograms.
            non_null = series.dropna()  # Restrict aggregates to observed values rather than propagating NaNs.

            min_value = float(non_null.min()) if len(non_null) > 0 else None  # Minimum among finite numeric entries.

            max_value = float(non_null.max()) if len(non_null) > 0 else None  # Maximum among finite numeric entries.

            raw_samples = non_null.head(10).tolist()  # Grab up to ten leading values before picking diverse samples.

            sample_pool = []  # Collect deduplicated samples while preserving order.

            for val in raw_samples:  # Walk candidates until three distinct representative values are captured.
                if val not in sample_pool:  # Skip repeats so examples illustrate spread rather than duplication.
                    sample_pool.append(val)  # Append Python scalars compatible with JSON-like printing.

                if len(sample_pool) >= 3:  # Stop once the requested illustrative trio is assembled.

                    break  # Exit early once enough distinct samples exist.

            sample_values = sample_pool  # Expose up to three diverse numeric exemplars.

            is_numeric_flag = True  # Flag aligns with example dictionaries for quantitative columns.

            is_categorical_flag = False  # Mutually exclusive with numeric profiling per user's schema.

            top_categories = []  # Numeric columns intentionally omit frequency tables.

        else:  # Non-numeric covers strings, categories, datetimes, booleans, mixed objects, etc.

            min_value = None  # Categorical/text columns must surface null bounds placeholders.

            max_value = None  # Mirror None for maximum per categorical specification.

            non_null_obj = series.dropna()  # Frequency counts ignore missing markers.

            value_counts = non_null_obj.astype(str).value_counts().head(5)  # Take five most frequent stringified labels.

            top_categories = list(value_counts.index)  # Preserve modal order using plain Python scalars/strings only.

            samples_series = non_null_obj.astype(str).drop_duplicates().head(3)  # Build readable sample strings.

            sample_values = samples_series.tolist()  # Provide up to three example category strings.

            is_numeric_flag = False  # Ensure analysts know inferential stats do not apply directly.

            is_categorical_flag = True  # Mark columns suited for cardinality / mode reasoning.

        column_dict = {
            # Bundle per-column analytics matching the user's documented contract.
            "column_name": str(column_name),  # Coerce MultiIndex levels or exotic keys into plain strings.

            "data_type": data_type,  # Echo pandas dtype string for reproducibility.

            "null_count": null_count,  # Absolute missing volume aids cleaning workflows.

            "null_percentage": round(null_percentage, 4),  # Round lightly so floats stay readable without pretending false precision.

            "unique_values": unique_values,  # Cardinality estimate ignoring nulls.

            "min_value": min_value,  # Numeric minimum or explicit None when undefined.

            "max_value": max_value,  # Numeric maximum or explicit None when undefined.

            "sample_values": sample_values,  # Small illustrative subset for humans or downstream prompts.

            "is_numeric": is_numeric_flag,  # Quick filter for quantitative pipelines.

            "is_categorical": is_categorical_flag,  # Quick filter for categorical pipelines.

            "top_categories": top_categories,  # Frequency snapshot for categorical-like columns only.

        }

        columns_output.append(column_dict)  # Preserve column order inside the aggregate response.

    return {
        # Shape-level facts accompany detailed column payloads expected by integrations.
        "file_path": str(path.name),  # Emit basename only so mirrors resemble user sample ("sales.csv").

        "file_type": file_type,  # Distinguish csv vs xlsx vs xls ingestion paths.

        "total_rows": total_rows,  # Help consumers understand dataset volume.

        "total_columns": total_columns,  # Clarify schema width post-parse.

        "columns": columns_output,  # Ordered list mirroring worksheet layout.

        "duplicate_rows": duplicate_rows,  # Quantifies redundant records excluding first occurrences.

        "completely_empty_rows": completely_empty_rows,  # Highlights junk rows entirely devoid of values.

    }


if __name__ == "__main__":  # Guard ensures imports never execute sample IO unexpectedly.

    sample_csv_path = Path(__file__).resolve().parent / "sample_analyzer_data.csv"  # Resolve sibling CSV beside this module.

    csv_lines = [
        "amount,name,category",  # Declare column headers for numeric, label, and categorical fields.
        "12.5,Alice,A",  # First data row containing a baseline positive float plus text tags.
        "300.0,Bob,B",  # Second row spikes the numeric range before later maximum tests.
        ",Charlie,A",  # Third row deliberately omits amount to exercise null counting on numerics.
        "45.99,Dana,B",  # Fourth row reintroduces populated numeric data for sampling variety.
        "12.5,Eve,A",  # Fifth row repeats an amount that already appeared to test deduplicated sampling.
        "9999.99,Frank,C",  # Sixth row stretches max_value while introducing category C.
        ",,",  # Seventh row leaves every column blank to increment completely_empty_rows.
    ]

    sample_csv_path.write_text(
        "\n".join(csv_lines) + "\n",  # Merge rows with POSIX newlines terminating the final record too.
        encoding="utf-8",  # Guarantee Unicode-aware writes consistent with modern CSV tooling.
    )  # Persist UTF-8 CSV bytes before invoking the analyzer.

    analysis_result = analyze_data_file(str(sample_csv_path))  # Run the analyzer against the freshly written fixture.

    print(analysis_result)  # Echo the structured dictionary for manual verification during development.
