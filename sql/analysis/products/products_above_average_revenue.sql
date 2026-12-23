-- Business question: 
-- Which products generate more revenue than the average product revenue?

-- SQL Concepts:
-- CTE, aggregation, scalar subquery

WITH product_revenue AS (
    SELECT p.product_id, p.product, SUM(o.revenue) AS total_product_revenue
    FROM fact_orders o 
    JOIN dim_products p ON o.product_id = p.product_id
    GROUP BY p.product, p.product_id
)

SELECT product AS Product, total_product_revenue AS Total_Revenue
FROM product_revenue
WHERE total_product_revenue > (
    SELECT AVG(total_product_revenue)
    FROM product_revenue
)
ORDER BY Total_Revenue DESC;