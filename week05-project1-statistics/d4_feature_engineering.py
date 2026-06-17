"""D4: feature engineering placeholder for project 1."""

import pandas as pd


def add_user_features(events: pd.DataFrame) -> pd.DataFrame:
    features = events.groupby("user_id").agg(
        event_count=("event_name", "count"),
        active_days=("event_date", "nunique"),
    )
    return features.reset_index()
