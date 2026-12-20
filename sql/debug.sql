SELECT COUNT(*)
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id;


SELECT COUNT(*)
FROM orders o
JOIN products p
    ON o.product = p.product;


SELECT COUNT(*)
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN products p
    ON o.product = p.product;