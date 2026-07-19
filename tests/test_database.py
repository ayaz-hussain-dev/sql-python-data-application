import tempfile, unittest
from pathlib import Path
from sales_analytics.db import connect, initialise_database
from sales_analytics.seed import seed_database

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.connection = connect(Path(self.temp.name)/"test.db")
        initialise_database(self.connection)
    def tearDown(self):
        self.connection.close()
        self.temp.cleanup()
    def test_tables(self):
        tables = {r[0] for r in self.connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertTrue({"customers","products","orders","order_items"} <= tables)
    def test_seed_deterministic(self):
        first = seed_database(self.connection, days=10, average_orders_per_day=2, seed=4)
        snap1 = tuple(self.connection.execute(
            "SELECT COUNT(*), SUM(quantity) FROM order_items").fetchone())
        second = seed_database(self.connection, days=10, average_orders_per_day=2, seed=4)
        snap2 = tuple(self.connection.execute(
            "SELECT COUNT(*), SUM(quantity) FROM order_items").fetchone())
        self.assertEqual(first, second)
        self.assertEqual(snap1, snap2)

if __name__ == "__main__":
    unittest.main()
