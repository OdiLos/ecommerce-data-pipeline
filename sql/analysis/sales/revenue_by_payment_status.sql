-- Business question: 
-- How does revenue and order volume differ across payment statuses?

-- SQL concepts: 
-- JOIN, CTEs, SUM(), COUNT(), GROUP BY, CROSS JOIN, calculated percentages.

WITH orders_per_status AS (
    SELECT
        payment_status AS Payment_Status,
        SUM(revenue) AS Total_Revenue,
        COUNT(order_id) AS Orders_per_status
    FROM fact_orders
    GROUP BY payment_status
),
    total_orders AS (
    SELECT COUNT(order_id) AS total_order_count
    FROM fact_orders
)

SELECT 
        os.Payment_status,
        os.Total_Revenue,
        os.Orders_per_status,
        (os.Orders_per_status * 100.0 / ot.total_order_count ) AS Order_percentage
    FROM orders_per_status os
    CROSS JOIN total_orders ot
    ORDER BY Total_Revenue DESC;