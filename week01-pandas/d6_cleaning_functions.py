"""D6: missing value and outlier cleaning functions."""

import pandas as pd


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned = cleaned.drop_duplicates()
    cleaned["revenue"] = pd.to_numeric(cleaned["revenue"], errors="coerce")
    cleaned["revenue"] = cleaned["revenue"].fillna(cleaned["revenue"].median())
    upper = cleaned["revenue"].quantile(0.99)
    cleaned.loc[cleaned["revenue"] > upper, "revenue"] = upper
    return cleaned


dirty = pd.DataFrame({"order_id": [1, 1, 2, 3], "revenue": [100, 100, None, 999999]})
print(clean_sales_data(dirty))
