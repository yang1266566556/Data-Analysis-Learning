"""D6: project 1 main Python workflow placeholder."""

import pandas as pd


def build_funnel(events: pd.DataFrame) -> pd.DataFrame:
    return events.groupby("event_name")["user_id"].nunique().reset_index(name="users")


if __name__ == "__main__":
    sample = pd.DataFrame(
        {
            "user_id": [1, 1, 2, 3, 3],
            "event_name": ["view", "purchase", "view", "view", "cart"],
        }
    )
    print(build_funnel(sample))
