-- Rule 1: Every order belongs to a customer that exists.
-- Result: broken, 3 orders (1, 24, 48) point to customer ids 9001-9003 that don't exist.
SELECT o.id, o.customer_id
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id
WHERE c.id IS NULL;

-- Rule 2: No two customers share an email address.
-- Result: broken, 2 emails are each shared by 2 customers.
SELECT email, COUNT(*) AS customers_with_email
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3: Every order item has a quantity of at least 1.
-- Result: broken, 4 order items have a quantity below 1.
SELECT *
FROM order_items
WHERE quantity < 1 OR quantity IS NULL;

-- Rule 4: No product has negative stock.
-- Result: holds, 0 rows.
SELECT *
FROM products
WHERE stock < 0;

-- Proof that the Rule 4 query works: these should return rows.
SELECT name, stock FROM products WHERE stock < 10;  -- 4 rows
SELECT MIN(stock) FROM products;                    -- 0

-- Rule 5: Every order has at least one item.
-- Result: broken, 2 orders (11 shipped, 36 pending) have no items.
SELECT o.id, o.status
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
WHERE oi.id IS NULL;

-- Stretch: An order's total equals the sum of quantity x unit price across its items.
-- Result: broken, order 57's total is 477.90 but its items add up to 467.90 (10.00 too high).
-- Only checks orders that have items; orders with none are covered by Rule 5.
SELECT o.id,
       o.total,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS items_total
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
GROUP BY o.id, o.total
HAVING ABS(o.total - SUM(oi.quantity * oi.unit_price)) > 0.01;
