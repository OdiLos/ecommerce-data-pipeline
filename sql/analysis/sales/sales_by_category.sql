-- Business Question:
-- Which product categories generate the highest total revenue?

-- SQL Concepts:
-- JOIN, SUM, GROUP BY, ORDER BY

SELECT p.category AS Category, SUM(o.revenue) AS Total_Revenue
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY Total_Revenue DESC;