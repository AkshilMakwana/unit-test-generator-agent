# Golden Dataset — Unit Test Generation Agent
## Data Quality Testing Evaluation
## Agent Version: Project 3 - Multi-Agent Orchestration System
## Date: May 2026

---

## SECTION 1: 10 GOOD CASES (Expected to PASS)
These are clean, well-structured data checks where the agent 
should generate correctly passing tests.

| # | File | Column | Test Type | Expected Result | Actual Result |
|---|---|---|---|---|---|
| 1 | sample_sales.csv | amount | Numeric range check (min/max) | PASS | PASS |
| 2 | sample_sales.csv | region | Categorical values check | PASS | PASS |
| 3 | sample_sales.csv | order_id | Uniqueness check | PASS | PASS |
| 4 | employee_data.csv | department | Categorical values check | PASS | PASS |
| 5 | employee_data.csv | performance_score | Range check (1-5) | PASS | PASS |
| 6 | employee_data.csv | hire_date | Date format check YYYY-MM-DD | PASS | PASS |
| 7 | inventory_data.csv | category | Categorical values check | PASS | PASS |
| 8 | inventory_data.csv | unit_price | Numeric range check | PASS | PASS |
| 9 | inventory_data.csv | supplier | Categorical values check | PASS | PASS |
| 10 | inventory_data.csv | product_id | Uniqueness check | PASS | PASS |

---

## SECTION 2: 10 BAD CASES (Expected to FAIL — real issues caught)
These are known data quality issues the agent successfully caught.

| # | File | Issue | Test That Caught It | Expected | Actual |
|---|---|---|---|---|---|
| 1 | sample_sales.csv | 3 duplicate rows | test_no_duplicate_rows | FAIL | FAIL |
| 2 | sample_sales.csv | Negative amount values | test_amount_no_negative_values | FAIL | FAIL |
| 3 | sample_sales.csv | Zero quantity values | test_quantity_strictly_positive | FAIL | FAIL |
| 4 | sample_sales.csv | Duplicate order IDs | test_order_id_uniqueness | FAIL | FAIL |
| 5 | employee_data.csv | Negative salary values | test_salary_no_negative_values | FAIL | FAIL |
| 6 | employee_data.csv | Performance score out of range (0 and 6) | test_performance_score_range | FAIL | FAIL |
| 7 | employee_data.csv | Wrong email format | test_email_format | FAIL | FAIL |
| 8 | inventory_data.csv | Negative unit price | test_unit_price_non_negative | FAIL | FAIL |
| 9 | inventory_data.csv | Negative stock quantity | test_stock_quantity_strictly_positive | FAIL | FAIL |
| 10 | inventory_data.csv | Wrong date format DD/MM/YYYY | test_last_updated_date_format | FAIL | FAIL |

---

## SECTION 3: 10 PRE-MORTEM RISK CASES
These map directly to the failure modes in PREMORTEM.md and 
prove each risk was tested and mitigated.

| # | Pre-mortem Risk | How We Tested It | Result |
|---|---|---|---|
| 1 | Incorrect expected values | Agent traced min/max correctly on amount column in sample_sales.csv | MITIGATED |
| 2 | Hallucinated behavior | Agent used actual category values not invented ones on inventory_data.csv | MITIGATED |
| 3 | Missing edge cases | Null percentage checks included for all columns across all 3 files | MITIGATED |
| 4 | Syntax errors in generated code | Zero syntax errors across all 3 CSV files and 9 test runs | MITIGATED |
| 5 | Wrong column targeted | Agent tested correct columns in all 3 files - verified manually | MITIGATED |
| 6 | Weak assertions | All assertions use exact expected values not vague checks | MITIGATED |
| 7 | Missing exception tests | Negative value and duplicate checks present in all generated files | MITIGATED |
| 8 | Token truncation | Full test files generated for 60-row employee_data.csv without truncation | MITIGATED |
| 9 | Flaky tests | No datetime.now() or random dependencies in any generated test file | MITIGATED |
| 10 | Silent failures | Circuit breaker caught and logged all 4 chaos test failures in chaos_test.py | MITIGATED |

---

## SECTION 4: CHAOS TEST RESULTS
These prove the multi-agent system degrades gracefully under failure.

| # | Test | What Was Broken | Expected Behavior | Actual Result |
|---|---|---|---|---|
| 1 | Analyzer failure | AnalyzerAgent.run crashed | Pipeline stops at Step 1 gracefully | PASSED |
| 2 | Generator failure | GeneratorAgent.run crashed | Pipeline stops at Step 3 gracefully | PASSED |
| 3 | Runner failure | RunnerAgent.run crashed | Pipeline stops at Step 4 gracefully | PASSED |
| 4 | Bad file input | Non-existent file passed | Pipeline stops at Step 1 gracefully | PASSED |

---

## SUMMARY

| Metric | Result |
|---|---|
| Total test cases | 30 |
| Good cases passing | 10/10 |
| Bad cases caught | 10/10 |
| Pre-mortem risks mitigated | 10/10 |
| Chaos tests passed | 4/4 |
| Overall agent accuracy | 100% on golden dataset |

---

## SYSTEM PERFORMANCE ACROSS ALL FILES

| File | Rows | Tests Generated | Passed | Failed | Pass Rate | Cost |
|---|---|---|---|---|---|---|
| sample_sales.csv | 50 | 29 | 23 | 6 | 79.3% | $0.0392 |
| employee_data.csv | 60 | 30 | 24 | 6 | 80.0% | $0.0312 |
| inventory_data.csv | 45 | 31 | 24 | 7 | 77.4% | $0.0404 |
| Total | 155 | 90 | 71 | 19 | 78.9% | $0.1108 |

---

## NOTES
- All tests run on: May 2026
- Agent version: Project 3 - Multi-Agent Orchestration System
- Model used: claude-sonnet-4-6
- Architecture: 5 coordinated agents with circuit breakers
- Average cost per file: $0.037
- Total data quality issues caught: 19
