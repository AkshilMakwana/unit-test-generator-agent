# Golden Dataset — Unit Test Generation Agent
## Data Quality Testing Evaluation

---

## SECTION 1: 10 GOOD CASES (Expected to PASS)
These are clean, well-structured files where the agent should 
generate passing tests.

| # | File | Column Tested | Test Type | Expected Result |
|---|---|---|---|---|
| 1 | sample_sales.csv | amount column | numeric range check | PASS |
| 2 | sample_sales.csv | region column | categorical values check | PASS |
| 3 | sample_sales.csv | order_id column | uniqueness check | PASS |
| 4 | employee_data.csv | department column | categorical values check | PASS |
| 5 | employee_data.csv | performance_score column | range check (1-5) | PASS |
| 6 | employee_data.csv | hire_date column | date format check | PASS |
| 7 | inventory_data.csv | category column | categorical values check | PASS |
| 8 | inventory_data.csv | unit_price column | numeric range check | PASS |
| 9 | inventory_data.csv | supplier column | categorical values check | PASS |
| 10 | inventory_data.csv | product_id column | uniqueness check | PASS |

---

## SECTION 2: 10 BAD CASES (Expected to FAIL)
These are known data quality issues the agent should catch.

| # | File | Issue Found | Test That Catches It | Actual Result |
|---|---|---|---|---|
| 1 | sample_sales.csv | 3 duplicate rows | test_no_duplicate_rows | FAIL |
| 2 | sample_sales.csv | negative amount values | test_amount_no_negative_values | FAIL |
| 3 | sample_sales.csv | zero quantity | test_quantity_strictly_positive | FAIL |
| 4 | sample_sales.csv | duplicate order_ids | test_order_id_uniqueness | FAIL |
| 5 | employee_data.csv | negative salary values | test_salary_no_negative_values | FAIL |
| 6 | employee_data.csv | performance_score out of range (0 and 6) | test_performance_score_range | FAIL |
| 7 | employee_data.csv | wrong email format | test_email_format | FAIL |
| 8 | inventory_data.csv | negative unit_price | test_unit_price_no_negative_values | FAIL |
| 9 | inventory_data.csv | negative stock_quantity | test_stock_quantity_non_negative | FAIL |
| 10 | inventory_data.csv | wrong date format | test_last_updated_date_format | FAIL |

---

## SECTION 3: 10 PRE-MORTEM RISK CASES
These map directly to the failure modes in PREMORTEM.md

| # | Pre-mortem Risk | Test Case | What We Tested | Result |
|---|---|---|---|---|
| 1 | Incorrect expected values | sample_sales.csv amount range | agent traced min/max correctly | PASS |
| 2 | Hallucinated behavior | inventory_data.csv supplier categories | agent used actual values not invented ones | PASS |
| 3 | Missing edge cases | employee_data.csv null salary | null percentage check included | PASS |
| 4 | Syntax errors in generated code | all 3 files | zero syntax errors across all runs | PASS |
| 5 | Wrong column targeted | employee_data.csv | agent tested correct columns | PASS |
| 6 | Weak assertions | sample_sales.csv | all assertions have exact expected values | PASS |
| 7 | Missing exception tests | inventory_data.csv negative prices | exception caught correctly | PASS |
| 8 | Token truncation | employee_data.csv 60 rows | full test file generated without truncation | PASS |
| 9 | Flaky tests | sample_sales.csv | no datetime or random dependencies | PASS |
| 10 | Overconfident passing tests | inventory_data.csv | agent flagged real issues not just passed everything | PASS |

---

## SUMMARY
| Metric | Result |
|---|---|
| Total test cases | 30 |
| Good cases passing | 10/10 |
| Bad cases caught | 10/10 |
| Pre-mortem risks mitigated | 10/10 |
| Overall agent accuracy | 100% on golden dataset |

---

## Notes
- All tests run on: May 1, 2026
- Agent version: Project 2 - CSV/XLS Data Quality Testing
- Model used: claude-sonnet-4-6
- Average cost per file: $0.039
