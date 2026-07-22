"""D1: build a readable metric trend chart with matplotlib."""

import pandas as pd
import matplotlib.pyplot as plt


def plot_daily_metric(df: pd.DataFrame, date_col: str, value_col: str) -> None:
    daily = df.groupby(date_col, as_index=False)[value_col].sum()
    ax = daily.plot(x=date_col, y=value_col, marker="o", figsize=(8, 4))
    ax.set(title=f"Daily {value_col}", xlabel="Date", ylabel=value_col)
    ax.grid(alpha=0.25)
    plt.tight_layout()
    plt.show()
