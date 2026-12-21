# Data Quality Report

Exploration of the raw CSV files in `data/raw/` using Python and Pandas
(`scripts/explore_data.py`). This report lists issues only; fixes are decided in the cleaning stage.

## customers.csv

| Record | Column | Issue | Type | Detected by |
|---|---|---|---|---|
| C003 | all | Row appears twice | Duplicate | `duplicated()` |
| C003, C008 | city | Inconsistent case (`jeddah`, `RIYADH`) | Inconsistent format | `value_counts()` |
| C006 | city | Trailing space (`"Jeddah "`) | Inconsistent format | `value_counts()` |
| C006 | email | Missing value | Missing value | `isnull()` |
| C007 | city | Missing value | Missing value | `isnull()` |
| C005 | email | Missing domain ending (`abdullah.s@example`) | Invalid format | `str.contains(".com")` |
| C010 | phone_number | 9 digits instead of 10 | Invalid format | `str.len() != 10` |
| all | phone_number | Leading zero lost when read as a number | Reading issue | `info()` (dtype int64) |

**Note:** `phone_number` must be read as text: `dtype={"phone_number": str}`.

## products.csv

| Record | Column | Issue | Type | Detected by |
|---|---|---|---|---|
| P003, P006 | category | Inconsistent case (`perfume`, `candles`) | Inconsistent format | `value_counts()` |
| P005 | price | Missing value | Missing value | `isnull()` |
| P007 | price | Negative price (-15) | Invalid value | `price <= 0` |

## sales.csv

| Record | Column | Issue | Type | Detected by |
|---|---|---|---|---|
| S008 | sale_id | Same sale recorded twice | Duplicate | `duplicated(subset=["sale_id"])` |
| S009 | sale_date | Different format (`15/02/2026`) | Invalid format | `to_datetime(errors="coerce")` |
| S019 | sale_date | Day does not exist (April 31) | Invalid value | `to_datetime(errors="coerce")` |
| S020 | sale_date | Date in the future (2027) | Invalid value | `sale_dates > today` |
| S014 | customer_id | Missing value | Missing value | `isnull()` |
| S016 | customer_id | Customer C011 not in customers.csv | Orphan record | `isin()` |
| S011 | product_id | Product P099 not in products.csv | Orphan record | `isin()` |
| S012 | quantity | Quantity is 0 | Invalid value | `quantity <= 0` |
| S013 | quantity | Negative quantity (-2) | Invalid value | `quantity <= 0` |
| S017 | unit_price | Missing value | Missing value | `isnull()` |

## Not an issue

| Record | Observation | Why it is valid |
|---|---|---|
| S015 | Oud Perfume sold at 250, while earlier sales were 200 | The price increased in March. `unit_price` stores the price at the time of sale, so both values are correct. |