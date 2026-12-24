import pandas as pd

# 1. Load
orders = pd.read_csv("data/olist_orders_dataset.csv", parse_dates=[
    "order_purchase_timestamp", "order_delivered_customer_date",
    "order_estimated_delivery_date"])
customers = pd.read_csv("data/olist_customers_dataset.csv")
items = pd.read_csv("data/olist_order_items_dataset.csv")

# 2. Keep delivered orders that have a delivery date
df = orders[(orders["order_status"] == "delivered") &
            orders["order_delivered_customer_date"].notna()].copy()

# 3. Flag late orders
df["is_late"] = (df["order_delivered_customer_date"].dt.normalize() >
                 df["order_estimated_delivery_date"].dt.normalize()).astype(int)

# 4. Combine items into one row per order
totals = items.groupby("order_id").agg(
    item_count=("order_item_id", "count"),
    price=("price", "sum"),
    freight=("freight_value", "sum")).reset_index()

# 5. Join
df = df.merge(customers, on="customer_id", how="left")
df = df.merge(totals, on="order_id", how="left")

print(df.shape)
print(round(df["is_late"].mean() * 100, 2))
print(df[["item_count", "price", "freight"]].isna().sum())

df.to_csv("data/clean_orders.csv", index=False)