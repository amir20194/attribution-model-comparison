# Generate synthetic customer journey data
# Author: Mohd Amir

import random
from datetime import datetime, timedelta
import pandas as pd

# Marketing channels
channels = [
    "Google Ads",
    "Facebook Ads",
    "Instagram Ads",
    "Email",
    "Push Notification",
    "Organic Search",
    "Direct",
    "Referral"
]

# Realistic customer journey templates
journey_templates = [
    ["Instagram Ads", "Google Ads", "Direct"],
    ["Facebook Ads", "Email"],
    ["Google Ads", "Direct"],
    ["Organic Search"],
    ["Referral", "Direct"],
    ["Instagram Ads", "Email", "Direct"],
    ["Facebook Ads", "Google Ads", "Direct"],
    ["Push Notification", "Direct"],
    ["Google Ads", "Email"],
    ["Organic Search", "Direct"]
]

customer_data = []

start_date = datetime(2025, 1, 1)

for customer_id in range(1001, 11001):

    journey = random.choice(journey_templates)

    last_touch = journey[-1]
    first_touch = journey[0]

    conversion_probability = {
        "Direct": 0.85,
        "Organic Search": 0.80,
        "Google Ads": 0.75,
        "Email": 0.65,
        "Push Notification": 0.55,
        "Referral": 0.50,
        "Facebook Ads": 0.45,
        "Instagram Ads": 0.40
    }

    conversion = 1 if random.random() < conversion_probability[last_touch] else 0

    if conversion:
        order_value = random.randint(250, 2500)
    else:
        order_value = 0

    order_date = start_date + timedelta(days=random.randint(0, 180))

    customer_data.append([
        customer_id,
        order_date.date(),
        " > ".join(journey),

        first_touch,
        last_touch,
        len(journey),
        conversion,
        order_value
    ])

df = pd.DataFrame(customer_data, columns=[
    "customer_id",
    "order_date",
    "journey",
    "first_touch",
    "last_touch",
    "touchpoints",
    "conversion",
    "order_value"
])

df.to_csv("data/customer_journeys.csv", index=False)

print("Dataset created successfully.")
print(df.head())

git status





