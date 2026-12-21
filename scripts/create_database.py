import sqlite3
import os

DB_PATH = "database/warehouse.db"

# 1. Make sure the database folder exists
os.makedirs("database", exist_ok=True)

# 2. Start fresh: delete the old database if it exists
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

# 3. Connect (this creates the database file)
connection = sqlite3.connect(DB_PATH)

# 4. Read and run the SQL file
with open("sql/create_tables.sql", encoding="utf-8") as file:
    sql_script = file.read()
connection.executescript(sql_script)
connection.commit()

# 5. Check: list the tables in the database
tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type = 'table'"
).fetchall()
print("Tables created:", tables)

connection.close()