-- Total Customers
SELECT COUNT(*) AS total_customers
FROM customer_journeys;

-- Conversion Rate
SELECT
ROUND(AVG(conversion) * 100,2) AS conversion_rate
FROM customer_journeys;

-- Average Order Value
SELECT
ROUND(AVG(order_value),2) AS average_order_value
FROM customer_journeys;

-- First Touch Performance
SELECT
first_touch,
COUNT(*) AS customers,
SUM(conversion) AS conversions,
ROUND(AVG(order_value),2) AS avg_order_value
FROM customer_journeys
GROUP BY first_touch
ORDER BY conversions DESC;