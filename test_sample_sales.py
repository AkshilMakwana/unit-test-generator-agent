import pandas as pd

df = pd.read_csv("sample_sales.csv")


def test_dataframe_loaded_successfully():
    assert df is not None
    assert len(df) > 0


def test_column_names_and_order():
    expected_columns = ['order_id', 'customer_name', 'region', 'product', 'amount', 'quantity', 'order_date', 'status']
    assert list(df.columns) == expected_columns


def test_total_columns_count():
    assert len(df.columns) == 8


def test_numeric_bounds_order_id():
    col = df['order_id'].dropna()
    assert (col >= 1.0).all(), "order_id has values below min_value 1.0"
    assert (col <= 47.0).all(), "order_id has values above max_value 47.0"


def test_numeric_bounds_amount():
    col = df['amount'].dropna()
    assert (col >= -125.0).all(), "amount has values below min_value -125.0"
    assert (col <= 1729.99).all(), "amount has values above max_value 1729.99"


def test_numeric_bounds_quantity():
    col = df['quantity'].dropna()
    assert (col >= 0.0).all(), "quantity has values below min_value 0.0"
    assert (col <= 19.0).all(), "quantity has values above max_value 19.0"


def test_categorical_values_customer_name():
    allowed = set(['Marcus Webb', 'Michael Torres', 'Sarah Johnson', 'David Chen', 'Priya Patel'])
    sample_extras = set(['Michael Torres', 'Sarah Johnson', 'David Chen'])
    allowed = allowed.union(sample_extras)
    non_null = df['customer_name'].dropna()
    invalid = non_null[~non_null.isin(allowed)]
    assert len(invalid) == 0, f"customer_name has unexpected values: {invalid.unique().tolist()}"


def test_categorical_values_region():
    allowed = set(['West', 'North', 'South', 'East'])
    sample_extras = set(['North', 'South', 'East'])
    allowed = allowed.union(sample_extras)
    non_null = df['region'].dropna()
    invalid = non_null[~non_null.isin(allowed)]
    assert len(invalid) == 0, f"region has unexpected values: {invalid.unique().tolist()}"


def test_categorical_values_product():
    allowed = set(['Tablet', 'Laptop', 'Phone', 'Monitor'])
    sample_extras = set(['Laptop', 'Phone', 'Tablet'])
    allowed = allowed.union(sample_extras)
    non_null = df['product'].dropna()
    invalid = non_null[~non_null.isin(allowed)]
    assert len(invalid) == 0, f"product has unexpected values: {invalid.unique().tolist()}"


def test_categorical_values_order_date():
    allowed = set(['2024-02-24', '2024-01-08', '2024-01-09', '2024-01-10', '2024-01-11'])
    sample_extras = set(['2024-01-08', '2024-01-09', '2024-01-10'])
    allowed = allowed.union(sample_extras)
    non_null = df['order_date'].dropna()
    invalid = non_null[~non_null.isin(allowed)]
    assert len(invalid) == 0, f"order_date has unexpected values: {invalid.unique().tolist()}"


def test_categorical_values_status():
    allowed = set(['Completed', 'Pending', 'Cancelled'])
    sample_extras = set(['Completed', 'Pending', 'Cancelled'])
    allowed = allowed.union(sample_extras)
    non_null = df['status'].dropna()
    invalid = non_null[~non_null.isin(allowed)]
    assert len(invalid) == 0, f"status has unexpected values: {invalid.unique().tolist()}"


def test_null_percentage_order_id():
    null_pct = (df['order_id'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"order_id null percentage {null_pct:.2f}% is >= 5%"


def test_null_percentage_customer_name():
    null_pct = (df['customer_name'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"customer_name null percentage {null_pct:.2f}% is >= 5%"


def test_null_percentage_region():
    null_pct = (df['region'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"region null percentage {null_pct:.2f}% is >= 5%"


def test_null_percentage_product():
    null_pct = (df['product'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"product null percentage {null_pct:.2f}% is >= 5%"


def test_null_percentage_amount():
    null_pct = (df['amount'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"amount null percentage {null_pct:.2f}% is >= 5%"


def test_null_percentage_quantity():
    null_pct = (df['quantity'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"quantity null percentage {null_pct:.2f}% is >= 5%"


def test_null_percentage_order_date():
    null_pct = (df['order_date'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"order_date null percentage {null_pct:.2f}% is >= 5%"


def test_null_percentage_status():
    null_pct = (df['status'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"status null percentage {null_pct:.2f}% is >= 5%"


def test_no_duplicate_rows():
    duplicate_count = df.duplicated().sum()
    assert duplicate_count == 0, f"Found {duplicate_count} duplicate rows"


def test_amount_no_negative_values():
    non_null = df['amount'].dropna()
    assert (non_null >= 0).all(), "amount column contains negative values"


def test_quantity_strictly_positive():
    non_null = df['quantity'].dropna()
    assert (non_null > 0).all(), "quantity column contains zero or negative values"


def test_no_completely_empty_rows():
    has_empty_rows = df.isna().all(axis=1).any()
    assert not has_empty_rows, "Dataset contains completely empty rows"


def test_order_date_format():
    import re
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    non_null = df['order_date'].dropna().astype(str)
    invalid = non_null[~non_null.str.match(pattern)]
    assert len(invalid) == 0, f"order_date has entries not matching YYYY-MM-DD: {invalid.tolist()}"


def test_order_id_uniqueness():
    col = 'order_id'
    unique_count = df[col].nunique(dropna=True)
    non_null_count = df[col].notna().sum()
    assert unique_count == non_null_count, (
        f"{col} has duplicated IDs: {unique_count} unique vs {non_null_count} non-null entries"
    )


def test_no_whitespace_customer_name():
    non_null = df['customer_name'].dropna().astype(str)
    stripped = non_null.str.strip()
    assert (non_null == stripped).all(), "customer_name has leading/trailing whitespace in some values"


def test_no_whitespace_region():
    non_null = df['region'].dropna().astype(str)
    stripped = non_null.str.strip()
    assert (non_null == stripped).all(), "region has leading/trailing whitespace in some values"


def test_no_whitespace_product():
    non_null = df['product'].dropna().astype(str)
    stripped = non_null.str.strip()
    assert (non_null == stripped).all(), "product has leading/trailing whitespace in some values"


def test_no_whitespace_order_date():
    non_null = df['order_date'].dropna().astype(str)
    stripped = non_null.str.strip()
    assert (non_null == stripped).all(), "order_date has leading/trailing whitespace in some values"


def test_no_whitespace_status():
    non_null = df['status'].dropna().astype(str)
    stripped = non_null.str.strip()
    assert (non_null == stripped).all(), "status has leading/trailing whitespace in some values"
