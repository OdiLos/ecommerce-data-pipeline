-- Business question: 
-- How do products rank against each other based on total revenue?

-- SQL Concepts:
-- Window functions, RANK

WITH product_revenue AS (
    SELECT p.product_id, p.product, p.category, SUM(o.revenue) AS total_product_revenue
    FROM fact_orders o 
    JOIN dim_products p ON o.product_id = p.product_id
    GROUP BY p.product, p.product_id, p.category
)

SELECT 
    product AS Product, 
    category AS Category, 
    total_product_revenue AS Total_Revenue, 
    RANK() OVER (ORDER BY total_product_revenue DESC) AS Rank
FROM product_revenue
ORDER BY Rank ASC;

SELECT name
FROM sqlite_master
WHERE type = 'table';