import pandas as pd

print("=" * 70)
print("MARKETING ATTRIBUTION MODEL COMPARISON")
print("=" * 70)

# Load outputs
first = pd.read_csv("outputs/csv/first_touch_attribution.csv")
last = pd.read_csv("outputs/csv/last_touch_attribution.csv")
linear = pd.read_csv("outputs/csv/linear_attribution.csv")
time = pd.read_csv("outputs/csv/time_decay_attribution.csv")

# Standardize column names
first = first.rename(columns={
    "first_touch": "channel",
    "total_revenue": "first_touch_revenue"
})

last = last.rename(columns={
    "last_touch": "channel",
    "total_revenue": "last_touch_revenue"
})

linear = linear.rename(columns={
    "attributed_revenue": "linear_revenue"
})

time = time.rename(columns={
    "attributed_revenue": "time_decay_revenue"
})

# Merge
comparison = (
    first[["channel","first_touch_revenue"]]
    .merge(
        last[["channel","last_touch_revenue"]],
        on="channel",
        how="outer"
    )
    .merge(
        linear[["channel","linear_revenue"]],
        on="channel",
        how="outer"
    )
    .merge(
        time[["channel","time_decay_revenue"]],
        on="channel",
        how="outer"
    )
)

comparison = comparison.fillna(0)

comparison = comparison.sort_values(
    by="time_decay_revenue",
    ascending=False
)

print(comparison)

comparison.to_csv(
    "outputs/csv/model_comparison.csv",
    index=False
)

print("\nComparison report saved.")