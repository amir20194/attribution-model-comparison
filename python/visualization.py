import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/customer_journeys.csv")

revenue = (
    df.groupby("first_touch")["order_value"]
      .sum()
      .sort_values()
)

plt.figure(figsize=(8,5))

revenue.plot(kind="barh")

plt.title("Revenue by First Touch Channel")

plt.xlabel("Revenue")

plt.tight_layout()

plt.savefig("outputs/charts/revenue_by_first_touch.png", dpi=300)

print("Chart saved to outputs/revenue_by_first_touch.png")

plt.show()