"""D2: compare apply, lambda, map, and transform."""

import pandas as pd


df = pd.DataFrame(
    {
        "user_id": [1, 2, 3, 4],
        "segment": ["new", "returning", "new", "vip"],
        "revenue": [99, 240, 80, 600],
    }
)

segment_multiplier = {"new": 1.0, "returning": 1.1, "vip": 1.2}

df["segment_score"] = df["segment"].map(segment_multiplier)
df["revenue_level"] = df["revenue"].apply(lambda x: "high" if x >= 200 else "low")
df["centered_revenue"] = df.groupby("segment")["revenue"].transform(lambda x: x - x.mean())

print(df)
