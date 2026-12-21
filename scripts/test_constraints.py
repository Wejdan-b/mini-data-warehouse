import sqlite3

connection = sqlite3.connect("database/warehouse.db")
connection.execute("PRAGMA foreign_keys = ON;")

# Test 1: insert a valid customer (should work)
connection.execute(
    "INSERT INTO dim_customer VALUES ('C001', 'Sara', 'sara@example.com', '0551234567', 'Jeddah')"
)
print("Test 1 passed: valid customer inserted")

# Test 2: insert the same customer again (should be blocked by PRIMARY KEY)
try:
    connection.execute(
        "INSERT INTO dim_customer VALUES ('C001', 'Sara', 'sara@example.com', '0551234567', 'Jeddah')"
    )
    print("Test 2 FAILED: duplicate was accepted!")
except sqlite3.IntegrityError as error:
    print("Test 2 passed: duplicate blocked ->", error)

# Test 3: insert a sale for a customer that does not exist (should be blocked by FOREIGN KEY)
try:
    connection.execute(
        "INSERT INTO fact_sales VALUES ('S999', '2026-01-05', 'C999', 'P001', 1, 10.0, 10.0)"
    )
    print("Test 3 FAILED: orphan sale was accepted!")
except sqlite3.IntegrityError as error:
    print("Test 3 passed: orphan sale blocked ->", error)

# Undo everything: we don't want test data in the warehouse
connection.rollback()
connection.close()