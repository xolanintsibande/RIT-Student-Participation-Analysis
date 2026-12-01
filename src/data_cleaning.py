import pandas as pd

RAW_PATH = "data/raw/rit_opportunity_data.csv"
OUTPUT_PATH = "data/processed/cleaned_data.csv"

date_cols = [
    "LearnerSignUpDateTime",
    "OpportunityEndDate",
    "EntryCreatedAt",
    "ApplyDate",
    "OpportunityStartDate",
    "DateOfBirth",
]

df = pd.read_csv(RAW_PATH)

df.columns = df.columns.str.strip()

for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df["InstitutionName"] = df["InstitutionName"].astype(str).str.strip().str.title()

duplicate_count = df.duplicated().sum()

df.to_csv(OUTPUT_PATH, index=False)

print(f"Saved {len(df)} records to {OUTPUT_PATH}")
print(f"Duplicate rows found: {duplicate_count}")
print(df.isnull().sum())
