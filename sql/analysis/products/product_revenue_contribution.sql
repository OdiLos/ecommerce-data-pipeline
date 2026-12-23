-- Business question: 
-- What percentage of total business revenue does each product contribute, 
-- and which products generate the largest share?

-- SQL Concepts: 
-- JOIN, CTEs, SUM(), GROUP BY, CROSS JOIN, ROUND(), calculated percentages

WITH product_performance AS (
    SELECT 
        p.product AS Product,
        p.category AS Category,
        SUM(o.revenue) AS Product_revenue
    FROM fact_orders o 
    JOIN dim_products p ON o.product_id = p.product_id
    GROUP BY p.product, p.category
),
    overall_revenue AS (
    SELECT SUM(revenue) AS Total_Revenue
    FROM fact_orders
)

SELECT 
    Product,
    Category,
    ROUND(Product_revenue * 100.0 / Total_Revenue, 2) AS Contribution_percentage
FROM product_performance
CROSS JOIN overall_revenue
ORDER BY Contribution_percentage DESC;