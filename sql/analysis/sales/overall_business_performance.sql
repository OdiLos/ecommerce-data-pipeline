-- Business question: 
-- How is the e-commerce business performing overall 
-- in terms of revenue, orders, units sold and average order value?

-- SQL concepts: 
-- Aggregate functions, SUM(), COUNT(), calculated KPI (AOV).

WITH business_performance AS (
    SELECT 
        SUM(revenue) AS Total_Revenue,
        COUNT(order_id) AS Total_orders,
        SUM(quantity) AS Units_sold
    FROM fact_orders
)

SELECT 
    Total_Revenue,
    Total_orders,
    Units_sold,
    ROUND((Total_Revenue * 1.0 / Total_orders), 2) AS AOV
FROM business_performance
