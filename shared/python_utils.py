"""Shared helper functions for Python data analysis exercises."""

from __future__ import annotations

import pandas as pd


def summarize_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Return a compact data-quality summary for each column."""
    return pd.DataFrame(
        {
            "dtype": df.dtypes.astype(str),
            "missing": df.isna().sum(),
            "missing_rate": df.isna().mean().round(4),
            "n_unique": df.nunique(dropna=True),
        }
    )
