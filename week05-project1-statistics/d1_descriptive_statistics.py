"""D1: reusable descriptive summary for project 1."""

import pandas as pd


def summarize_numeric(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    summary = df[columns].describe().T
    summary["missing"] = df[columns].isna().sum()
    summary["missing_rate"] = summary["missing"].div(len(df))
    return summary.reset_index(names="feature")
