import pandas as pd

df = pd.read_csv("sample_sales.csv")


# ---------------------------------------------------------------------------
# HAPPY PATH TESTS
# ---------------------------------------------------------------------------

def test_dataframe_loaded_successfully():
    assert df is not None
    assert len(df) > 0


def test_column_names_and_order():
    expected_columns = ['order_id', 'customer_name', 'region', 'product', 'amount', 'quantity', 'order_date', 'status']
    assert list(df.columns) == expected_columns


def test_order_id_numeric_bounds():
    col = df['order_id'].dropna()
    assert (col >= 1.0).all(), "order_id has values below min_value 1.0"
    assert (col <= 47.0).all(), "order_id has values above max_value 47.0"


def test_amount_numeric_bounds():
    col = df['amount'].dropna()
    assert (col >= -125.0).all(), "amount has values below min_value -125.0"
    assert (col <= 1729.99).all(), "amount has values above max_value 1729.99"


def test_quantity_numeric_bounds():
    col = df['quantity'].dropna()
    assert (col >= 0.0).all(), "quantity has values below min_value 0.0"
    assert (col <= 19.0).all(), "quantity has values above max_value 19.0"


def test_customer_name_categorical_values():
    allowed = set(['Marcus Webb', 'Michael Torres', 'Sarah Johnson', 'David Chen', 'Priya Patel',
                   'Michael Torres', 'Sarah Johnson', 'David Chen'])
    allowed = set(allowed)
    col = df['customer_name'].dropna().astype(str)
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"customer_name has unexpected values: {invalid.unique().tolist()}"


def test_region_categorical_values():
    allowed = set(['West', 'North', 'South', 'East',
                   'North', 'South', 'East'])
    allowed = set(allowed)
    col = df['region'].dropna().astype(str)
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"region has unexpected values: {invalid.unique().tolist()}"


def test_product_categorical_values():
    allowed = set(['Tablet', 'Laptop', 'Phone', 'Monitor',
                   'Laptop', 'Phone', 'Tablet'])
    allowed = set(allowed)
    col = df['product'].dropna().astype(str)
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"product has unexpected values: {invalid.unique().tolist()}"


def test_order_date_categorical_values():
    allowed = set(['2024-02-24', '2024-01-08', '2024-01-09', '2024-01-10', '2024-01-11',
                   '2024-01-08', '2024-01-09', '2024-01-10'])
    allowed = set(allowed)
    col = df['order_date'].dropna().astype(str)
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"order_date has unexpected values: {invalid.unique().tolist()}"


def test_status_categorical_values():
    allowed = set(['Completed', 'Pending', 'Cancelled',
                   'Completed', 'Pending', 'Cancelled'])
    allowed = set(allowed)
    col = df['status'].dropna().astype(str)
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"status has unexpected values: {invalid.unique().tolist()}"


# ---------------------------------------------------------------------------
# EXCEPTION / BAD DATA TESTS
# ---------------------------------------------------------------------------

def test_null_percentage_order_id():
    null_pct = (df['order_id'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"order_id null percentage {null_pct:.2f}% is not below 5%"


def test_null_percentage_customer_name():
    null_pct = (df['customer_name'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"customer_name null percentage {null_pct:.2f}% is not below 5%"


def test_null_percentage_region():
    null_pct = (df['region'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"region null percentage {null_pct:.2f}% is not below 5%"


def test_null_percentage_product():
    null_pct = (df['product'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"product null percentage {null_pct:.2f}% is not below 5%"


def test_null_percentage_amount():
    null_pct = (df['amount'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"amount null percentage {null_pct:.2f}% is not below 5%"


def test_null_percentage_quantity():
    null_pct = (df['quantity'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"quantity null percentage {null_pct:.2f}% is not below 5%"


def test_null_percentage_order_date():
    null_pct = (df['order_date'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"order_date null percentage {null_pct:.2f}% is not below 5%"


def test_null_percentage_status():
    null_pct = (df['status'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"status null percentage {null_pct:.2f}% is not below 5%"


def test_no_duplicate_rows():
    assert df.duplicated().sum() == 0, f"Found {df.duplicated().sum()} duplicate rows"


def test_amount_no_negative_values():
    col = df['amount'].dropna()
    assert (col >= 0).all(), f"amount column contains negative values: {col[col < 0].tolist()}"


def test_quantity_strictly_positive():
    col = df['quantity'].dropna()
    assert (col > 0).all(), f"quantity column contains zero or negative values: {col[col <= 0].tolist()}"


# ---------------------------------------------------------------------------
# EDGE CASE TESTS
# ---------------------------------------------------------------------------

def test_no_completely_empty_rows():
    assert not df.isna().all(axis=1).any(), "There are completely empty rows in the dataframe"


def test_order_date_format():
    import re
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    col = df['order_date'].dropna().astype(str)
    invalid = col[~col.str.match(pattern)]
    assert len(invalid) == 0, f"order_date has entries not matching YYYY-MM-DD: {invalid.tolist()}"


def test_order_id_uniqueness():
    col_name = 'order_id'
    unique_count = df[col_name].nunique(dropna=True)
    non_null_count = df[col_name].notna().sum()
    assert unique_count == non_null_count, (
        f"{col_name} has duplicate ID values: {unique_count} unique vs {non_null_count} non-null"
    )


def test_customer_name_no_leading_trailing_whitespace():
    col = df['customer_name'].dropna().astype(str)
    assert (col == col.str.strip()).all(), "customer_name has leading/trailing whitespace in some values"


def test_region_no_leading_trailing_whitespace():
    col = df['region'].dropna().astype(str)
    assert (col == col.str.strip()).all(), "region has leading/trailing whitespace in some values"


def test_product_no_leading_trailing_whitespace():
    col = df['product'].dropna().astype(str)
    assert (col == col.str.strip()).all(), "product has leading/trailing whitespace in some values"


def test_order_date_no_leading_trailing_whitespace():
    col = df['order_date'].dropna().astype(str)
    assert (col == col.str.strip()).all(), "order_date has leading/trailing whitespace in some values"


def test_status_no_leading_trailing_whitespace():
    col = df['status'].dropna().astype(str)
    assert (col == col.str.strip()).all(), "status has leading/trailing whitespace in some values"
