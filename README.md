# Mini Data Warehouse

A small data warehouse for an online store, built with Python, Pandas and SQLite.
Raw CSV files are explored, cleaned, and loaded into a Star Schema, then analyzed with SQL and validated.

## Pipeline

Raw CSV → Explore → Clean → ETL → Star Schema (SQLite) → SQL analysis → Validation

## Tools

- Python, Pandas
- SQLite (chosen because it is built into Python and needs no server)
- SQL
- Git, GitHub

## Star Schema

- `fact_sales`: one row per sale (quantity, unit_price, total_amount)
- `dim_customer`: who bought
- `dim_product`: what was bought
- `dim_date`: when it was bought (generated automatically, one row per day)

## Project structure

| Path | Purpose |
|---|---|
| `data/raw/` | Raw files, never modified |
| `data/processed/` | Clean files and rejected sales (with original date and reject reason) |
| `scripts/explore_data.py` | Finds data quality problems |
| `scripts/clean_data.py` | Cleans data, rejects invalid sales, reconciles row counts |
| `scripts/create_database.py` | Creates the database from `sql/create_tables.sql` |
| `scripts/test_constraints.py` | Tests that the database rejects duplicates and orphan records |
| `scripts/etl.py` | Loads the warehouse (full refresh) |
| `scripts/analysis.py` | Answers business questions with SQL |
| `scripts/validate_warehouse.py` | Compares the warehouse with the clean files |
| `sql/create_tables.sql` | Table definitions |
| `database/warehouse.db` | The warehouse |
| `docs/` | Data quality report and validation report |

## How to run

Requires Python 3. On Windows (Command Prompt), from the project folder:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python scripts/clean_data.py
python scripts/create_database.py
python scripts/etl.py
python scripts/analysis.py
python scripts/validate_warehouse.py
```

## Key decisions

- `unit_price` is stored in each sale because product prices change over time. Using the current product price would silently change the value of past sales (for example, Oud Perfume was sold at 200 in January and costs 250 now).
- Invalid sales are rejected into a separate file instead of being deleted. They may be real sales with a data-entry mistake, so each one keeps its original date and a reject reason for the data owner to review.
- The ETL clears the tables before loading (full refresh), so running it several times always gives the same result and never creates duplicates.
- Values are only fixed when the correct value is certain. Otherwise they are left empty or rejected, never guessed.

## Results

- 12 clean sales, total amount 2,650.
- 8 sales rejected, 1 duplicate removed (21 raw rows = 12 + 8 + 1).
- All 6 warehouse validation checks pass.

## What I learned

- Data quality affects every conclusion: 6 of the 8 rejected sales are from March, so the drop in March sales is not necessarily a real decline.
- Every step should be verified with code, not assumed: reconciliation checks prove that no row was lost between the raw files and the warehouse.