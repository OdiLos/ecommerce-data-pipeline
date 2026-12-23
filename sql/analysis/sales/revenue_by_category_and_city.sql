-- Business Question:
-- Which product categories generate the most revenue in each customer city?

-- SQL Concepts:
-- Multiple JOINs, SUM, GROUP BY

SELECT p.category AS Category, c.city AS City, SUM(o.revenue) AS Total_Revenue
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
JOIN dim_customers c ON o.customer_id = c.customer_id
GROUP BY p.category, c.city
ORDER BY Total_Revenue DESC;





