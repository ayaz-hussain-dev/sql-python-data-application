import tempfile, unittest
from pathlib import Path
from sales_analytics.db import connect, initialise_database
from sales_analytics.seed import seed_database
from sales_analytics.queries import revenue_by_month, top_products, customer_lifetime_value, order_status_summary

class QueryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.connection = connect(Path(self.temp.name)/"test.db")
        initialise_database(self.connection)
        seed_database(self.connection, days=90, average_orders_per_day=2, seed=9)
    def tearDown(self):
        self.connection.close()
        self.temp.cleanup()
    def test_revenue_order(self):
        rows = revenue_by_month(self.connection)
        self.assertEqual([r["month"] for r in rows], sorted(r["month"] for r in rows))
    def test_top_limit(self):
        self.assertLessEqual(len(top_products(self.connection, 3)), 3)
    def test_ltv_descending(self):
        values = [r["lifetime_value"] for r in customer_lifetime_value(self.connection)]
        self.assertEqual(values, sorted(values, reverse=True))
    def test_status_total(self):
        actual = sum(r["order_count"] for r in order_status_summary(self.connection))
        expected = self.connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()
