-- Business Question:
-- Which product categories generate the highest total revenue?

SELECT p.category AS Category, SUM(o.revenue) AS Total_Revenue
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY Total_Revenue DESC;