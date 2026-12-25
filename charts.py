from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_orders.csv", parse_dates=["order_purchase_timestamp"])
Path("charts").mkdir(exist_ok=True)

# Late % by state
state = df.groupby("customer_state")["is_late"].mean().mul(100).sort_values(ascending=False).head(10)
plt.figure(figsize=(8, 5))
sns.barplot(x=state.index, y=state.values)
plt.title("Top 10 states by late delivery %")
plt.xlabel("State")
plt.ylabel("Late %")
plt.tight_layout()
plt.savefig("charts/late_by_state.png")
plt.close()

# Late % by month
df["month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)
month = df.groupby("month")["is_late"].agg(["mean", "count"])
month = month[month["count"] >= 500]
plt.figure(figsize=(10, 5))
plt.plot(month.index, month["mean"] * 100, marker="o")
plt.title("Late delivery % by month")
plt.ylabel("Late %")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/late_by_month.png")
plt.close()

print("Charts saved")
sellers = pd.read_csv("data/olist_sellers_dataset.csv")
items = pd.read_csv("data/olist_order_items_dataset.csv")
first = items.drop_duplicates("order_id")[["order_id", "seller_id"]]
x = df.merge(first, on="order_id").merge(sellers, on="seller_id")
x["same_state"] = x["customer_state"] == x["seller_state"]
print(x.groupby("same_state")["is_late"].agg(["count", "mean"]))