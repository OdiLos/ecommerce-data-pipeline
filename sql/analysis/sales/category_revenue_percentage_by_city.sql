-- Business question: 
-- What percentage of each city's total revenue comes from each product category?

-- SQL Concepts:
-- CTEs, multiple JOINs, aggregation, calculated percentage

WITH total_revenue_by_city AS (
    SELECT c.city, SUM(o.revenue) AS total_city_revenue
    FROM fact_orders o
    JOIN dim_customers c ON o.customer_id = c.customer_id
    GROUP BY c.city
),

    category_revenue_by_city AS (
    SELECT c.city, p.category, SUM(o.revenue) AS category_revenue
    FROM fact_orders o 
    JOIN dim_customers c ON o.customer_id = c.customer_id
    JOIN dim_products p ON o.product_id = p.product_id
    GROUP BY c.city, p.category
)

SELECT cat.category AS Category, cat.city AS City, (cat.category_revenue * 100.0 / tc.total_city_revenue) AS Percentage_of_Total_Revenue
FROM category_revenue_by_city cat
JOIN total_revenue_by_city tc ON cat.city = tc.city
GROUP BY cat.category, cat.city
ORDER BY Percentage_of_Total_Revenue DESC;
