"""D5: calculate funnel conversion and cohort retention tables."""

import pandas as pd


def funnel_rates(funnel_counts: pd.Series) -> pd.DataFrame:
    first = funnel_counts.iloc[0]
    return pd.DataFrame(
        {
            "count": funnel_counts,
            "step_rate": funnel_counts.div(funnel_counts.shift(1)).fillna(1.0),
            "overall_rate": funnel_counts.div(first),
        }
    )


def cohort_retention(events: pd.DataFrame) -> pd.DataFrame:
    data = events.copy()
    data["event_date"] = pd.to_datetime(data["event_date"])
    data["cohort_month"] = data.groupby("user_id")["event_date"].transform("min").dt.to_period("M")
    data["event_month"] = data["event_date"].dt.to_period("M")
    active = data.drop_duplicates(["cohort_month", "event_month", "user_id"])
    counts = active.groupby(["cohort_month", "event_month"])["user_id"].nunique()
    return counts.div(counts.groupby(level=0).transform("first")).unstack()
