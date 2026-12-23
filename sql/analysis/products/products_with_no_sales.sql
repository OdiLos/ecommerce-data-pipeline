-- Business question: 
-- Which products in the product dimension have never generated a sale?

-- SQL Concepts:
-- NOT EXISTS, correlated subquery

SELECT p.product AS Product, p.category AS Category
FROM dim_products p 
WHERE NOT EXISTS (
    SELECT 1
    FROM fact_orders o 
    WHERE p.product_id = o.product_id
)
ORDER BY Product ASC;