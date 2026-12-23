-- Business question: 
-- Which customer cities generate the highest revenue, 
-- and how many orders and units sold contribute to that revenue?

-- SQL concepts: 
-- JOIN, CTEs, aggregation, GROUP BY, CROSS JOIN, calculated percentages.

WITH city_sales_performance AS (
    SELECT
        c.city AS City,
        SUM(o.revenue) AS City_Revenue,
        COUNT(o.order_id) AS Total_orders,
        SUM(o.quantity) AS Units_sold
    FROM fact_orders o 
    JOIN dim_customers c ON o.customer_id = c.customer_id
    GROUP BY c.city
),
    overall_revenue AS (
    SELECT SUM(revenue) AS Total_Revenue
    FROM fact_orders
)

SELECT 
    csp.City, 
    csp.City_Revenue, 
    csp.Total_orders,
    csp.Units_sold,
    ROUND(csp.City_Revenue * 100.0 / r.Total_Revenue, 2) AS Contribution_Percentage
FROM city_sales_performance csp 
CROSS JOIN overall_revenue r 
ORDER BY csp.City_Revenue DESC;