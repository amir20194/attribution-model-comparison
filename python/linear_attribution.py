import os
import pandas as pd

# Create output folder
os.makedirs("outputs/csv", exist_ok=True)

# Load data
df = pd.read_csv("data/customer_journeys.csv")

# Keep only converted customers
converted_df = df[df["conversion"] == 1]

channel_revenue = {}

for _, row in converted_df.iterrows():

    journey = row["journey"].split(" > ")

    credit = row["order_value"] / len(journey)

    for channel in journey:

        if channel not in channel_revenue:
            channel_revenue[channel] = 0

        channel_revenue[channel] += credit

linear_df = (
    pd.DataFrame(
        channel_revenue.items(),
        columns=["channel", "attributed_revenue"]
    )
    .sort_values("attributed_revenue", ascending=False)
)

print("=" * 60)
print("LINEAR ATTRIBUTION MODEL")
print("=" * 60)

print(linear_df)

linear_df.to_csv(
    "outputs/csv/linear_attribution.csv",
    index=False
)

print("\nCSV created successfully!")