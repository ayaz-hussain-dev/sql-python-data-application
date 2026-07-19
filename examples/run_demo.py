from pathlib import Path
from sales_analytics.db import connect, initialise_database
from sales_analytics.seed import seed_database
from sales_analytics.queries import revenue_by_month, top_products

with connect(Path("data/demo.db")) as connection:
    initialise_database(connection)
    print(seed_database(connection, days=60, average_orders_per_day=2, seed=42))
    print(revenue_by_month(connection))
    print(top_products(connection, 5))
