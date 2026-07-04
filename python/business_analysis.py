import pandas as pd

# Load dataset
df = pd.read_csv("data/customer_journeys.csv")

print("=" * 60)
print("MARKETING ATTRIBUTION - BUSINESS ANALYSIS")
print("=" * 60)

# Revenue Summary
print("\nRevenue Summary")
print("-" * 60)

print(f"Total Revenue        : ₹{df['order_value'].sum():,.0f}")
print(f"Average Order Value  : ₹{df['order_value'].mean():.2f}")

# Revenue by First Touch
print("\nRevenue by First Touch")
print("-" * 60)

first_touch = (
    df.groupby("first_touch")["order_value"]
      .sum()
      .sort_values(ascending=False)
)

print(first_touch)

# Revenue by Last Touch
print("\nRevenue by Last Touch")
print("-" * 60)

last_touch = (
    df.groupby("last_touch")["order_value"]
      .sum()
      .sort_values(ascending=False)
)

print(last_touch)

# Conversion Rate by First Touch
print("\nConversion Rate by First Touch")
print("-" * 60)

conversion = (
    df.groupby("first_touch")["conversion"]
      .mean()
      .mul(100)
      .round(2)
      .sort_values(ascending=False)
)

print(conversion)