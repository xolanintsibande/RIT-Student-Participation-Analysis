# RIT Student Participation Prediction Model

Analyzed 8,558 student applications to identify why 47.2% never participate in opportunities. Built a predictive classifier using Random Forest to flag at-risk students for early intervention and discovered that opportunity type drives engagement 51.5% of the time.

## Key Highlights
- Cleaned 8,558 records, handled 44.3% missing start dates, engineered 10 features across behavioral, temporal, and geographic dimensions
- Achieved 86.97% accuracy with Random Forest; selected over Logistic Regression (80.2%) for superior recall (81.5% vs 67.2%)
- Identified opportunity category as dominant predictor (51.5% importance) — internships attract 63.3% of applications but convert at only 21.5%
- Discovered Middle-Window timing effect: students applying 8-30 days before program start show 58% engagement vs 94-98% for last-minute applicants

## Table of Contents
- [Project Overview](#project-overview)
- [Dataset](#dataset)
- [Repository Structure](#repository-structure)
- [Methodology](#methodology)
- [Key Findings](#key-findings)
- [Model Results](#model-results)
- [Recommendations](#recommendations)
- [Tools and Skills](#tools-and-skills)
- [Limitations and Known Gaps](#limitations-and-known-gaps)
- [How to Run](#how-to-run)

## Project Overview

This project analyzes student participation patterns in RIT opportunities across 18 months (Oct 2022 - Mar 2024). The goal: move from raw data to a predictive model capable of scoring new applications in real-time to identify which students are at-risk of not participating.

**Business questions answered:**
- Why do 52.8% of applicants never participate despite being accepted?
- Which opportunity types drive engagement vs. create barriers?
- What is the optimal timing for student intervention?
- Does geography predict participation independent of opportunity type?

**Built during:** Excellerate Data Analytics Internship (RIT 1304 AI Course, Week 2-3)

## Dataset

| Attribute | Raw | Cleaned |
|-----------|-----|---------|
| Total records | 8,558 | 8,558 |
| Total columns | 80+ | 26 |
| Date columns in wrong format | 7 | 0 |
| Missing Start Dates | 44.3% | 44.3% (excluded from timing analysis) |
| Class imbalance | 47.6% positive / 52.4% negative | Near-balanced (no SMOTE needed) |
| Countries represented | 71 | 71 |

**Source:** RIT Opportunity Platform (Oct 2022 - Mar 2024). Data anonymized per institutional policy.

## Repository Structure

```
RIT-Student-Participation-Model/
│
├── data/
│   └── processed/
│       └── cleaned_data_with_features.csv (8,558 rows, 26 columns)
│
├── notebooks/
│   ├── 01_data_exploration.ipynb (EDA, distributions, patterns)
│   ├── 02_feature_engineering.ipynb (10 features created)
│   └── 03_model_training.ipynb (Random Forest vs Logistic Regression)
│
├── src/
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   └── model_training.py
│
├── models/
│   └── random_forest_model.pkl (trained classifier, ready to score)
│
├── results/
│   ├── feature_importance.csv
│   ├── model_metrics.txt
│   ├── confusion_matrix.png
│   └── roc_curve.png
│
└── README.md
```

## Methodology

### Week 1 — Exploratory Data Analysis
Loaded 8,558 records across 80 columns. Identified data quality issues: 44.3% missing start dates (excluded from timing analysis), 99 records with negative days_to_apply (flagged), date columns stored as numbers. Discovered that opportunity category drives engagement far more than demographics.

### Week 2 — Feature Engineering  
Engineered 10 features from raw application data:
- **Behavioral:** days_to_apply (time between signup and application)
- **Temporal:** apply_month, apply_year, apply_day_of_week
- **Demographic:** age, major
- **Geographic:** country (target-encoded by engagement rate)
- **Categorical:** opportunity_category, opportunity_name

Features selected based on correlation with participation and domain knowledge.

### Week 3 — Model Training and Selection
Two models trained on 8,558 records (80/20 split):

| Model | Accuracy | Recall | F1 | Selection Rationale |
|-------|----------|--------|----|--------------------|
| **Random Forest** | **86.97%** | **81.5%** | **85.5%** | Higher recall (catches at-risk students) |
| Logistic Regression | 80.2% | 67.2% | 74% | Lower recall misses 1/3 of at-risk students |

Random Forest selected because missing an at-risk student (false negative) is costlier than flagging a committed student (false positive).

## Key Findings

**Finding 1 — Opportunity Category Dominates (51.5% Feature Importance)**

| Opportunity Type | % of Applications | % Engagement | Status |
|-----------------|-------------------|--------------|--------|
| Internships | 63.3% | 21.5% | ⚠️ BARRIER |
| Courses | ~10% | 93.2% | ✓ |
| Events | ~5% | 96.3% | ✓ |
| Competitions | ~3% | 84.2% | ✓ |

Insight: Internships are the structural problem. High volume + low conversion = barrier to participation, not low-quality applicants.

**Finding 2 — Middle-Window Timing (8-30 Days Before Start)**
- 58% engagement for early applicants
- 94-98% engagement for last-minute applicants

Insight: Students who delay until last minute are more committed. Early applicants may need reminders or motivation.

**Finding 3 — Geographic Disparities (Not Driven by Volume)**

| Region | Engagement | Volume | Issue |
|--------|-----------|--------|-------|
| Egypt | 78% | 1,200+ | None |
| Kenya | 73.7% | 800+ | None |
| Pakistan | 71.2% | 600+ | None |
| US | 40% | 2,000+ | Low conversion |
| India | 49.4% | 3,000+ | Low conversion |

Insight: African markets vastly outperform Western markets despite lower volume. Western markets show high applications but low conversion — possible quality/motivation mismatch.

## Model Results

**Classification Metrics**

| Metric | Value | Interpretation |
|--------|-------|-----------------|
| Accuracy | 86.97% | Correctly classifies 87 of 100 students |
| Precision | 90% | When model says "at-risk," correct 90% of the time |
| Recall | **81.5%** | Catches 81.5% of actual at-risk students |
| False Negative Rate | 18.5% | Misses 18.5% of at-risk students |

**Feature Importance (What Predicts Participation)**

| Feature | Importance | Insight |
|---------|-----------|---------|
| Opportunity Category | 51.5% | Type of program dominates all other factors |
| Opportunity Name | 21.9% | Specific program matters |
| Month Applied | 11.1% | Timing signals commitment |
| Age | 6.1% | Demographics weak signal |
| Major | 4.5% | Field of study weak signal |
| Country | 2.5% | Geography weak signal |
| Day of Week | 1.9% | Application day irrelevant |
| Gender | 0.7% | Not a factor |

**Output Files Generated**
- `models/random_forest_model.pkl` — Production-ready classifier
- `results/feature_importance.csv` — Ranked features
- `results/confusion_matrix.png` — Visual performance
- `results/roc_curve.png` — ROC-AUC visualization

## Recommendations

**Recommendation 1 — Deploy Risk Scorer**
Use trained Random Forest model to flag students with <40% predicted participation probability for early counselor outreach.

Evidence: Model achieves 81.5% recall, catching most at-risk students before they drop.

**Recommendation 2 — Scale Middle-Window Protocol**
Test automated reminders at days 25, 15, and 7 before program start for flagged students. This timing window shows 58% engagement vs. 94-98% for last-minute applicants.

Evidence: 36 percentage-point engagement gap between early and last-minute applicants.

**Recommendation 3 — Investigate Geographic Disparities**
Analyze why African cohorts (Egypt 78%, Kenya 73.7%) vastly outperform Western cohorts (US 40%, India 49.4%) despite similar application quality. Is this recruitment strategy, motivation, or data bias?

Evidence: Geographic disparity not explained by application volume or opportunity type.

**Recommendation 4 — Retrain Quarterly on New Cohorts**
Model trained on Oct 2022 - Mar 2024 data. Retrain quarterly to monitor drift and capture seasonal/economic shifts.

Evidence: Point-in-time model; patterns may shift with new cohorts, program changes, or external factors.

## Tools and Skills

| Tool / Skill | Application |
|--------------|-------------|
| **Python — pandas** | Data cleaning, deduplication, feature engineering, descriptive statistics |
| **Python — scikit-learn** | Model training, hyperparameter tuning, model evaluation |
| **Python — numpy, matplotlib** | Numerical operations, visualizations, charts |
| **Exploratory Data Analysis** | Distribution analysis, missing value assessment, pattern discovery |
| **Feature Engineering** | Created 10 features from raw data; target-encoded high-cardinality variables |
| **Predictive Modeling** | Built and compared two ML models; selected best based on business context |
| **Jupyter Notebooks** | Clean, well-commented analytical work with visualizations |
| **Data Storytelling** | Technical findings translated into business language and recommendations |

## Limitations and Known Gaps

| Limitation | Impact | Workaround |
|-----------|--------|-----------|
| 44.3% missing Start Dates | Duration analysis (timing effects) excludes 3,781 records | Analyzed on available data only; findings directional |
| 99 records with negative days_to_apply | Data quality issue (applied before signup) | Flagged and excluded from timing analysis |
| Point-in-time snapshot (Oct 2022 - Mar 2024) | Patterns may shift with new cohorts or program changes | Recommend retesting quarterly |
| Class imbalance (47.6% / 52.4%) | Near-balanced; no SMOTE needed | Standard techniques sufficient |
| No external variables | Cannot model socioeconomic factors, peer influence | Collect additional data if deeper analysis needed |

See `notebooks/01_data_exploration.ipynb` for detailed data quality visualizations.

## How to Run

**Requirements:** Python 3.9+, pip

```bash
# Clone and install
git clone https://github.com/xolanintsibande/RIT-Student-Participation-Model.git
cd RIT-Student-Participation-Model
pip install -r requirements.txt

# Clean data, engineer features, train models
python src/data_cleaning.py
python src/feature_engineering.py
python src/model_training.py

# Outputs:
# ✓ models/random_forest_model.pkl (trained model)
# ✓ results/feature_importance.csv
# ✓ results/confusion_matrix.png
# ✓ results/model_metrics.txt
```

**Explore step-by-step:**
```bash
jupyter notebook notebooks/
# Run: 01_data_exploration → 02_feature_engineering → 03_model_training
```

**Score new students:**
```python
import pickle
import pandas as pd

model = pickle.load(open('models/random_forest_model.pkl', 'rb'))
new_student = pd.DataFrame({...})  # Your new application
risk_probability = model.predict_proba(new_student)[0][1]
print(f"At-risk probability: {risk_probability:.2%}")
```

## My Contribution

| Phase | My Role | Specific Work | Deliverable |
|-------|---------|---------------|------------|
| **Week 2: EDA** | Lead (100%) | Data exploration, identified 6 quality issues, discovered category-engagement effect | `01_data_exploration.ipynb` |
| **Week 2: Feature Engineering** | Lead (70%) | Engineered 7 of 10 features (days_to_apply, age, country encoding, temporal, category) | `02_feature_engineering.ipynb`, 26-col dataset |
| **Week 3: Regional Analysis** | Lead (100%) | Discovered African cohorts outperform Western despite lower volume | Regional findings, charts |
| **Week 3: Model Training** | Support (20%) | Helped validate results, co-authored recommendations | Model validation, recommendations |
| **Total** | 70% of project | Feature engineering, EDA, interpretation | 18 hours |

**Team contributions:**
- **Data Cleaning:** Taiwo Okunola, Onwuelu Chiemerie (deduplication, standardization)
- **Predictive Modeling:** Prannessh KVA, Rushil Walia (model training, hyperparameter tuning)
- **Team Lead:** Paul Nathaniel (project oversight)

## Future Work

- Test XGBoost / LightGBM — potential for 87-88%+ accuracy
- Investigate why African cohorts vastly outperform Western cohorts
- Build real-time scoring API for production deployment
- Add external data (socioeconomic indicators) to explain remaining variance
- A/B test intervention strategies (reminders vs. incentives vs. mentoring)

## Disclaimer

Internship project (Excellerate Data Analytics Internship, RIT 1304 AI Course, Week 2-3). Data anonymized per institutional policy. Recommendations exploratory — validate with RIT domain experts before implementation. Model should be retrained quarterly and evaluated for drift.

---
