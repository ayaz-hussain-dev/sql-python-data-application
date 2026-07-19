# SQL + Python Data Application

A sales analytics application combining Python with SQLite. It creates a
relational schema, generates deterministic sample transactions, runs reusable
SQL analytics queries and exports results to CSV, JSON and optional charts.

## Features

- Customers, products, orders and order-item schema
- Foreign keys, constraints and indexes
- Deterministic data generation
- Revenue by month
- Product ranking by paid revenue
- Customer lifetime value
- Order-status summary
- CSV, JSON and optional Matplotlib exports
- Unit tests and GitHub Actions CI

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[plot]"
```

## Run

```powershell
sales-analytics all --plots
```

This creates `data/app.db` and writes reports into `outputs/`.

Use a larger data set:

```powershell
sales-analytics --database data/app.db all --days 730 --average-orders 4 --seed 7 --plots
```

The stages can also be run separately:

```powershell
sales-analytics init
sales-analytics seed --days 365
sales-analytics report --top 5 --plots
```

## Test

```powershell
python -m unittest discover -s tests -v
```

Money is stored as integer pence to avoid floating-point rounding errors. The
price paid is copied into each order item so historic reporting remains
accurate. See [`docs/data_model.md`](docs/data_model.md).
