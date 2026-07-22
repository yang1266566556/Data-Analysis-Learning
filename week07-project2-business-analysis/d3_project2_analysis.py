"""D3: Python-side checks after SQL extraction."""

import pandas as pd


def channel_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("channel", as_index=False)
        .agg(active_users=("active_users", "sum"), revenue=("revenue", "sum"))
        .assign(revenue_per_user=lambda x: x["revenue"].div(x["active_users"]))
        .sort_values("revenue", ascending=False)
    )
