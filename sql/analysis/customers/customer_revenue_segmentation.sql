-- Business question: 
-- How can customers be segmented into spending categories based on their total revenue?

-- SQL Concepts: 
-- JOIN, SUM(), GROUP BY, CASE WHEN, ORDER BY

SELECT 
    c.name AS Customer,
    c.city AS City, 
    SUM(o.revenue) AS Customer_revenue,
    CASE
        WHEN SUM(o.revenue) < 200 THEN 'Low value'
        WHEN SUM(o.revenue) BETWEEN 200 AND 500 THEN 'Medium value'
        ELSE 'High value'
    END AS Spending_Category
FROM fact_orders o 
JOIN dim_customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.name, c.city
ORDER BY Customer_revenue DESC
