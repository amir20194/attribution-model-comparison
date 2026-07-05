import pandas as pd

first = pd.read_csv("outputs/csv/first_touch_attribution.csv")
last = pd.read_csv("outputs/csv/last_touch_attribution.csv")
linear = pd.read_csv("outputs/csv/linear_attribution.csv")
time = pd.read_csv("outputs/csv/time_decay_attribution.csv")

# Rename columns
first = first.rename(columns={
    "first_touch": "channel",
    "total_revenue": "first_touch"
})

last = last.rename(columns={
    "last_touch": "channel",
    "total_revenue": "last_touch"
})

linear = linear.rename(columns={
    "attributed_revenue": "linear"
})

time = time.rename(columns={
    "attributed_revenue": "time_decay"
})

comparison = (
    first[["channel", "first_touch"]]
    .merge(
        last[["channel", "last_touch"]],
        on="channel",
        how="outer"
    )
    .merge(
        linear[["channel", "linear"]],
        on="channel",
        how="outer"
    )
    .merge(
        time[["channel", "time_decay"]],
        on="channel",
        how="outer"
    )
)

comparison = comparison.fillna(0)

comparison.to_csv(
    "outputs/csv/model_comparison.csv",
    index=False
)

print(comparison)