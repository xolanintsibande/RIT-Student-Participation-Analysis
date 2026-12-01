import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, TargetEncoder

PROCESSED_PATH = "data/processed/cleaned_data_with_features.csv"
TARGET = "Engaged_Flag"

CATEGORICAL_FEATURES = [
    "OpportunityCategory",
    "OpportunityName",
    "Country",
    "Major",
    "Gender",
]

NUMERIC_FEATURES = [
    "days_to_apply",
    "Age",
    "ApplyMonth",
    "ApplyDayOfWeek",
]


def train_model(input_path: str = PROCESSED_PATH) -> None:
    df = pd.read_csv(input_path)

    feature_columns = CATEGORICAL_FEATURES + NUMERIC_FEATURES
    X = df[feature_columns]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        stratify=y,
        random_state=42,
    )

    preprocessing = ColumnTransformer(
        transformers=[
            (
                "categorical",
                TargetEncoder(target_type="binary"),
                CATEGORICAL_FEATURES,
            ),
            ("numeric", "passthrough", NUMERIC_FEATURES),
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocessing", preprocessing),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=100,
                    max_depth=10,
                    random_state=42,
                    n_jobs=-1,
                ),
            ),
        ]
    )

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]

    print("Classification report:")
    print(classification_report(y_test, y_pred))

    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))

    precision, recall, f1, _ = precision_recall_fscore_support(
        y_test,
        y_pred,
        average="binary",
    )

    print(f"Accuracy: {model.score(X_test, y_test):.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 score: {f1:.4f}")
    print(f"ROC AUC: {roc_auc_score(y_test, y_proba):.4f}")


if __name__ == "__main__":
    train_model()
