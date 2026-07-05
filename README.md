# Marketing Attribution Comparison

## Overview

This project compares four popular marketing attribution models using a synthetic e-commerce customer journey dataset.

The objective is to understand how different attribution methods allocate revenue across marketing channels and how those differences can influence marketing budget decisions.

---

## Dataset

The project generates 10,000 customer journeys including:

- Customer ID
- Order Date
- Customer Journey
- First Touch
- Last Touch
- Number of Touchpoints
- Conversion Flag
- Order Value

---

## Attribution Models

### First Touch Attribution

100% credit goes to the first marketing interaction.

### Last Touch Attribution

100% credit goes to the final interaction before conversion.

### Linear Attribution

Revenue is distributed equally across every touchpoint.

### Time Decay Attribution

Channels closer to the conversion receive higher credit.

---

## Technologies

- Python
- Pandas
- Matplotlib
- Git
- SQL

---

## Project Structure

```
marketing-attribution-comparison/

data/

python/

outputs/

sql/

README.md
```

---

## Sample Output

The project automatically generates:

- Customer dataset
- Business analysis
- Attribution reports
- Revenue visualizations
- Model comparison report

---

## Key Business Insights

- Direct traffic dominates under Last Touch Attribution.
- Google Ads performs strongly in customer acquisition.
- Email receives higher credit under multi-touch attribution models.
- Comparing multiple attribution models provides a more balanced understanding of channel performance.

---

## Future Improvements

- ROAS Analysis
- Campaign-level Attribution
- Customer Lifetime Value
- Position-based Attribution
- Markov Attribution Model