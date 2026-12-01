# RIT Student Participation Analysis

Exploratory analysis of 8,558 student applications to the RIT Opportunity Platform between October 2022 and March 2024. The project examines patterns in application status, opportunity category, application timing, geography, and demographics to understand which applications resulted in participation.

This repository documents the **EDA and feature-engineering workstream**. Model training, hyperparameter tuning, and final model evaluation were completed by other members of the project team.

## Business problem

The platform recorded an overall engagement rate of 47.6% under the project’s participation definition. The team sought to understand which application characteristics were associated with participation and where engagement differed across opportunity types, time periods, and applicant geographies.

## Dataset

- 8,558 application records
- 16 source columns
- 26 columns after cleaning and feature engineering
- 22 unique opportunity names and 23 unique opportunity IDs
- 71 countries represented
- October 2022 to March 2024
- 44.3% of records missing an opportunity start date
- 99 records with negative days-to-apply values, flagged as date anomalies

## Key EDA findings

- Internships represented 63.3% of applications but had a 21.5% engagement rate, compared with 92.3% for courses, 94.1% for events, 84.2% for competitions, and 96.9% for engagement programs.
- Applications increased sharply from August 2023, peaking at 2,489 applications in January 2024, while engagement declined to 31.4% that month.
- Applicants applying 0–7 days before opportunity start showed 94–98% engagement, while applicants applying 8–30 days before start showed approximately 58% engagement.
- Egypt (78.0%), Kenya (73.7%), and Pakistan (71.2%) showed higher observed engagement rates than the United States (40.0%) and India (49.4%). These are observational differences, not causal findings.
- The application funnel showed substantial drop-off: 41.7% of applications were rejected, 38.3% reached Team Allocated, 9.0% reached Started, and 7.2% dropped out.

## My contribution

As the EDA lead, I:

- Explored and profiled the full 8,558-record dataset.
- Identified and documented data-quality issues, including missing start dates, inconsistent institution-name formatting, and negative days-to-apply values.
- Created EDA visualizations and summary analyses across opportunity category, application month, country, age, gender, major, and application status.
- Engineered analytical features including days-to-apply, age, age group, application year, month, day of week, opportunity duration, and a binary engagement flag.
- Documented methodology, findings, limitations, and recommendations to support the team’s later modeling work.

## Repository contents

| Path | Purpose |
|---|---|
| `notebooks/` | Exploratory analysis, feature engineering, and model-training notebooks |
| `src/` | Reusable Python scripts for cleaning, feature engineering, and modeling |
| `data/processed/` | Cleaned analytical dataset, subject to data-sharing permissions |
| `results/` | Model-evaluation artifacts produced by the modeling workstream |
| `data_dictionary.md` | Field definitions and derived-variable logic |
| `methodology.md` | Cleaning, feature-engineering, and analysis approach |
| `findings.md` | EDA findings and interpretations |
| `limitations.md` | Data and analytical limitations |

## Important interpretation notes

- “Engagement” is a project-defined binary outcome based on application status, not necessarily program completion.
- Timing findings exclude the 44.3% of records without an opportunity start date.
- Geographic differences are descriptive and may reflect opportunity mix, application volume, selection processes, and unobserved factors.
- Feature importance describes relative contribution to the Random Forest model; it does not prove causation.

## Tools

Python, pandas, NumPy, Matplotlib, Seaborn, Jupyter, scikit-learn.

## Disclaimer

This was a team-based academic internship project. The repository reflects my EDA and feature-engineering contributions; model development and evaluation were collaborative. Recommendations are exploratory and should be validated with domain experts before implementation.