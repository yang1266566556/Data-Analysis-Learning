"""D5: time series resample, shift, and rolling."""

import pandas as pd


df = pd.DataFrame(
    {
        "date": pd.date_range("2026-07-01", periods=14, freq="D"),
        "revenue": [100, 120, 90, 160, 180, 130, 170, 190, 210, 200, 230, 250, 240, 260],
    }
).set_index("date")

df["previous_day_revenue"] = df["revenue"].shift(1)
df["rolling_7d_revenue"] = df["revenue"].rolling(window=7).mean()
weekly = df["revenue"].resample("W").sum()

print(df)
print(weekly)
