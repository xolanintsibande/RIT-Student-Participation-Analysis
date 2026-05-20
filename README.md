# RIT Student Participation Prediction Model

![Status](https://img.shields.io/badge/Status-Complete-brightgreen) ![Python](https://img.shields.io/badge/Python-3.9-blue) ![Last Updated](https://img.shields.io/badge/Last%20Updated-2024-blue) ![License](https://img.shields.io/badge/License-MIT-green)

**Quick Read:** 3 minutes | **Dataset:** 8,558 students | **Model Accuracy:** 86.97% | **Production Ready:** Yes

## Table of Contents
- [Overview](#overview)
- [The Problem](#the-problem)
- [Key Findings](#key-findings)
- [Results](#results)
- [Limitations](#limitations)
- [Quick Start](#quick-start)
- [How to Reproduce](#how-to-reproduce)
- [Dataset](#dataset)
- [Methodology](#methodology)
- [Project Structure](#project-structure)
- [What This Demonstrates](#what-this-demonstrates)
- [My Contribution](#my-contribution)
- [Future Work](#future-work)

## Overview

Predictive model identifying at-risk students in RIT opportunities using machine learning. 47.2% of applicants never participate despite being accepted. This analysis uncovers the barriers and builds a classifier to flag students for early intervention.

**Built during:** Excellerate Data Analytics Internship (RIT 1304 AI course, Week 2-3)

## The Problem

**Business Problem:**
- 8,558 student applications across 22 opportunities (Oct 2022 - Mar 2024)
- 52.8% never convert to participation (4,531 students)
- No early-warning system to identify at-risk students for intervention
- Manual outreach efforts lack targeting capability

**Data Problem:**
- 44.3% of records missing critical dates
- Data spread across multiple fields with inconsistent formats
- No integrated risk-scoring framework

## Key Findings

### Opportunity Type Drives Engagement (51.5% Feature Importance)
| Opportunity Type | % of Applications | % Engagement | Status |
|-----------------|-------------------|--------------|--------|
| Internships | 63.3% | 21.5% | ⚠️ BARRIER |
| Courses | Low % | 93.2% | ✓ Strong |
| Events | Low % | 96.3% | ✓ Strong |
| Competitions | Low % | 84.2% | ✓ Strong |

**Insight:** Internships are the problem. High volume, low conversion. This is a structural barrier (application type), not low student quality.

### Middle-Window Timing Reveals Critical Intervention Point
- **8-30 days before program start:** 58% engagement
- **Within 7 days (last-minute):** 94-98% engagement
- **More than 30 days:** Variable, lower engagement

**Insight:** Students who delay until last minute are more committed. Those applying early may need reminders/motivation.

### Geographic Disparities (Not Explained by Volume)
| Region | Engagement Rate | Application Volume | Quality Issue |
|--------|-----------------|-------------------|---------------|
| Egypt | 78% | 1,200+ | None |
| Kenya | 73.7% | 800+ | None |
| Pakistan | 71.2% | 600+ | None |
| US | 40% | 2,000+ | Possible |
| India | 49.4% | 3,000+ | Possible |

**Insight:** African markets vastly outperform despite lower volume. Western markets have high applications but low conversion — possible quality/motivation mismatch.

## Results

### Model Performance

| Metric | Random Forest | Logistic Regression | Winner |
|--------|--------------|---------------------|--------|
| Accuracy | **86.97%** | 80.2% | RF ✓ |
| Precision | 90% | 82% | RF ✓ |
| Recall | **81.5%** | 67.2% | RF ✓ |
| F1 Score | 85.5% | 74% | RF ✓ |
| False Negative Rate | **18.5%** | 32.8% | RF ✓ |

**Why Random Forest?** In this problem, missing an at-risk student (false negative) is costlier than flagging a student who will participate (false positive). RF's 81.5% recall catches more at-risk students. Logistic Regression's 67.2% recall misses 1/3 of at-risk students.

### Feature Importance (What Predicts Participation)

| Feature | Importance | Interpretation |
|---------|-----------|-----------------|
| Opportunity Category | **51.5%** | Type of program dominates |
| Opportunity Name | 21.9% | Specific program matters |
| Month Applied | 11.1% | Timing (early vs. late) |
| Age | 6.1% | Minor demographic signal |
| Major | 4.5% | Field of study weak signal |
| Country | 2.5% | Geography weak signal |
| Day of Week | 1.9% | Application day irrelevant |
| Gender | 0.7% | Not a factor |

**Key Insight:** Forget demographic targeting. Focus on opportunity type and application timing.

### Output Files Generated

```
models/random_forest_model.pkl (2.1 MB)
├── Trained Random Forest classifier
├── Ready for production scoring
└── Can score new applications in real-time

results/feature_importance.csv
├── 8 features ranked by importance
├── Shows what drives participation
└── Use for product/program decisions

results/model_metrics.txt
├── Confusion matrix
├── Precision/recall/F1 by threshold
├── ROC-AUC curves
└── Calibration analysis

results/confusion_matrix.png
├── Visual confusion matrix
└── True positives vs. false negatives

results/roc_curve.png
└── ROC-AUC visualization
```

## Limitations

⚠️ **These limitations matter for interpretation:**

1. **44.3% missing Start Dates**
   - Duration-based analysis (e.g., "students applying 8-30 days before start") excludes 3,781 records
   - Impact: High, but findings remain directionally valid
   - Workaround: Analyzed on available data only

2. **99 records with negative days_to_apply**
   - Data quality issue (applicants who applied before signup date)
   - Impact: Excluded from timing analysis
   - Workaround: Model still valid; only 1.2% of data

3. **Point-in-time snapshot (Oct 2022 - Mar 2024)**
   - Covers one academic year only
   - Patterns may shift with new cohorts, time periods, or program changes
   - Impact: Moderate — recommend retesting quarterly

4. **Class imbalance: 47.6% positive / 52.4% negative**
   - Nearly balanced, no SMOTE needed
   - Impact: Low — standard techniques sufficient

5. **No external variables**
   - Cannot analyze: socioeconomic factors, peer influence, family context
   - Impact: Model captures what's in data only
   - Workaround: Collect additional data if needed for deeper analysis

**Mitigation:** Model should be retrained quarterly on new cohorts and evaluated for drift.

See `notebooks/01_data_exploration.ipynb` for detailed data quality visualizations.

## Quick Start

**Requirements:** Python 3.9+, pip

```bash
# Clone and install
git clone https://github.com/xolanintsibande/RIT-Student-Participation-Model.git
cd RIT-Student-Participation-Model
pip install -r requirements.txt

# Clean data and engineer features
python src/data_cleaning.py
python src/feature_engineering.py

# Train models
python src/model_training.py

# Output
# ✓ models/random_forest_model.pkl (trained model)
# ✓ results/feature_importance.csv (feature rankings)
# ✓ results/model_metrics.txt (accuracy, precision, recall)
# ✓ results/confusion_matrix.png (visual output)
```

**Time to run:** ~2-3 minutes on standard laptop

## How to Reproduce

### Step 1: Explore Raw Data (Understand the Problem)
```bash
jupyter notebook notebooks/01_data_exploration.ipynb
```
- See data distributions, missing values, quality issues
- Understand engagement patterns by category, region, timing
- Identify which students participated vs. did not

### Step 2: Feature Engineering (Build the Signals)
```bash
jupyter notebook notebooks/02_feature_engineering.ipynb
```
- Watch how 8,558 records → 10 engineered features
- See which transformations improve predictability
- Understand category encoding for 22 opportunity names

### Step 3: Model Training & Evaluation (Pick the Best Model)
```bash
jupyter notebook notebooks/03_model_training_evaluation.ipynb
```
- Compare Random Forest vs. Logistic Regression head-to-head
- See confusion matrices, ROC curves, calibration plots
- Understand why Random Forest was selected

### Step 4: Use the Model (Score New Students)
```python
import pickle
import pandas as pd

# Load trained model
model = pickle.load(open('models/random_forest_model.pkl', 'rb'))

# Score new student
new_student = pd.DataFrame({
    'days_to_apply': [15],
    'age': [22],
    'country': ['Kenya'],
    'opportunity_category': ['Internship'],
    # ... other features
})

risk_probability = model.predict_proba(new_student)[0][1]
print(f"At-risk probability: {risk_probability:.2%}")
# Output: 0.45 = 45% chance student won't participate
# Action: Send motivational email, flag for counselor follow-up
```

## Dataset

### Overview
- **Records:** 8,558 student application records
- **Opportunities:** 22 across 5 categories (Internships, Courses, Events, Competitions, Engagement)
- **Countries:** 71 countries represented
- **Time Period:** October 2022 - March 2024 (18 months)
- **Target Variable:** Participated (Y/N)

### Data Access
**Source:** RIT Opportunity Platform (confidential per institutional policy)

**To use your own data:**
Provide CSV with columns: `Learner_SignUp_DateTime`, `Opportunity_Name`, `Opportunity_Category`, `Apply_Date`, `Opportunity_Start_Date`, `Opportunity_End_Date`, `Country`, `Status_Description`

**Full specifications:** See [DATA.md](DATA.md)

## Methodology

### Data Cleaning (2 hours)
Raw data deduplicated (removed 0 duplicates in final set), standardized formatting, handled missing values. Missing Start Dates (44.3%) excluded from time-based analysis.

### Feature Engineering (1.5 hours)
Created 10 features:
- **Behavioral:** `days_to_apply` (time between signup and application)
- **Temporal:** `apply_month`, `apply_year`, `apply_day_of_week`
- **Demographic:** `age`, `major`
- **Geographic:** `country` (target-encoded by engagement rate)
- **Categorical:** `opportunity_category`, `opportunity_name`

Features selected based on correlation with participation and domain knowledge.

### Model Training (1 hour)
Two models trained on 8,558 records (80/20 train-test split):
- **Random Forest:** 100 trees, max_depth=10, min_samples_split=5
- **Logistic Regression:** L2 penalty, default hyperparameters (baseline)

Random Forest selected for superior recall (81.5% vs. 67.2%) — catching at-risk students is more important than minimizing false positives.

**For full implementation details, see:**
- Data cleaning code: `src/data_cleaning.py`
- Feature engineering notebook: `notebooks/02_feature_engineering.ipynb`
- Model training notebook: `notebooks/03_model_training_evaluation.ipynb`

## Project Structure

```
RIT-Student-Participation-Model/
│
├── README.md (you are here)
├── DATA.md (dataset specifications)
├── requirements.txt (dependencies)
├── .gitignore
│
├── data/
│   ├── raw/
│   │   └── (confidential - contact author)
│   └── processed/
│       ├── cleaned_data_with_features.csv (8,558 rows, 26 columns)
│       └── train_test_split.pkl (80/20 split for reproducibility)
│
├── notebooks/
│   ├── 01_data_exploration.ipynb (EDA, distributions, missing data)
│   ├── 02_feature_engineering.ipynb (feature creation, transformations)
│   └── 03_model_training_evaluation.ipynb (model comparison, metrics)
│
├── src/
│   ├── data_cleaning.py (load, deduplicate, standardize)
│   ├── feature_engineering.py (engineer 10 features)
│   └── model_training.py (train RF and LR, save outputs)
│
├── models/
│   └── random_forest_model.pkl (trained Random Forest classifier)
│
└── results/
    ├── feature_importance.csv (8 features ranked)
    ├── model_metrics.txt (accuracy, precision, recall, confusion matrix)
    ├── confusion_matrix.png (visual)
    ├── roc_curve.png (ROC-AUC visualization)
    └── feature_importance_plot.png (bar chart)
```

## What This Demonstrates

**Skills Proven:**

✅ **Exploratory Data Analysis:** Identified opportunity category as dominant predictor; discovered Middle-Window timing effect; regional geographic patterns

✅ **Data Cleaning:** Handled 44.3% missing values, standardized 22 opportunity names, fixed date formats, removed duplicates

✅ **Feature Engineering:** Created 10 features from raw data; target-encoded high-cardinality country variable (71 unique values); discovered interaction patterns

✅ **Predictive Modeling:** Built and compared two ML models; selected best based on business context (recall > precision); achieved 86.97% accuracy

✅ **Domain Translation:** Explained technical findings (feature importance) in business terms (opportunity type dominates, timing matters)

✅ **Python Data Stack:** pandas, scikit-learn, numpy, matplotlib

✅ **Jupyter Notebooks:** Clean, well-commented exploratory work with visualizations

This project shows ability to: (1) understand business problems, (2) explore data deeply, (3) engineer features that matter, (4) build and evaluate models, (5) communicate findings clearly.

## My Contribution

| Phase | My Role | Specific Work | Time | Output |
|-------|---------|---------------|------|--------|
| **Week 2: EDA** | Lead (100%) | Data exploration, identified 6 quality issues, geographic/category analysis | 8 hours | `01_data_exploration.ipynb`, findings doc |
| **Week 2: Feature Engineering** | Lead (70%) | Engineered 7/10 features (days_to_apply, age, country encoding, temporal, category) | 6 hours | `02_feature_engineering.ipynb`, 26-column dataset |
| **Week 3: Regional Analysis** | Lead (100%) | Discovered African cohorts outperform Western despite lower volume | 2 hours | Regional insights, charts |
| **Week 3: Model Training** | Support (20%) | Helped validate results, co-authored Week 4 recommendations | 2 hours | Model validation, recommendations |
| **Total** | 70% of project | Feature engineering, EDA, interpretation | 18 hours | |

**Team Contributions:**
- **Data Cleaning (Taiwo Okunola, Onwuelu Chiemerie):** Deduplication, standardization, validation
- **Predictive Modeling (Prannessh KVA, Rushil Walia):** Model training, hyperparameter tuning, selection
- **Team Lead (Paul Nathaniel):** Project oversight, strategic recommendations

## Future Work

These are unexplored opportunities for next iteration:

1. **Test XGBoost / LightGBM** — Random Forest achieves 86.97%, but gradient boosting often performs better on tabular data. Potential for 87-88%+ accuracy.

2. **Investigate Geographic Disparities** — Why do African cohorts (Egypt 78%, Kenya 73.7%) vastly outperform Western cohorts (US 40%, India 49.4%) despite similar application quality? Is this recruitment strategy, motivation, or data bias?

3. **Build Real-Time Scoring API** — Deploy model as REST API so RIT can score new students on signup for immediate intervention.

4. **Monitor for Drift** — Retrain quarterly on new cohorts. Track if patterns shift due to program changes or economic factors.

5. **Add External Data** — Enrich with socioeconomic indicators, peer influence, family background to explain remaining 13% of variance.

6. **A/B Test Interventions** — Use model to assign at-risk students to different outreach strategies. Measure which intervention type (reminders, incentives, mentoring) works best.

## Tools & Stack

```
Language:   Python 3.9
Libraries:  pandas, scikit-learn, numpy, matplotlib, seaborn
Notebooks:  Jupyter
Storage:    CSV (could scale to SQL/Parquet)
Viz:        matplotlib (static) + could use Plotly/Dash for interactive
```

