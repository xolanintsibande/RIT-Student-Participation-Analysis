import pandas as pd
import numpy as np

INPUT_PATH = "data/processed/cleaned_data.csv"
OUTPUT_PATH = "data/processed/cleaned_data_with_features.csv"

df = pd.read_csv(INPUT_PATH)

df["days_to_apply"] = (
    df["ApplyDate"] - df["LearnerSignUpDateTime"]
).dt.days

df["negative_days_to_apply_flag"] = (df["days_to_apply"] < 0).astype(int)

reference_date = pd.Timestamp("2024-03-31")

df["Age"] = (
    reference_date.year
    - df["DateOfBirth"].dt.year
    - (
        (reference_date.month < df["DateOfBirth"].dt.month)
        | (
            (reference_date.month == df["DateOfBirth"].dt.month)
            & (reference_date.day < df["DateOfBirth"].dt.day)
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

engaged_statuses = ["Team Allocated", "Started", "Rewards Award"]

df["Engaged_Flag"] = df["StatusDescription"].isin(engaged_statuses).astype(int)

df.to_csv(OUTPUT_PATH, index=False)

print(f"Saved {len(df)} records to {OUTPUT_PATH}")
print(df["Engaged_Flag"].value_counts(normalize=True))
print(f"Negative days-to-apply records: {df['negative_days_to_apply_flag'].sum()}")
