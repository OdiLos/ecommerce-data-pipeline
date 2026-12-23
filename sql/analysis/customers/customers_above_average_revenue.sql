-- Business question: 
-- Which customers have spent more than the average customer?

-- SQL Concepts:
-- CTE, aggregation, scalar subquery, comparison

WITH customer_revenue AS (
    SELECT c.customer_id, c.name, c.city, SUM(o.revenue) AS total_customer_revenue
    FROM fact_orders o 
    JOIN dim_customers c ON o.customer_id = c.customer_id
    GROUP BY c.customer_id, c.name
)

SELECT name AS Customer, city AS City, total_customer_revenue AS Total_Revenue
FROM customer_revenue
WHERE total_customer_revenue > (
    SELECT AVG(total_customer_revenue)
    FROM customer_revenue
)
ORDER BY Total_Revenue DESC;