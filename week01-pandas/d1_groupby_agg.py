"""D1: groupby + agg multi-level aggregation."""

import pandas as pd


sales = pd.DataFrame(
    {
        "date": pd.to_datetime(["2026-07-01", "2026-07-01", "2026-07-02", "2026-07-02"]),
        "region": ["East", "East", "West", "West"],
        "category": ["A", "B", "A", "B"],
        "revenue": [1200, 800, 950, 1100],
        "orders": [12, 8, 10, 11],
    }
)

result = (
    sales.groupby(["region", "category"])
    .agg(total_revenue=("revenue", "sum"), avg_order_value=("revenue", "mean"), orders=("orders", "sum"))
    .reset_index()
)

print(result)
