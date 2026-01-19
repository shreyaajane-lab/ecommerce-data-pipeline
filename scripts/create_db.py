import sqlite3

# This will create the database file if it doesn't exist
conn = sqlite3.connect("../db/ecommerce.db")

conn.close()

print("✅ SQLite database created successfully")
