-- Business Question:
-- Which customers generate the highest revenue, and how many orders have they placed?

-- SQL Concepts:
-- JOIN, COUNT, SUM, GROUP BY, ORDER BY

SELECT c.name AS Customer, c.city AS City, COUNT(o.order_id) AS Orders, SUM(o.revenue) AS Total_revenue
FROM fact_orders o
JOIN dim_customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.name, c.city
ORDER BY Total_revenue DESC;