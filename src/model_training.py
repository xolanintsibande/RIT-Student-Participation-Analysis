import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, TargetEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    roc_auc_score,
    RocCurveDisplay,
    ConfusionMatrixDisplay,
)
import matplotlib.pyplot as plt

INPUT_PATH = "data/processed/cleaned_data_with_features.csv"
RESULTS_PATH = "results/"

df = pd.read_csv(INPUT_PATH)

target = "Engaged_Flag"

categorical_features = [
    "OpportunityCategory",
    "Country",
    "Gender",
    "Major",
]

numeric_features = [
    "days_to_apply",
    "Age",
    "ApplyYear",
    "ApplyMonth",
    "ApplyDayOfWeek",
    "opp_duration_days",
]

X = df[categorical_features + numeric_features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42,
)

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", TargetEncoder(), categorical_features),
        ("num", "passthrough", numeric_features),
    ]
)

models = {
    "Random Forest": RandomForestClassifier(random_state=42),
    "Logistic Regression": LogisticRegression(max_iter=1000),
}

metrics = []

for name, classifier in models.items():
    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", classifier),
        ]
    )

    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)
    y_proba = pipeline.predict_proba(X_test)[:, 1]

    metrics.append(
        {
            "Model": name,
            "Accuracy": accuracy_score(y_test, y_pred),
            "Precision": precision_score(y_test, y_pred),
            "Recall": recall_score(y_test, y_pred),
            "F1": f1_score(y_test, y_pred),
            "ROC_AUC": roc_auc_score(y_test, y_proba),
        }
    )

    ConfusionMatrixDisplay.from_predictions(
        y_test,
        y_pred,
        cmap="Blues",
    )
    plt.title(f"{name} Confusion Matrix")
    plt.savefig(
        f"{RESULTS_PATH}confusion_matrix_{name.lower().replace(' ', '_')}.png",
        bbox_inches="tight",
    )
    plt.close()

    RocCurveDisplay.from_predictions(
        y_test,
        y_proba,
    )
    plt.title(f"{name} ROC Curve")
    plt.savefig(
        f"{RESULTS_PATH}roc_curve_{name.lower().replace(' ', '_')}.png",
        bbox_inches="tight",
    )
    plt.close()

metrics_df = pd.DataFrame(metrics)
metrics_df.to_csv(f"{RESULTS_PATH}model_metrics.csv", index=False)

with open(f"{RESULTS_PATH}model_metrics.txt", "w") as file:
    file.write(metrics_df.to_string(index=False))

print(metrics_df)
