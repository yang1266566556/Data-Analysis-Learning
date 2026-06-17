"""D3: pivot, melt, stack, and unstack."""

import pandas as pd


long_df = pd.DataFrame(
    {
        "date": ["2026-07-01", "2026-07-01", "2026-07-02", "2026-07-02"],
        "channel": ["search", "social", "search", "social"],
        "revenue": [1000, 600, 1200, 750],
    }
)

wide_df = long_df.pivot_table(index="date", columns="channel", values="revenue", aggfunc="sum")
back_to_long = wide_df.reset_index().melt(id_vars="date", var_name="channel", value_name="revenue")

print(wide_df)
print(back_to_long)
