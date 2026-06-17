"""D7 weekly assignment: clean data and output five e-commerce metrics."""

import pandas as pd


def compute_metrics(orders: pd.DataFrame) -> pd.Series:
    return pd.Series(
        {
            "total_revenue": orders["revenue"].sum(),
            "total_orders": orders["order_id"].nunique(),
            "avg_order_value": orders["revenue"].sum() / orders["order_id"].nunique(),
            "unique_customers": orders["user_id"].nunique(),
            "revenue_per_customer": orders["revenue"].sum() / orders["user_id"].nunique(),
        }
    )


# Replace this sample with a real e-commerce dataset.
sample_orders = pd.DataFrame(
    {
        "order_id": [1, 2, 3],
        "user_id": [101, 101, 102],
        "revenue": [120, 80, 200],
    }
)

print(compute_metrics(sample_orders))
