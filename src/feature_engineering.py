import numpy as np
import pandas as pd

INTERMEDIATE_PATH = "data/processed/cleaned_data_intermediate.csv"
OUTPUT_PATH = "data/processed/cleaned_data_with_features.csv"

ENGAGED_STATUSES = ["Team Allocated", "Started", "Rewards Award"]
REFERENCE_DATE = pd.Timestamp("2024-03-31")


def engineer_features(input_path: str = INTERMEDIATE_PATH) -> pd.DataFrame:
    df = pd.read_csv(input_path)

    df["Age"] = (
        REFERENCE_DATE.year
        - df["DateOfBirth"].dt.year
        - (
            (REFERENCE_DATE.month < df["DateOfBirth"].dt.month)
            | (
                (REFERENCE_DATE.month == df["DateOfBirth"].dt.month)
                & (REFERENCE_DATE.day < df["DateOfBirth"].dt.day)
            )
        ).astype(int)
    )

    df["Age_Group"] = pd.cut(
        df["Age"],
        bins=[0, 17, 22, 26, 30, np.inf],
        labels=["Under 18", "18-22", "23-26", "27-30", "31+"],
        right=True,
    )

    df["ApplyYear"] = df["ApplyDate"].dt.year
    df["ApplyMonth"] = df["ApplyDate"].dt.month
    df["ApplyDayOfWeek"] = df["ApplyDate"].dt.dayofweek
    df["apply_YM"] = df["ApplyDate"].dt.to_period("M").astype(str)

    df["opp_duration_days"] = (
        df["OpportunityEndDate"] - df["OpportunityStartDate"]
    ).dt.days

    df["Engaged_Flag"] = (
        df["StatusDescription"].isin(ENGAGED_STATUSES).astype(int)
    )

    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved {len(df)} records to {OUTPUT_PATH}")
    print(df["Engaged_Flag"].value_counts(normalize=True))

    return df


if __name__ == "__main__":
    engineer_features()
