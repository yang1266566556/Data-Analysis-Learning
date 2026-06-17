"""D5: matplotlib and seaborn quick practice."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


df = pd.DataFrame(
    {
        "segment": ["A", "A", "B", "B", "C", "C"],
        "revenue": [100, 120, 80, 90, 160, 170],
        "conversion_rate": [0.10, 0.12, 0.08, 0.09, 0.15, 0.16],
    }
)

sns.boxplot(data=df, x="segment", y="revenue")
plt.title("Revenue by Segment")
plt.show()
