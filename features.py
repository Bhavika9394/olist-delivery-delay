import numpy as np
import pandas as pd

df = pd.read_csv("data/clean_orders.csv", parse_dates=[
    "order_purchase_timestamp", "order_delivered_customer_date",
    "order_estimated_delivery_date"])
items = pd.read_csv("data/olist_order_items_dataset.csv")
sellers = pd.read_csv("data/olist_sellers_dataset.csv")

first = items.drop_duplicates("order_id")[["order_id", "seller_id"]]
df = df.merge(first, on="order_id").merge(sellers, on="seller_id")

df["same_state"] = (df["customer_state"] == df["seller_state"]).astype(int)
df["days_promised"] = (df["order_estimated_delivery_date"]
                       - df["order_purchase_timestamp"]).dt.days
df["month"] = df["order_purchase_timestamp"].dt.month

# Seller history: only deliveries completed before this purchase
parts = []
for _, g in df.groupby("seller_id"):
    past = g.sort_values("order_delivered_customer_date")
    late = np.r_[0, past["is_late"].cumsum()]
    n = np.searchsorted(past["order_delivered_customer_date"].values,
                        g["order_purchase_timestamp"].values)
    parts.append(g.assign(seller_past_orders=n,
                          seller_past_late_rate=late[n] / np.maximum(n, 1)))
df = pd.concat(parts)

df.to_csv("data/model_data.csv", index=False)
print(df.shape)
print(df.groupby("is_late")[["days_promised", "seller_past_late_rate"]].mean())