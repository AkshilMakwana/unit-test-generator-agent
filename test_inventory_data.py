import pandas as pd

df = pd.read_csv("inventory_data.csv")


def test_dataframe_loaded_successfully():
    assert df is not None
    assert len(df) > 0


def test_column_names_and_order():
    expected_columns = [
        'product_id', 'product_name', 'category', 'unit_price',
        'stock_quantity', 'reorder_level', 'supplier', 'last_updated',
        'is_discontinued'
    ]
    assert list(df.columns) == expected_columns


def test_product_id_numeric_bounds():
    col = df['product_id'].dropna()
    assert (col >= 1.0).all(), "product_id has values below min 1.0"
    assert (col <= 43.0).all(), "product_id has values above max 43.0"


def test_unit_price_numeric_bounds():
    col = df['unit_price'].dropna()
    assert (col >= -120.0).all(), "unit_price has values below min -120.0"
    assert (col <= 89.99).all(), "unit_price has values above max 89.99"


def test_stock_quantity_numeric_bounds():
    col = df['stock_quantity'].dropna()
    assert (col >= -40.0).all(), "stock_quantity has values below min -40.0"
    assert (col <= 373.0).all(), "stock_quantity has values above max 373.0"


def test_reorder_level_numeric_bounds():
    col = df['reorder_level'].dropna()
    assert (col >= 0.0).all(), "reorder_level has values below min 0.0"
    assert (col <= 28.0).all(), "reorder_level has values above max 28.0"


def test_product_name_categorical_values():
    allowed = {
        'SKU Duplicate Widget', 'Wireless Mouse', 'Cotton Tee',
        'Yoga Mat', 'Desk Lamp'
    }
    col = df['product_name'].dropna()
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"product_name has unexpected values: {invalid.unique().tolist()}"


def test_category_categorical_values():
    allowed = {'Electronics', 'Clothing', 'Food', 'Sports', 'Home'}
    col = df['category'].dropna()
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"category has unexpected values: {invalid.unique().tolist()}"


def test_supplier_categorical_values():
    allowed = {'SupplierA', 'SupplierB', 'SupplierD', 'SupplierC'}
    col = df['supplier'].dropna()
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"supplier has unexpected values: {invalid.unique().tolist()}"


def test_last_updated_categorical_values():
    allowed = {
        '2024-02-14', '2024-01-10', '2024-01-22',
        '2024-04-05', '2024-03-01'
    }
    col = df['last_updated'].dropna().astype(str)
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"last_updated has unexpected values: {invalid.unique().tolist()}"


def test_is_discontinued_categorical_values():
    allowed = {'False', 'True'}
    col = df['is_discontinued'].dropna().astype(str)
    invalid = col[~col.isin(allowed)]
    assert len(invalid) == 0, f"is_discontinued has unexpected values: {invalid.unique().tolist()}"


def test_null_percentage_product_id():
    null_pct = (df['product_id'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"product_id null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_product_name():
    null_pct = (df['product_name'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"product_name null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_category():
    null_pct = (df['category'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"category null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_unit_price():
    null_pct = (df['unit_price'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"unit_price null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_stock_quantity():
    null_pct = (df['stock_quantity'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"stock_quantity null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_reorder_level():
    null_pct = (df['reorder_level'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"reorder_level null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_supplier():
    null_pct = (df['supplier'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"supplier null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_last_updated():
    null_pct = (df['last_updated'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"last_updated null percentage {null_pct:.2f}% >= 5%"


def test_null_percentage_is_discontinued():
    null_pct = (df['is_discontinued'].isna().sum() / len(df)) * 100
    assert null_pct < 5, f"is_discontinued null percentage {null_pct:.2f}% >= 5%"


def test_no_duplicate_rows():
    assert df.duplicated().sum() == 0, f"Found {df.duplicated().sum()} duplicate rows"


def test_unit_price_non_negative():
    col = df['unit_price'].dropna()
    assert (col >= 0).all(), f"unit_price contains negative values: {col[col < 0].tolist()}"


def test_stock_quantity_strictly_positive():
    col = df['stock_quantity'].dropna()
    assert (col > 0).all(), f"stock_quantity contains zero or negative values: {col[col <= 0].tolist()}"


def test_no_completely_empty_rows():
    assert not df.isna().all(axis=1).any(), "There are completely empty rows in the dataframe"


def test_last_updated_date_format():
    import re
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    col = df['last_updated'].dropna().astype(str)
    invalid = col[~col.str.match(pattern)]
    assert len(invalid) == 0, f"last_updated has invalid date formats: {invalid.tolist()}"


def test_product_id_unique():
    nunique = df['product_id'].nunique(dropna=True)
    notna_count = df['product_id'].notna().sum()
    assert nunique == notna_count, (
        f"product_id has duplicates: {nunique} unique vs {notna_count} non-null"
    )


def test_product_name_no_leading_trailing_whitespace():
    col = df['product_name'].dropna()
    stripped = col.astype(str).str.strip()
    assert (col.astype(str) == stripped).all(), "product_name has leading/trailing whitespace"


def test_category_no_leading_trailing_whitespace():
    col = df['category'].dropna()
    stripped = col.astype(str).str.strip()
    assert (col.astype(str) == stripped).all(), "category has leading/trailing whitespace"


def test_supplier_no_leading_trailing_whitespace():
    col = df['supplier'].dropna()
    stripped = col.astype(str).str.strip()
    assert (col.astype(str) == stripped).all(), "supplier has leading/trailing whitespace"


def test_last_updated_no_leading_trailing_whitespace():
    col = df['last_updated'].dropna()
    stripped = col.astype(str).str.strip()
    assert (col.astype(str) == stripped).all(), "last_updated has leading/trailing whitespace"


def test_is_discontinued_no_leading_trailing_whitespace():
    col = df['is_discontinued'].dropna()
    stripped = col.astype(str).str.strip()
    assert (col.astype(str) == stripped).all(), "is_discontinued has leading/trailing whitespace"
