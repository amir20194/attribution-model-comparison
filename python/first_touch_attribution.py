import os
import pandas as pd

# Create output folder if it doesn't exist
os.makedirs("outputs/csv", exist_ok=True)

# Load dataset
df = pd.read_csv("data/customer_journeys.csv")

# Consider only converted customers
converted_df = df[df["conversion"] == 1]

# Revenue credited to first touch channel
first_touch = (
    converted_df
    .groupby("first_touch")
    .agg(
        total_orders=("customer_id", "count"),
        total_revenue=("order_value", "sum"),
        average_order_value=("order_value", "mean")
    )
    .round(2)
    .sort_values("total_revenue", ascending=False)
)

print("=" * 60)
print("FIRST TOUCH ATTRIBUTION MODEL")
print("=" * 60)

print(first_touch)

# Save output
first_touch.to_csv("outputs/csv/first_touch_attribution.csv")

print("\nCSV saved successfully.")