-- Business question: 
-- Who are the top five customers by total spending, 
-- and how many orders has each customer placed?

-- SQL Concepts: 
-- JOIN, SUM(), COUNT(), GROUP BY, ORDER BY, LIMIT

SELECT 
    c.name AS Customer,
    c.city AS City, 
    COUNT(o.order_id) AS Customer_orders,
    SUM(o.revenue) AS Customer_revenue
FROM fact_orders o 
JOIN dim_customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.name, c.city
ORDER BY Customer_revenue DESC
LIMIT 5;