-- Business question: 
-- Which products generate more revenue than 
-- the average product revenue within their own category?

-- SQL Concepts:
-- Multiple CTEs, aggregation, JOIN, comparison

WITH product_revenue AS (
    SELECT p.product_id, p.product, p.category, SUM(o.revenue) AS total_revenue
    FROM fact_orders o 
    JOIN dim_products p ON o.product_id = p.product_id
    GROUP BY p.product_id, p.product, p.category
    ),
    category_revenue AS (
    SELECT category, AVG(total_revenue) AS category_average
    FROM product_revenue
    GROUP BY category
    )

SELECT pr.product AS Product, pr.category AS Category, pr.total_revenue AS Total_Revenue, cr.category_average AS Category_Average
FROM product_revenue pr
JOIN category_revenue cr ON pr.category = cr.category
WHERE pr.total_revenue > cr.category_average
ORDER BY Category, Total_Revenue DESC;
