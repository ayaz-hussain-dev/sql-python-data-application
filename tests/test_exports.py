import csv, tempfile, unittest
from pathlib import Path
from sales_analytics.exports import write_csv, write_json

class ExportTests(unittest.TestCase):
    def test_exports(self):
        with tempfile.TemporaryDirectory() as d:
            csv_path = write_csv([{"name":"test","value":3}], Path(d)/"out.csv")
            json_path = write_json({"ok":True}, Path(d)/"out.json")
            self.assertTrue(csv_path.exists() and json_path.exists())
            with csv_path.open(encoding="utf-8") as f:
                self.assertEqual(list(csv.DictReader(f))[0]["name"], "test")

if __name__ == "__main__":
    unittest.main()
