import pandas as pd

# Load the dataset
df = pd.read_csv("data/customer_journeys.csv")

print("=" * 50)
print("MARKETING ATTRIBUTION DATASET")
print("=" * 50)

print(f"Total Customers       : {len(df)}")
print(f"Total Conversions     : {df['conversion'].sum()}")
print(f"Conversion Rate       : {df['conversion'].mean() * 100:.2f}%")
print(f"Average Order Value   : ₹{df['order_value'].mean():.2f}")

print("\nTop First Touch Channels")
print(df["first_touch"].value_counts())

print("\nTop Last Touch Channels")
print(df["last_touch"].value_counts())