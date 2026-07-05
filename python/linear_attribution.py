import os
import pandas as pd

# Create output folder
os.makedirs("outputs/csv", exist_ok=True)

# Load dataset
df = pd.read_csv("data/customer_journeys.csv")

# Keep only converted customers
converted_df = df[df["conversion"] == 1]

channel_revenue = {}
channel_orders = {}

for _, row in converted_df.iterrows():

    journey = row["journey"].split(" > ")

    revenue_share = row["order_value"] / len(journey)

    for channel in journey:

        channel_revenue[channel] = channel_revenue.get(channel, 0) + revenue_share
        channel_orders[channel] = channel_orders.get(channel, 0) + 1

linear_df = pd.DataFrame({
    "channel": channel_revenue.keys(),
    "total_revenue": channel_revenue.values(),
    "orders": channel_orders.values()
})

linear_df["average_order_value"] = (
    linear_df["total_revenue"] /
    linear_df["orders"]
).round(2)

linear_df = linear_df.sort_values(
    by="total_revenue",
    ascending=False
)

print("=" * 60)
print("LINEAR ATTRIBUTION MODEL")
print("=" * 60)

print(linear_df)

linear_df.to_csv(
    "outputs/csv/linear_attribution.csv",
    index=False
)

print("\nCSV saved successfully.")