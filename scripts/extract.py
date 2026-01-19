import pandas as pd
from pathlib import Path

# path to raw data folder
BASE_PATH = Path("../data/olist/raw")

def extract_data():
    print("Starting extraction...")

    orders = pd.read_csv(
        BASE_PATH / "olist_orders_dataset.csv",
        parse_dates=[
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    )

    order_items = pd.read_csv(BASE_PATH / "olist_order_items_dataset.csv")
    products = pd.read_csv(BASE_PATH / "olist_products_dataset.csv")
    customers = pd.read_csv(BASE_PATH / "olist_customers_dataset.csv")
    payments = pd.read_csv(BASE_PATH / "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(BASE_PATH / "olist_order_reviews_dataset.csv")

    print("Extraction done")
    print("Orders:", orders.shape)
    print("Order Items:", order_items.shape)
    print("Products:", products.shape)
    print("Customers:", customers.shape)
    print("Payments:", payments.shape)
    print("Reviews:", reviews.shape)

    return {
        "orders": orders,
        "order_items": order_items,
        "products": products,
        "customers": customers,
        "payments": payments,
        "reviews": reviews
    }

if __name__ == "__main__":
    extract_data()
