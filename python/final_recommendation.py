import os

# Create reports folder if it doesn't exist
os.makedirs("outputs/reports", exist_ok=True)

print("=" * 70)
print("BUSINESS INSIGHTS")
print("=" * 70)

report = """
BUSINESS INSIGHTS
=================

1. Direct is the highest revenue contributor under the Last Touch model,
   indicating that many customer journeys end with direct visits before purchase.

2. Google Ads performs consistently across multiple attribution models,
   suggesting it plays an important role in customer acquisition.

3. Email receives more revenue under multi-touch attribution models
   than under Last Touch alone, highlighting its contribution during
   customer nurturing.

4. Different attribution models produce different channel rankings.
   Marketing teams should compare multiple attribution approaches
   before making budget allocation decisions.

5. This analysis is based on a synthetic customer journey dataset
   created for learning and portfolio purposes.
"""

print(report)

with open("outputs/reports/business_recommendations.txt", "w") as file:
    file.write(report)

print("\nBusiness recommendations saved successfully.")