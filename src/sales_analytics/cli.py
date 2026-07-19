import argparse, json
from pathlib import Path
from .db import connect, initialise_database
from .exports import create_plots, write_csv, write_json
from .queries import revenue_by_month, top_products, customer_lifetime_value, order_status_summary
from .seed import seed_database

def parser():
    p = argparse.ArgumentParser(description="SQLite sales analytics application.")
    p.add_argument("--database", default="data/app.db")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    s = sub.add_parser("seed")
    s.add_argument("--days", type=int, default=365)
    s.add_argument("--average-orders", type=float, default=2.5)
    s.add_argument("--seed", type=int, default=42)
    r = sub.add_parser("report")
    r.add_argument("--output-dir", default="outputs")
    r.add_argument("--top", type=int, default=10)
    r.add_argument("--plots", action="store_true")
    a = sub.add_parser("all")
    a.add_argument("--days", type=int, default=365)
    a.add_argument("--average-orders", type=float, default=2.5)
    a.add_argument("--seed", type=int, default=42)
    a.add_argument("--output-dir", default="outputs")
    a.add_argument("--top", type=int, default=10)
    a.add_argument("--plots", action="store_true")
    return p

def reports(connection, output_dir, top, plots):
    out = Path(output_dir)
    revenue = revenue_by_month(connection)
    products = top_products(connection, top)
    customers = customer_lifetime_value(connection)
    statuses = order_status_summary(connection)
    paths = {
        "revenue": str(write_csv(revenue, out/"revenue_by_month.csv")),
        "products": str(write_csv(products, out/"top_products.csv")),
        "customers": str(write_csv(customers, out/"customer_lifetime_value.csv")),
        "summary": str(write_json({
            "order_status": statuses,
            "total_paid_revenue": round(sum(r["revenue"] for r in revenue), 2),
            "months": len(revenue)}, out/"run_summary.json"))
    }
    if plots:
        paths["plots"] = [str(x) for x in create_plots(revenue, products, out/"figures")]
    return paths

def main(argv=None):
    a = parser().parse_args(argv)
    with connect(a.database) as connection:
        initialise_database(connection)
        if a.command == "init":
            print(f"Initialised {a.database}")
            return 0
        if a.command in {"seed", "all"}:
            print(json.dumps(seed_database(connection, a.days, a.average_orders, a.seed), indent=2))
            if a.command == "seed":
                return 0
        print(json.dumps(reports(connection, a.output_dir, a.top, a.plots), indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
