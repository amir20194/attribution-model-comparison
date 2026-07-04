import os
import pandas as pd

print("Script started...")

os.makedirs("outputs/csv", exist_ok=True)

df = pd.read_csv("data/customer_journeys.csv")

converted_df = df[df["conversion"] == 1]

last_touch = (
    converted_df
    .groupby("last_touch")
    .agg(
        total_orders=("customer_id", "count"),
        total_revenue=("order_value", "sum"),
        average_order_value=("order_value", "mean")
    )
    .round(2)
    .sort_values("total_revenue", ascending=False)
)

print(last_touch)

last_touch.to_csv("outputs/csv/last_touch_attribution.csv", index=True)

print("CSV created successfully!")