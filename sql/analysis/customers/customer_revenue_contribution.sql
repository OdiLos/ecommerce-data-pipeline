-- Business question: 
-- Which customers contribute the largest share of total business revenue?

-- SQL Concepts:
-- CTEs, aggregation, CROSS JOIN, calculated percentage

WITH customer_revenue AS (
    SELECT c.customer_id, c.name, SUM(o.revenue) AS total_customer_revenue
    FROM fact_orders o 
    JOIN dim_customers c ON o.customer_id = c.customer_id
    GROUP BY c.customer_id, c.name
    ),
    business_revenue AS (
    SELECT SUM(revenue) AS total_revenue
    FROM fact_orders
    )

SELECT 
    name AS Customer, 
    total_customer_revenue AS Total_Revenue, 
    ROUND(total_customer_revenue * 100.0 / br.total_revenue, 2) AS Percentage_Contribution
FROM customer_revenue 
CROSS JOIN business_revenue br
ORDER BY Percentage_Contribution DESC;