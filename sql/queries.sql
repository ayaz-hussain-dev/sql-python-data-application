-- Revenue by month
SELECT substr(o.ordered_at, 1, 7) AS month,
       ROUND(SUM(oi.quantity * oi.unit_price_cents) / 100.0, 2) AS revenue,
       COUNT(DISTINCT o.order_id) AS paid_orders
FROM orders o JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'paid'
GROUP BY month ORDER BY month;

-- Products ranked by paid revenue
SELECT p.sku, p.name, p.category, SUM(oi.quantity) AS units_sold,
       ROUND(SUM(oi.quantity * oi.unit_price_cents) / 100.0, 2) AS revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
JOIN orders o ON o.order_id = oi.order_id
WHERE o.status = 'paid'
GROUP BY p.product_id
ORDER BY revenue DESC, p.sku;
