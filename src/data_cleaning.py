import pandas as pd

RAW_PATH = "data/raw/rit_opportunity_data.csv"
INTERMEDIATE_PATH = "data/processed/cleaned_data_intermediate.csv"

DATE_COLS = [
    "LearnerSignUpDateTime",
    "OpportunityEndDate",
    "EntryCreatedAt",
    "ApplyDate",
    "OpportunityStartDate",
    "DateOfBirth",
]


def clean_data(raw_path: str = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(raw_path)

    print(f"Initial shape: {df.shape}")

    for col in DATE_COLS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    duplicate_count = df.duplicated().sum()
    print(f"Exact duplicate rows: {duplicate_count}")

    if "InstitutionName" in df.columns:
        df["InstitutionName"] = (
            df["InstitutionName"].astype("string").str.strip().str.title()
        )

    if "days_to_apply" not in df.columns:
        df["days_to_apply"] = (
            df["ApplyDate"] - df["LearnerSignUpDateTime"]
        ).dt.days

    negative_count = (df["days_to_apply"] < 0).sum()
    print(f"Negative days-to-apply records: {negative_count}")

    df["negative_days_to_apply_flag"] = (df["days_to_apply"] < 0).astype(int)

    df.to_csv(INTERMEDIATE_PATH, index=False)
    print(f"Saved cleaned intermediate data to {INTERMEDIATE_PATH}")

    return df


if __name__ == "__main__":
    clean_data()
