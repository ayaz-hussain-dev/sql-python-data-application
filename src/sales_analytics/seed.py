from datetime import date, timedelta
import random

PRODUCTS = [
    ("AERO-101", "AeroPress Coffee Maker", "Kitchen", 3499),
    ("DESK-220", "Adjustable Laptop Stand", "Office", 4299),
    ("CABL-310", "USB-C Cable", "Electronics", 1299),
    ("KEYB-410", "Mechanical Keyboard", "Electronics", 7999),
    ("NOTE-510", "Hardback Notebook", "Office", 1599),
    ("BOTT-610", "Insulated Water Bottle", "Lifestyle", 2499),
    ("LAMP-710", "LED Desk Lamp", "Office", 3899),
    ("HUB-810", "Seven-Port USB Hub", "Electronics", 4599),
]
REGIONS = ["London", "South East", "Midlands", "North West", "Scotland"]
NAMES = ["Amina Khan", "Daniel Reed", "Sophie Patel", "Omar Ali", "Grace Morgan",
         "Noah Williams", "Hannah Evans", "Yusuf Mahmood", "Emily Clarke",
         "Adam Taylor", "Sara Ahmed", "James Wilson"]

def seed_database(connection, days=365, average_orders_per_day=2.5, seed=42,
                  end_date=date(2025, 12, 31)):
    if days <= 0 or average_orders_per_day <= 0:
        raise ValueError("days and average_orders_per_day must be positive")
    rng = random.Random(seed)
    for table in ("order_items", "orders", "products", "customers"):
        connection.execute(f"DELETE FROM {table}")
    start = end_date - timedelta(days=days - 1)
    customers = []
    for i, name in enumerate(NAMES, 1):
        email = name.lower().replace(" ", ".") + "@example.com"
        created = start - timedelta(days=rng.randint(0, 180))
        customers.append((i, name, email, rng.choice(REGIONS), created.isoformat()))
    connection.executemany(
        "INSERT INTO customers VALUES (?, ?, ?, ?, ?)", customers)
    connection.executemany(
        "INSERT INTO products VALUES (?, ?, ?, ?, ?)",
        [(i, *product) for i, product in enumerate(PRODUCTS, 1)]
    )
    order_id = item_id = 1
    order_count = item_count = 0
    for offset in range(days):
        current = start + timedelta(days=offset)
        base = int(average_orders_per_day)
        extra = 1 if rng.random() < average_orders_per_day - base else 0
        daily = max(0, base + extra + rng.choice([-1, 0, 0, 0, 1]))
        for _ in range(daily):
            status = rng.choices(["paid", "refunded", "cancelled"], [0.88, 0.07, 0.05])[0]
            ordered_at = f"{current.isoformat()}T{rng.randint(8,21):02d}:{rng.randint(0,59):02d}:00"
            connection.execute("INSERT INTO orders VALUES (?, ?, ?, ?)",
                               (order_id, rng.randint(1, len(customers)), ordered_at, status))
            for product_id in rng.sample(range(1, len(PRODUCTS)+1), rng.randint(1, 3)):
                connection.execute("INSERT INTO order_items VALUES (?, ?, ?, ?, ?)",
                                   (item_id, order_id, product_id, rng.randint(1, 3),
                                    PRODUCTS[product_id-1][3]))
                item_id += 1
                item_count += 1
            order_id += 1
            order_count += 1
    connection.commit()
    return {"customers": len(customers), "products": len(PRODUCTS),
            "orders": order_count, "order_items": item_count}
