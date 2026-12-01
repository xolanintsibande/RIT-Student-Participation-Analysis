# Methodology

## Scope

This workstream covers data understanding, cleaning validation, exploratory data analysis, and feature engineering for 8,558 RIT Opportunity Platform application records from October 2022 to March 2024.

## Data loading and validation

- Loaded the source dataset using pandas.
- Confirmed 8,558 records and 16 source columns.
- Checked exact duplicates. No full-row duplicates were identified.
- Converted date fields to datetime using `pd.to_datetime(errors="coerce")`.
- Reviewed null counts, data types, categorical distributions, and date ranges.

## Data-quality findings

| Issue | Count | Treatment |
|---|---:|---|
| Missing opportunity start date | 3,794 records, 44.3% | Retained for categorical and status analysis. Excluded from timing and duration analysis |
| Negative days-to-apply | 99 records | Flagged as anomalies and excluded from timing-distribution analysis |
| Inconsistent institution names | Approximately 4,385 records affected | Standardized using whitespace trimming and title-case formatting |
| Implausible ages | 2 records | Flagged for review |
| Mixed or invalid date formats | Multiple date fields | Parsed with error handling and validated |

## Missing start dates

Opportunity start dates were missing for 3,794 records.

| Category | Missing start dates |
|---|---:|
| Internship | 3,590 |
| Course | 116 |
| Competition | 66 |
| Event | 18 |
| Engagement | 4 |
| **Total** | **3,794** |

These records were retained for categorical and status analysis. They were excluded from timing and duration analysis.

![Missing start dates](results/missing_start_dates.png)

## Feature engineering

Created the following derived variables:

- `days_to_apply`: application date minus signup date, in days
- `Age`: calculated from date of birth
- `Age_Group`: binned age categories
- `ApplyYear`, `ApplyMonth`, `ApplyDayOfWeek`
- `apply_YM`: year-month cohort field
- `opp_duration_days`: opportunity end date minus start date
- `Engaged_Flag`: binary participation indicator

Country-level engagement rates were used for exploratory analysis. For predictive modeling, any target-based encoding must be fitted within training folds only to avoid leakage.

## EDA approach

Analyzed participation and application patterns across:

- Opportunity category and individual opportunity
- Application month and year
- Days between signup and application
- Country and application volume
- Age group and gender
- Major and institution
- Application-status funnel

## Modeling handoff

The EDA workstream produced a cleaned, feature-enriched dataset and documented candidate predictors. Model training, feature selection, hyperparameter tuning, and final evaluation were performed by the modeling workstream.

For any supervised model, train/test separation must occur before target-dependent transformations. Target encoding calculated on the full dataset before splitting can leak target information into the test set and overstate performance.
