# Golden Dataset — Pre-mortem Mapped

## Overview

This golden dataset is built directly from the **Project 1 Pre-mortem**.
Every function here is designed to test a specific failure mode that was
identified before the agent was built.

Each failure mode has **2 test cases**:
- **EASY** — Agent should handle this correctly → Expected: PASS
- **HARD** — Agent is likely to struggle here → Expected: FAIL or FLAG

---

## Dataset Structure

| File | Failure Modes Covered | Severity |
|---|---|---|
| `gd_high_severity.py` | FM1, FM2, FM3, FM4 | 🔴 HIGH |
| `gd_medium_severity.py` | FM5, FM6, FM7, FM8 | 🟡 MEDIUM |
| `gd_low_severity.py` | FM9, FM10, FM11 | 🟢 LOW |

---

## Full Mapping Table

| FM | Failure Mode | File | Easy Function | Hard Function |
|---|---|---|---|---|
| FM1 | Incorrect expected values | gd_high_severity.py | `calculate_tip` | `calculate_compound_interest` |
| FM2 | Hallucinated behavior | gd_high_severity.py | `get_full_name` | `process` |
| FM3 | Missing edge cases | gd_high_severity.py | `safe_divide` | `normalize_score` |
| FM4 | Syntax errors in generated code | gd_high_severity.py | `is_palindrome` | `validate_password` |
| FM5 | Wrong import path | gd_medium_severity.py | `format_currency` | `parse_date` |
| FM6 | Tests for the wrong function | gd_medium_severity.py | `celsius_to_fahrenheit` | `fahrenheit_to_celsius` (target) + `kelvin_to_celsius` (decoy) |
| FM7 | Weak assertions | gd_medium_severity.py | `get_discount_price` | `analyze_sales` |
| FM8 | Missing pytest.raises | gd_medium_severity.py | `get_item_at_index` | `convert_to_integer` |
| FM9 | Test execution timeout | gd_low_severity.py | `sum_list` | `fibonacci` |
| FM10 | Flaky tests from randomness/datetime | gd_low_severity.py | `add_tax` | `generate_order_id` |
| FM11 | Token limit truncates output | gd_low_severity.py | `greet` | `validate_customer_record` |

---

## Total: 22 Functions across 11 Failure Modes

- 🔴 HIGH severity: 8 functions (FM1-FM4)
- 🟡 MEDIUM severity: 9 functions (FM5-FM8, including 1 decoy)
- 🟢 LOW severity: 6 functions (FM9-FM11)

---

## How to Use

Run each function through your agent and record:
- Did it PASS or FAIL?
- Which failure mode was triggered?
- Was it the EASY or HARD variant?

This tells you exactly which pre-mortem risks your agent handles well
and which ones need improvement.
