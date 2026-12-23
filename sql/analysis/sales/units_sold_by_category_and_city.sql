-- Business Question:
-- Which product categories are most popular among customers in each city, 
-- based on the number of units sold?

-- SQL Concepts:
-- Multiple JOINs, SUM, GROUP BY

SELECT p.category AS Category, c.city AS City, SUM(o.quantity) AS Units_sold
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
JOIN dim_customers c ON o.customer_id = c.customer_id
GROUP BY p.category, c.city
ORDER BY Units_sold DESC;