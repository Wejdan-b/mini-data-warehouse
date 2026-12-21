import sqlite3
import pandas as pd

DB_PATH = "database/warehouse.db"

# ===== Connect =====
connection = sqlite3.connect(DB_PATH)
connection.execute("PRAGMA foreign_keys = ON;")

# ===== 1. Clear old data (fact first, because it depends on the dimensions) =====
connection.execute("DELETE FROM fact_sales;")
connection.execute("DELETE FROM dim_customer;")
connection.execute("DELETE FROM dim_product;")
connection.execute("DELETE FROM dim_date;")

# ===== 2. Extract =====
customers = pd.read_csv("data/processed/customers_clean.csv", dtype={"phone_number": str})
products = pd.read_csv("data/processed/products_clean.csv")
sales = pd.read_csv("data/processed/sales_clean.csv", parse_dates=["sale_date"])

# ===== 3. Transform =====
products = products.rename(columns={"price": "current_price"})

# Build dim_date (every day from the first sale to the last sale)
all_dates = pd.date_range(start=sales["sale_date"].min(), end=sales["sale_date"].max())
dim_date = pd.DataFrame({"date": all_dates})
dim_date["year"] = dim_date["date"].dt.year
dim_date["quarter"] = dim_date["date"].dt.quarter
dim_date["month"] = dim_date["date"].dt.month
dim_date["month_name"] = dim_date["date"].dt.month_name()
dim_date["day"] = dim_date["date"].dt.day
dim_date["day_name"] = dim_date["date"].dt.day_name()
dim_date["date"] = dim_date["date"].dt.strftime("%Y-%m-%d")

# Prepare fact_sales
sales["total_amount"] = sales["quantity"] * sales["unit_price"]
sales["sale_date"] = sales["sale_date"].dt.strftime("%Y-%m-%d")

# ===== 4. Load (dimensions first, then the fact) =====
customers.to_sql("dim_customer", connection, if_exists="append", index=False)
products.to_sql("dim_product", connection, if_exists="append", index=False)
dim_date.to_sql("dim_date", connection, if_exists="append", index=False)
sales.to_sql("fact_sales", connection, if_exists="append", index=False)
connection.commit()

# ===== 5. Check =====
customer_count = connection.execute("SELECT COUNT(*) FROM dim_customer").fetchone()[0]
print("dim_customer rows:", customer_count)
product_count = connection.execute("SELECT COUNT(*) FROM dim_product").fetchone()[0]
print("dim_product rows:", product_count)
date_count = connection.execute("SELECT COUNT(*) FROM dim_date").fetchone()[0]
print("dim_date rows:", date_count)
sales_count = connection.execute("SELECT COUNT(*) FROM fact_sales").fetchone()[0]
print("fact_sales rows:", sales_count)

connection.close()