-- Business question: 
-- How does cumulative revenue grow as we move through individual orders?

-- SQL Concepts:
-- 	Window functions, SUM OVER, ORDER BY

SELECT 
    order_id, 
    revenue, 
    SUM(revenue) OVER (
        ORDER BY order_id ASC
    ) AS Cumulative_Revenue
FROM fact_orders
