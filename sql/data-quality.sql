
-- SQL data quality checks.

-- 1. Every order belongs to an existing customer.
SELECT o.*
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;

-- 2. No two customers share an email address.
SELECT email, COUNT(*) AS duplicate
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- 3. Every order item has a quantity of at least 1.
SELECT *
FROM order_items
WHERE quantity < 1;

-- 4. No product has negative stock.
SELECT *
FROM products p
WHERE p.stock < 0;

-- 5. Every order has at least one item.
SELECT o.*
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
WHERE oi.order_id IS NULL;
