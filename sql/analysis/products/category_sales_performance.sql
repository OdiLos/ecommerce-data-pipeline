-- Business question: 
-- Which product categories generate the highest revenue, 
-- and how does their sales volume compare?

-- SQL Concepts: 
-- JOIN, SUM(), COUNT(DISTINCT), AVG(), GROUP BY, ORDER BY

SELECT 
    p.category AS Category,
    SUM(o.revenue) AS Product_revenue,
    SUM(o.quantity) AS Units_sold,
    COUNT(DISTINCT p.product_id) AS Products_in_category,
    ROUND(SUM(o.revenue) * 1.0 / COUNT(DISTINCT p.product_id),2) AS Average_revenue
FROM fact_orders o 
JOIN dim_products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY Product_revenue DESC;
