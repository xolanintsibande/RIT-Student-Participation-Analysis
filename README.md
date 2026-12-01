# RIT Student Participation Analysis

Exploratory analysis of 8,558 student applications to the RIT Opportunity Platform between October 2022 and March 2024.

This project examines how opportunity type, application timing, geography, and applicant demographics relate to participation.

My primary contribution was **exploratory data analysis and feature engineering**. Model training, hyperparameter tuning, and final model evaluation were completed by other members of the project team.

## Business problem

The RIT Opportunity Platform connects learners with internships, courses, events, competitions, and engagement programs. The team needed to understand which applications resulted in participation and where engagement differed across opportunity types, time periods, and applicant geographies.

The dataset showed an overall engagement rate of 47.6% under the project’s participation definition.

## Key results

- Internships represented 63.3% of applications but had a 21.5% engagement rate.
- Courses had a 92.3% engagement rate.
- Events had a 94.1% engagement rate.
- Competitions had an 84.2% engagement rate.
- Engagement programs had a 96.9% engagement rate.
- Applications increased sharply from August 2023 and peaked at 2,489 applications in January 2024.
- January 2024 had a 31.4% engagement rate.
- Applicants applying 0–7 days before opportunity start showed 94–98% engagement.
- Applicants applying 8–30 days before opportunity start showed approximately 58% engagement.
- The application funnel showed 41.7% rejected applications and 38.3% reaching Team Allocated.

![Engagement rate by opportunity category](results/engagement_by_category.png)

## My contribution

As the EDA lead, I:

- Explored and profiled the full 8,558-record dataset.
- Identified and documented data-quality issues, including missing opportunity start dates, negative days-to-apply values, and inconsistent institution-name formatting.
- Created EDA visualizations and summary analyses across opportunity category, application month, country, age, gender, major, and application status.
- Engineered analytical features including days-to-apply, age, age group, application year, month, day of week, opportunity duration, and a binary engagement flag.
- Documented methodology, findings, limitations, and recommendations to support the team’s later modeling work.

## Dataset

| Item | Value |
|---|---:|
| Application records | 8,558 |
| Source columns | 16 |
| Columns after feature engineering | 26 |
| Unique opportunity names | 22 |
| Unique opportunity IDs | 23 |
| Countries represented | 71 |
| Application period | October 2022 to March 2024 |
| Missing opportunity start dates | 3,794 records, 44.3% |
| Negative days-to-apply records | 99 |
| Overall engagement rate | 47.6% |

## Repository contents

| Path | Purpose |
|---|---|
| `data/processed/` | Cleaned analytical dataset, subject to data-sharing permissions |
| `notebooks/` | Exploratory analysis, feature engineering, and model-training notebooks |
| `src/` | Reusable Python scripts for cleaning, feature engineering, and modeling |
| `results/` | Charts, model-evaluation artifacts, and analysis outputs |
| `data_dictionary.md` | Field definitions and derived-variable logic |
| `methodology.md` | Cleaning, feature-engineering, and analysis approach |
| `findings.md` | EDA findings and interpretations |
| `limitations.md` | Data and analytical limitations |
| `CONTRIBUTING.md` | Individual and team contributions |

## Application-status funnel

| Status | Records | Share |
|---|---:|---:|
| Rejected | 3,569 | 41.7% |
| Team Allocated | 3,276 | 38.3% |
| Started | 767 | 9.0% |
| Dropped Out | 617 | 7.2% |
| Waitlisted | 109 | 1.3% |
| Applied | 105 | 1.2% |
| Withdraw | 86 | 1.0% |
| Rewards Award | 29 | 0.3% |

![Application status funnel](results/status_funnel.png)

## Model results

The modeling workstream trained and evaluated a Random Forest classifier and a Logistic Regression classifier. These results are team outputs.

| Metric | Random Forest | Logistic Regression |
|---|---:|---:|
| Accuracy | 86.97% | 80.20% |
| Precision, engaged class | 90.0% | 88.0% |
| Recall, engaged class | 81.5% | 67.2% |
| F1, engaged class | 85.5% | 76.2% |

Opportunity category accounted for 51.5% of Random Forest feature importance. Feature importance describes relative contribution to the model. It does not prove causation.

![Confusion matrix](results/confusion_matrix.png)

![ROC curve](results/roc_curve.png)

![Feature importance](results/feature_importance.png)

## Important interpretation notes

- “Engagement” is a project-defined binary outcome based on application status.
- Engagement does not necessarily mean program completion.
- Timing findings exclude the 44.3% of records without an opportunity start date.
- Geographic differences are descriptive and may reflect opportunity mix, application volume, selection processes, and unobserved factors.
- Feature importance does not prove causation.

## Tools

- Python
- pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- scikit-learn


## To explore the analysis:

jupyter notebook notebooks/

Run the notebooks in this order:

01_data_exploration.ipynb

02_feature_engineering.ipynb

03_model_training.ipynb

## Disclaimer

This was a team-based academic internship project. The repository reflects my EDA and feature-engineering contributions. Model development and evaluation were collaborative. Recommendations are exploratory and should be validated with domain experts before implementation.


## How to run

```bash
git clone [https://github.com/xolanintsibande/RIT-Student-Participation-Analysis.git](https://github.com/xolanintsibande/RIT-Student-Participation-Analysis.git)
cd RIT-Student-Participation-Analysis
pip install -r requirements.txt

python src/data_cleaning.py
python src/feature_engineering.py
python src/model_training.py
