"""D2: compare a metric across segments and annotate the business question."""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def plot_segment_distribution(df: pd.DataFrame, segment_col: str, value_col: str) -> None:
    sns.set_theme(style="whitegrid")
    sns.boxplot(data=df, x=segment_col, y=value_col)
    plt.title(f"{value_col} by {segment_col}")
    plt.xlabel(segment_col)
    plt.ylabel(value_col)
    plt.tight_layout()
    plt.show()
