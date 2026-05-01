import pandas as pd

df = pd.read_csv("employee_data.csv")


def test_dataframe_loaded_successfully():
    assert df is not None
    assert len(df) > 0


def test_column_names_and_order():
    expected_columns = [
        'employee_id', 'first_name', 'last_name', 'department',
        'salary', 'hire_date', 'performance_score', 'is_active', 'email'
    ]
    assert list(df.columns) == expected_columns


def test_employee_id_numeric_bounds():
    col = df['employee_id'].dropna()
    assert (col >= 1.0).all()
    assert (col <= 57.0).all()


def test_salary_numeric_bounds():
    col = df['salary'].dropna()
    assert (col >= -2500.0).all()
    assert (col <= 112000.0).all()


def test_performance_score_numeric_bounds():
    col = df['performance_score'].dropna()
    assert (col >= 0.0).all()
    assert (col <= 6.0).all()


def test_first_name_categorical_values():
    allowed = set(['Alex', 'James', 'Maria', 'Robert', 'Emily']) | set(['James', 'Maria', 'Robert'])
    col = df['first_name'].dropna()
    assert col.isin(allowed).all()


def test_last_name_categorical_values():
    allowed = set(['Morgan', 'Rivera', 'Wilson', 'Garcia', 'Chen']) | set(['Wilson', 'Garcia', 'Chen'])
    col = df['last_name'].dropna()
    assert col.isin(allowed).all()


def test_department_categorical_values():
    allowed = set(['Engineering', 'Finance', 'Sales', 'Marketing', 'HR']) | set(['Engineering', 'HR', 'Finance'])
    col = df['department'].dropna()
    assert col.isin(allowed).all()


def test_hire_date_categorical_values():
    allowed = set([
        '2021-06-01', '2019-03-15', '2020-07-22', '2018-11-01', '2021-01-18'
    ]) | set(['2019-03-15', '2020-07-22', '2018-11-01'])
    col = df['hire_date'].dropna()
    assert col.isin(allowed).all()


def test_is_active_categorical_values():
    allowed = set(['True', 'False']) | set(['True', 'False'])
    col = df['is_active'].dropna().astype(str)
    assert col.isin(allowed).all()


def test_email_categorical_values():
    allowed = set([
        'alex.morgan@company.com',
        'james.wilson@company.com',
        'maria.garcia@company.com',
        'robert.chen@company.com',
        'unknown.patel@company.com'
    ]) | set([
        'james.wilson@company.com',
        'maria.garcia@company.com',
        'robert.chen@company.com'
    ])
    col = df['email'].dropna()
    assert col.isin(allowed).all()


def test_null_percentage_employee_id():
    null_pct = (df['employee_id'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_first_name():
    null_pct = (df['first_name'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_last_name():
    null_pct = (df['last_name'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_department():
    null_pct = (df['department'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_salary():
    null_pct = (df['salary'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_hire_date():
    null_pct = (df['hire_date'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_performance_score():
    null_pct = (df['performance_score'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_is_active():
    null_pct = (df['is_active'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_null_percentage_email():
    null_pct = (df['email'].isna().sum() / len(df)) * 100
    assert null_pct < 5.0


def test_no_duplicate_rows():
    assert df.duplicated().sum() == 0


def test_no_completely_empty_rows():
    assert not df.isna().all(axis=1).any()


def test_hire_date_format():
    import re
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    col = df['hire_date'].dropna().astype(str)
    assert col.apply(lambda x: bool(re.match(pattern, x))).all()


def test_employee_id_uniqueness():
    assert df['employee_id'].nunique(dropna=True) == df['employee_id'].notna().sum()


def test_first_name_no_leading_trailing_whitespace():
    col = df['first_name'].dropna().astype(str)
    assert (col == col.str.strip()).all()


def test_last_name_no_leading_trailing_whitespace():
    col = df['last_name'].dropna().astype(str)
    assert (col == col.str.strip()).all()


def test_department_no_leading_trailing_whitespace():
    col = df['department'].dropna().astype(str)
    assert (col == col.str.strip()).all()


def test_hire_date_no_leading_trailing_whitespace():
    col = df['hire_date'].dropna().astype(str)
    assert (col == col.str.strip()).all()


def test_is_active_no_leading_trailing_whitespace():
    col = df['is_active'].dropna().astype(str)
    assert (col == col.str.strip()).all()


def test_email_no_leading_trailing_whitespace():
    col = df['email'].dropna().astype(str)
    assert (col == col.str.strip()).all()
