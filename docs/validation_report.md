# Validation Report

All checks were run after the full pipeline:
`clean_data.py` → `etl.py` → `validate_warehouse.py`

## 1. Cleaning reconciliation (`clean_data.py`)

Every raw sales row is accounted for: `raw = clean + rejected + duplicates removed`

| Raw | Clean | Rejected | Duplicates removed | Result |
|---|---|---|---|---|
| 21 | 12 | 8 | 1 | ✅ Passed |

Rejected sales are saved in `data/processed/sales_rejected.csv` with the original date and the reject reason, so the data owner can review and correct them.

## 2. Database constraints (`test_constraints.py`)

| Test | Expected | Result |
|---|---|---|
| Insert a valid customer | Accepted | ✅ Passed |
| Insert a duplicate customer_id | Blocked by PRIMARY KEY | ✅ Passed |
| Insert a sale for a non-existent customer | Blocked by FOREIGN KEY | ✅ Passed |

**Note:** SQLite only enforces foreign keys when `PRAGMA foreign_keys = ON` is set on each connection.

## 3. ETL idempotency (`etl.py`)

The ETL was run twice in a row. Row counts stayed the same (no duplicates), because each run clears the tables before loading (full refresh).

| Table | Run 1 | Run 2 | Result |
|---|---|---|---|
| dim_customer | 10 | 10 | ✅ |
| dim_product | 8 | 8 | ✅ |
| dim_date | 83 | 83 | ✅ |
| fact_sales | 12 | 12 | ✅ |

## 4. Source-to-target reconciliation (`validate_warehouse.py`)

| Check | Warehouse | Source file | Result |
|---|---|---|---|
| Customer rows | 10 | 10 | ✅ |
| Product rows | 8 | 8 | ✅ |
| Sales rows | 12 | 12 | ✅ |
| Total sales amount | 2650 | 2650 | ✅ |
| Rows with wrong `total_amount` | 0 | — | ✅ |
| Sales without a customer | 0 | — | ✅ |

## 5. Impact of data quality on analysis

6 of the 8 rejected sales are from March. As a result, March sales in the warehouse (400) look much lower than January (1090) and February (1160).
This drop should not be read as a real decline until the rejected March sales are reviewed and corrected at the source.