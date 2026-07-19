import csv, json
from pathlib import Path

def write_csv(rows, destination):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return path
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return path

def write_json(data, destination):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return path

def create_plots(revenue, products, output_dir):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return []
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    paths = []
    if revenue:
        path = output / "revenue_by_month.png"
        plt.figure()
        plt.plot([r["month"] for r in revenue], [r["revenue"] for r in revenue], marker="o")
        plt.xticks(rotation=45, ha="right")
        plt.xlabel("Month"); plt.ylabel("Revenue (£)"); plt.title("Paid revenue by month")
        plt.tight_layout(); plt.savefig(path, dpi=150); plt.close()
        paths.append(path)
    if products:
        path = output / "top_products.png"
        rows = list(reversed(products))
        plt.figure()
        plt.barh([r["sku"] for r in rows], [r["revenue"] for r in rows])
        plt.xlabel("Revenue (£)"); plt.ylabel("SKU"); plt.title("Top products")
        plt.tight_layout(); plt.savefig(path, dpi=150); plt.close()
        paths.append(path)
    return paths
