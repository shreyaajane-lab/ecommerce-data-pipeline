import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("../db/ecommerce.db")

print("\n🔹 Total Revenue:")
query_total = """
SELECT SUM(total_order_revenue) AS total_revenue
FROM fact_orders
WHERE order_status = 'delivered';
"""
print(pd.read_sql(query_total, conn))


print("\n🔹 Revenue by Month:")
query_month = """
SELECT 
    strftime('%Y-%m', order_purchase_timestamp) AS month,
    SUM(total_order_revenue) AS revenue
FROM fact_orders
WHERE order_status = 'delivered'
GROUP BY month
ORDER BY month;
"""
print(pd.read_sql(query_month, conn))


print("\n🔹 Top 10 Products by Revenue:")
query_products = """
SELECT 
    product_id,
    SUM(total_order_revenue) AS revenue
FROM fact_orders
WHERE order_status = 'delivered'
GROUP BY product_id
ORDER BY revenue DESC
LIMIT 10;
"""
print(pd.read_sql(query_products, conn))


print("\n🔹 Cancelled vs Delivered Revenue:")
query_status = """
SELECT 
    order_status,
    SUM(total_order_revenue) AS revenue
FROM fact_orders
GROUP BY order_status;
"""
print(pd.read_sql(query_status, conn))

conn.close()
