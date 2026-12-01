# Limitations

## Missing start dates

Opportunity start dates were missing for 3,794 records, or 44.3% of the dataset. Timing and duration analyses therefore cover only records with a known start date and may not represent all applicants.

## Date anomalies

Ninety-nine records had application dates earlier than signup dates. These were flagged and excluded from timing-distribution analysis, but retained in overall categorical and status counts.

## Engagement definition

The binary engagement flag treats `Team Allocated`, `Started`, and `Rewards Award` as engagement. It does not measure attendance, completion, quality of participation, or sustained engagement.

## Observational analysis

The EDA identifies associations, not causal effects. Differences by country, age, gender, major, and application timing may reflect opportunity mix, selection processes, platform changes, and unobserved applicant or program characteristics.

## Target-encoding risk

Country-level engagement rates are useful for exploration but must not be calculated on the full dataset before model validation. Target encoding should be fitted on training folds and applied to validation/test data to prevent leakage.

## Class and category imbalance

Internships represented 63.3% of applications. Although the overall engagement classes were nearly balanced, category-level imbalance can affect both visual interpretation and model behavior.

## Generalizability

The analysis covers October 2022 through March 2024. Patterns may change with new cohorts, platform changes, program supply, or external conditions.
