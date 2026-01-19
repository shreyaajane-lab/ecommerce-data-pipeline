import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("../db/ecommerce.db")

# Read processed CSV
fact_orders = pd.read_csv("../data/olist/processed/fact_orders.csv")

# Load into SQL table
fact_orders.to_sql(
    name="fact_orders",
    con=conn,
    if_exists="replace",   # overwrite if table exists
    index=False
)

conn.close()

print("✅ fact_orders table loaded successfully")
