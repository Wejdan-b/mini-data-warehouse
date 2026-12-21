import sqlite3
import pandas as pd

connection = sqlite3.connect("database/warehouse.db")

# ===== Q1: What is the total sales amount? =====
query = """
SELECT SUM(total_amount) AS total_sales
FROM fact_sales
"""
print("Q1: Total sales")
print(pd.read_sql_query(query, connection))

# ===== Q2: How many sales did we make? =====

query = """
SELECT COUNT(*) AS number_of_sales
FROM fact_sales
"""
print("Q2: Number of sales")
print(pd.read_sql_query(query, connection))

# ===== Q3: Which products sell the most? =====
query = """
SELECT dim_product.product_name,
       SUM(fact_sales.quantity) AS units_sold,
       SUM(fact_sales.total_amount) AS sales
FROM fact_sales
JOIN dim_product ON fact_sales.product_id = dim_product.product_id
GROUP BY dim_product.product_name
ORDER BY sales DESC
"""
print("Q3: Sales by product")
print(pd.read_sql_query(query, connection))

# ===== Q4: Sales by city =====
query = """
SELECT dim_customer.city,
       COUNT(*) AS number_of_sales,
       SUM(fact_sales.total_amount) AS sales
FROM fact_sales
JOIN dim_customer ON fact_sales.customer_id = dim_customer.customer_id
GROUP BY dim_customer.city
ORDER BY sales DESC
"""
print("Q4: Sales by city")
print(pd.read_sql_query(query, connection))

# ===== Q5: Sales by month =====
query = """
SELECT dim_date.year,
       dim_date.month,
       dim_date.month_name,
       SUM(fact_sales.total_amount) AS sales
FROM fact_sales
JOIN dim_date ON fact_sales.sale_date = dim_date.date
GROUP BY dim_date.year, dim_date.month, dim_date.month_name
ORDER BY dim_date.year, dim_date.month
"""
print("Q5: Sales by month")
print(pd.read_sql_query(query, connection))

# ===== Q6: Sales by category =====
query = """
SELECT dim_product.category,
       SUM(fact_sales.total_amount) AS sales
FROM fact_sales
JOIN dim_product ON fact_sales.product_id = dim_product.product_id
GROUP BY dim_product.category
ORDER BY sales DESC
"""
print("Q6: Sales by category")
print(pd.read_sql_query(query, connection))
connection.close()