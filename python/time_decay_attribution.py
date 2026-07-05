import os
import pandas as pd

# Create output folder
os.makedirs("outputs/csv", exist_ok=True)

# Load dataset
df = pd.read_csv("data/customer_journeys.csv")

# Keep converted customers
converted_df = df[df["conversion"] == 1]

channel_revenue = {}

for _, row in converted_df.iterrows():

    journey = row["journey"].split(" > ")

    # Higher weight to channels closer to purchase
    weights = list(range(1, len(journey) + 1))

    total_weight = sum(weights)

    for channel, weight in zip(journey, weights):

        revenue = row["order_value"] * (weight / total_weight)

        channel_revenue[channel] = (
            channel_revenue.get(channel, 0) + revenue
        )

time_decay_df = (
    pd.DataFrame(
        channel_revenue.items(),
        columns=["channel", "attributed_revenue"]
    )
    .sort_values(
        by="attributed_revenue",
        ascending=False
    )
)

print("=" * 60)
print("TIME DECAY ATTRIBUTION")
print("=" * 60)

print(time_decay_df)

time_decay_df.to_csv(
    "outputs/csv/time_decay_attribution.csv",
    index=False
)

print("\nCSV created successfully.")