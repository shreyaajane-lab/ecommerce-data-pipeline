from pathlib import Path
import pandas as pd
from extract import extract_data

def transform_data():
    data = extract_data()

    orders = data["orders"]
    order_items = data["order_items"]
    products = data["products"]
    customers = data["customers"]

    print("\nBasic understanding of data:\n")

    print("Orders columns:")
    print(orders.columns)

    print("\nOrder Items columns:")
    print(order_items.columns)

    print("\nProducts columns:")
    print(products.columns)

    print("\nCustomers columns:")
    print(customers.columns)


    # Calculate total revenue per order
    order_revenue = (
        order_items
        .groupby("order_id", as_index=False)["price"]
        .sum()
        .rename(columns={"price": "total_order_revenue"})
    )

    print("\nOrder revenue sample:")
    print(order_revenue.head())

    # Join revenue with orders
    orders_fact = orders.merge(
        order_revenue,
        on="order_id",
        how="left"
    )

    print("\nOrders fact table sample:")
    print(orders_fact.head())

    print("\nMissing revenue values:")
    print(orders_fact["total_order_revenue"].isna().sum())
    
 # create processed folder path
    processed_path = Path("../data/olist/processed")
    processed_path.mkdir(parents=True, exist_ok=True)

    # save the transformed table
    orders_fact.to_csv(
        processed_path / "fact_orders.csv",
        index=False
    )

    print("fact_orders.csv saved in processed folder")


if __name__ == "__main__":
    transform_data()

   