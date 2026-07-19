def _dicts(rows):
    return [dict(row) for row in rows]

def revenue_by_month(connection):
    return _dicts(connection.execute("""
        SELECT substr(o.ordered_at,1,7) month,
               ROUND(SUM(oi.quantity*oi.unit_price_cents)/100.0,2) revenue,
               COUNT(DISTINCT o.order_id) paid_orders
        FROM orders o JOIN order_items oi ON oi.order_id=o.order_id
        WHERE o.status='paid'
        GROUP BY month ORDER BY month
    """).fetchall())

def top_products(connection, limit=10):
    if limit <= 0:
        raise ValueError("limit must be positive")
    return _dicts(connection.execute("""
        SELECT p.sku, p.name, p.category, SUM(oi.quantity) units_sold,
               ROUND(SUM(oi.quantity*oi.unit_price_cents)/100.0,2) revenue
        FROM products p
        JOIN order_items oi ON oi.product_id=p.product_id
        JOIN orders o ON o.order_id=oi.order_id
        WHERE o.status='paid'
        GROUP BY p.product_id ORDER BY revenue DESC, p.sku LIMIT ?
    """, (limit,)).fetchall())

def customer_lifetime_value(connection, limit=20):
    if limit <= 0:
        raise ValueError("limit must be positive")
    return _dicts(connection.execute("""
        SELECT c.customer_id, c.name, c.region,
               COUNT(DISTINCT CASE WHEN o.status='paid' THEN o.order_id END) paid_orders,
               ROUND(COALESCE(SUM(CASE WHEN o.status='paid'
                   THEN oi.quantity*oi.unit_price_cents ELSE 0 END),0)/100.0,2) lifetime_value
        FROM customers c
        LEFT JOIN orders o ON o.customer_id=c.customer_id
        LEFT JOIN order_items oi ON oi.order_id=o.order_id
        GROUP BY c.customer_id ORDER BY lifetime_value DESC, c.customer_id LIMIT ?
    """, (limit,)).fetchall())

def order_status_summary(connection):
    return _dicts(connection.execute(
        "SELECT status, COUNT(*) order_count FROM orders GROUP BY status ORDER BY status"
    ).fetchall())
