-- Business question: 
-- How does each order's revenue compare with the revenue of the previous order?

SELECT 
    order_id, 
    revenue, 
    (revenue - LAG(revenue) OVER (
        ORDER BY order_id ASC
    )) AS Revenue_Difference
FROM fact_orders
ORDER BY order_id ASC;