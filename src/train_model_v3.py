
import os
import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_DIR = os.path.join(ROOT_DIR, "data")
MODEL_DIR = os.path.join(ROOT_DIR, "models")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

# Doc du lieu V3
train_df = pd.read_csv(
    os.path.join(DATA_DIR, "train_url_features_v3.csv")
)

test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features_v3.csv")
)

# Khong dung URL goc lam dac trung huan luyen
feature_columns = [
    col for col in train_df.columns
    if col not in ["url", "label"]
]

X_train = train_df[feature_columns]
y_train = train_df["label"]

X_test = test_df[feature_columns]
y_test = test_df["label"]

# Kiem tra cau truc du lieu
assert feature_columns == [
    col for col in test_df.columns
    if col not in ["url", "label"]
]

assert not X_train.isnull().any().any()
assert not X_test.isnull().any().any()

# Khai bao cac mo hinh
models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(
            max_iter=1000,
            random_state=42
        ))
    ]),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        n_jobs=-1
    )
}

all_results = []

# Huan luyen va danh gia
for name, model in models.items():
    print("\n" + "=" * 50)
    print("MO HINH:", name)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test,
        predictions,
        pos_label="phish",
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        pos_label="phish",
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        pos_label="phish",
        zero_division=0
    )

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")

    print("\nClassification report:")
    print(classification_report(
        y_test,
        predictions,
        labels=["benign", "phish"],
        zero_division=0
    ))

    print("Confusion matrix:")
    print(confusion_matrix(
        y_test,
        predictions,
        labels=["benign", "phish"]
    ))

    # Luu mo hinh V3 rieng
    model_filename = (
        "logistic_regression_v3.joblib"
        if name == "Logistic Regression"
        else "random_forest_v3.joblib"
    )

    joblib.dump(
        model,
        os.path.join(MODEL_DIR, model_filename)
    )

    all_results.append({
        "model": name,
        "accuracy": accuracy,
        "precision_phish": precision,
        "recall_phish": recall,
        "f1_phish": f1
    })

# Luu bang so sanh V3
results_df = pd.DataFrame(all_results)

report_path = os.path.join(
    REPORT_DIR, "model_comparison_v3.csv"
)

results_df.to_csv(report_path, index=False)

print("\nDa luu bang so sanh tai:")
print(report_path)

print("\nHoan thanh huan luyen V3!")
