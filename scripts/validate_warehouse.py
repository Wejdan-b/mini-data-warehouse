import sqlite3
import pandas as pd

connection = sqlite3.connect("database/warehouse.db")

# ===== Source: clean files =====
customers = pd.read_csv("data/processed/customers_clean.csv")
products = pd.read_csv("data/processed/products_clean.csv")
sales = pd.read_csv("data/processed/sales_clean.csv")

print("===== Warehouse Validation =====")

# ===== Check 1: row counts =====
db_customers = connection.execute("SELECT COUNT(*) FROM dim_customer").fetchone()[0]
print("1a. Customers:", db_customers, "vs file", len(customers), "->", db_customers == len(customers))

db_products = connection.execute("SELECT COUNT(*) FROM dim_product").fetchone()[0]
print("1b. Products:", db_products, "vs file", len(products), "->", db_products == len(products))

db_sales = connection.execute("SELECT COUNT(*) FROM fact_sales").fetchone()[0]
print("1c. Sales:", db_sales, "vs file", len(sales), "->", db_sales == len(sales))

# ===== Check 2: total sales amount =====
file_total = (sales["quantity"] * sales["unit_price"]).sum()
db_total = connection.execute("SELECT SUM(total_amount) FROM fact_sales").fetchone()[0]
print("2. Total sales:", db_total, "vs file", file_total, "->", db_total == file_total)

# ===== Check 3: total_amount calculated correctly in every row =====
wrong_totals = connection.execute(
    "SELECT COUNT(*) FROM fact_sales WHERE total_amount != quantity * unit_price"
).fetchone()[0]
print("3. Rows with wrong total_amount:", wrong_totals, "->", wrong_totals == 0)

# ===== Check 4: no orphan sales =====
orphan_sales = connection.execute("""
    SELECT COUNT(*)
    FROM fact_sales
    LEFT JOIN dim_customer ON fact_sales.customer_id = dim_customer.customer_id
    WHERE dim_customer.customer_id IS NULL
""").fetchone()[0]
print("4. Sales without a customer:", orphan_sales, "->", orphan_sales == 0)

connection.close()