import pandas as pd

# ===== Customers =====
# 1. Read raw data
customers = pd.read_csv("data/raw/customers.csv", dtype={"phone_number": str})

# 2. Remove duplicates
customers = customers.drop_duplicates()

# 3. Standardize city
customers["city"] = customers["city"].str.strip().str.title()

# 4. Fill missing city
customers["city"] = customers["city"].fillna("Unknown")
# 4b. Remove invalid emails (we can't guess the correct ending)
invalid_email = ~customers["email"].str.contains(".com", regex=False, na=True)
customers.loc[invalid_email, "email"] = None

# 4c. Fix phone numbers missing the leading zero
short_phone = customers["phone_number"].str.len() == 9
customers.loc[short_phone, "phone_number"] = "0" + customers.loc[short_phone, "phone_number"]
# 5. Check the result
print(customers)
print(customers["city"].value_counts())

# 6. Save clean data
customers.to_csv("data/processed/customers_clean.csv", index=False)


# ===== Products =====
# 1. Read raw data
products = pd.read_csv("data/raw/products.csv")

# 2. Standardize category
products["category"] = products["category"].str.strip().str.title()


# 3. Remove invalid prices (we can't guess the correct price)
invalid_price = products["price"] <= 0
products.loc[invalid_price, "price"] = None


# 4. Check the result
print(products)
print(products["category"].value_counts())

# 5. Save clean data
products.to_csv("data/processed/products_clean.csv", index=False)



# ===== Sales =====
# 1. Read raw data
sales = pd.read_csv("data/raw/sales.csv")

# 2. Remove duplicate sales (same sale_id)
sales = sales.drop_duplicates(subset=["sale_id"])

# 3. Keep the original date before fixing it (for the rejected file)
sales["original_sale_date"] = sales["sale_date"]

# 4. Fix dates: try the standard format first, then day/month/year
dates_standard = pd.to_datetime(sales["sale_date"], format="%Y-%m-%d", errors="coerce")
dates_dmy = pd.to_datetime(sales["sale_date"], format="%d/%m/%Y", errors="coerce")
sales["sale_date"] = dates_standard.fillna(dates_dmy)

# 5. Find invalid sales (decision: Reject)
unknown_customer = ~sales["customer_id"].isin(customers["customer_id"])
unknown_product = ~sales["product_id"].isin(products["product_id"])
invalid_date = sales["sale_date"].isnull()
future_date = sales["sale_date"] > pd.Timestamp.today()
invalid_quantity = sales["quantity"] <= 0
missing_price = sales["unit_price"].isnull()

is_invalid = unknown_customer | unknown_product | invalid_date | future_date | invalid_quantity | missing_price

# 6. Write the reason for each rejected sale
sales["reject_reason"] = ""
sales.loc[unknown_customer, "reject_reason"] += "unknown_customer; "
sales.loc[unknown_product, "reject_reason"] += "unknown_product; "
sales.loc[invalid_date, "reject_reason"] += "invalid_date; "
sales.loc[future_date, "reject_reason"] += "future_date; "
sales.loc[invalid_quantity, "reject_reason"] += "invalid_quantity; "
sales.loc[missing_price, "reject_reason"] += "missing_price; "
sales["reject_reason"] = sales["reject_reason"].str.strip("; ")

# 7. Split into clean and rejected
sales_rejected = sales[is_invalid]
sales_clean = sales[~is_invalid].drop(columns=["original_sale_date", "reject_reason"])

print("Rejected sales:", len(sales_rejected))
print(sales_rejected[["sale_id", "original_sale_date", "reject_reason"]])
print("Clean sales:", len(sales_clean))

# 8. Save both files
sales_clean.to_csv("data/processed/sales_clean.csv", index=False)
sales_rejected.to_csv("data/processed/sales_rejected.csv", index=False)

# 9. Reconciliation: every raw row must be accounted for
raw_count = len(pd.read_csv("data/raw/sales.csv"))
removed_duplicates = raw_count - len(sales)

print("Raw sales:", raw_count)
print("Clean:", len(sales_clean))
print("Rejected:", len(sales_rejected))
print("Duplicates removed:", removed_duplicates)
print("Check passed:", raw_count == len(sales_clean) + len(sales_rejected) + removed_duplicates)