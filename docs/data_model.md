# Data model

```text
customers 1 ─── * orders 1 ─── * order_items * ─── 1 products
```

Money is stored as integer pence. Each order item stores the price paid at the
time of purchase, so historical revenue remains stable if a product price
changes later.
