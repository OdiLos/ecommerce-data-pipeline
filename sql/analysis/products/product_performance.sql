-- Business Question:
-- Which products sell the most units and generate the highest revenue?

-- SQL Concepts:
-- JOIN, SUM, GROUP BY, ORDER BY

SELECT p.product AS Product, p.category AS Category, SUM(o.quantity) AS Units_Sold, SUM(o.revenue) AS Revenue
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
GROUP BY p.product, p.category
ORDER BY Revenue DESC;