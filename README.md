# Marketing Attribution Comparison

## Overview

Marketing teams often invest in multiple acquisition channels, but measuring the contribution of each channel is challenging.

This project demonstrates how different attribution models allocate revenue across marketing channels using a synthetic e-commerce customer journey dataset. It compares the outputs of First Touch, Last Touch, Linear, and Time Decay attribution models to highlight how marketing performance changes depending on the attribution methodology.

---

## Business Problem

A marketing team wants to understand:

- Which channel acquires customers?
- Which channel closes conversions?
- Which channels contribute throughout the customer journey?
- How would marketing budget decisions change under different attribution models?

This project answers these questions by comparing multiple attribution techniques.

---

## Dataset

A synthetic dataset containing **10,000 customer journeys** was generated for this project.

Each record contains:

- Customer ID
- Order Date
- Customer Journey
- First Touch Channel
- Last Touch Channel
- Number of Touchpoints
- Conversion Status
- Order Value

---

## Attribution Models Implemented

### 1. First Touch Attribution

Assigns 100% of the conversion value to the first interaction.

### 2. Last Touch Attribution

Assigns 100% of the conversion value to the final interaction before purchase.

### 3. Linear Attribution

Distributes revenue equally across every touchpoint in the customer journey.

### 4. Time Decay Attribution

Assigns higher credit to touchpoints that occur closer to the final conversion.

---

## Tech Stack

- Python
- Pandas
- Matplotlib
- SQL
- Git

---

## Project Structure

```text
marketing-attribution-comparison/

├── data/
├── python/
├── sql/
├── outputs/
│   ├── charts/
│   ├── csv/
│   └── reports/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Outputs Generated

The project automatically generates:

- Customer Journey Dataset
- Exploratory Data Analysis
- Revenue Analysis
- First Touch Attribution Report
- Last Touch Attribution Report
- Linear Attribution Report
- Time Decay Attribution Report
- Attribution Model Comparison
- Revenue Visualization
- Business Recommendation Report

---

## Key Insights

- Direct traffic receives the highest credit under the Last Touch model, indicating that many customer journeys end with direct visits before purchase.
- Google Ads contributes consistently across multiple attribution models, highlighting its role in customer acquisition.
- Email marketing receives greater credit under multi-touch attribution models than under Last Touch alone.
- Different attribution models produce different channel rankings, demonstrating why relying on a single attribution model can lead to incomplete conclusions.

---

## Future Improvements

- Position-Based Attribution
- Markov Chain Attribution
- Campaign-Level Analysis
- Customer Lifetime Value (CLV)
- Return on Ad Spend (ROAS)
- Interactive Power BI / Tableau Dashboard

---

## Note

This project uses a synthetic dataset created for learning and portfolio purposes. The business scenario is inspired by modern e-commerce and food delivery platforms such as Zomato and Blinkit.