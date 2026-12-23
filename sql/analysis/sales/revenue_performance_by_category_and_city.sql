-- Business question: 
-- Which product categories and customer cities 
-- are the strongest contributors to overall business revenue?

-- SQL Concepts: 
-- Multiple JOINs, CTEs, SUM(), GROUP BY, CROSS JOIN, ROUND(), RANK(), LIMIT

WITH category_city_performance AS (
    SELECT 
        p.category AS Category,
        c.city AS City,
        SUM(o.revenue) AS Product_revenue,
        SUM(o.quantity) AS Units_sold
    FROM fact_orders o 
    JOIN dim_products p ON o.product_id = p.product_id
    JOIN dim_customers c ON o.customer_id = c.customer_id
    GROUP BY p.category, c.city
),
    overall_revenue AS (
    SELECT SUM(revenue) AS Total_Revenue
    FROM fact_orders
)

SELECT
    cc.Category,
    cc.City,
    cc.Product_revenue,
    ROUND(cc.Product_revenue * 100.0 / r.Total_Revenue, 2) AS Contribution_percentage,
    cc.Units_sold,
    RANK() OVER (ORDER BY cc.Product_revenue DESC) AS Rank
FROM category_city_performance cc 
CROSS JOIN overall_revenue r 
ORDER BY Rank ASC
LIMIT 5;
