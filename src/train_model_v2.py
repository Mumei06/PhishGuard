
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

# Doc du lieu phien ban 2
train_df = pd.read_csv(
    os.path.join(DATA_DIR, "train_url_features_v2.csv")
)

test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features_v2.csv")
)

# Tach dac trung va nhan
feature_columns = [
    col for col in train_df.columns if col != "label"
]

X_train = train_df[feature_columns]
y_train = train_df["label"]

X_test = test_df[feature_columns]
y_test = test_df["label"]

# Kiem tra cac cot du lieu
assert list(X_train.columns) == list(X_test.columns)
assert X_train.isnull().sum().sum() == 0
assert X_test.isnull().sum().sum() == 0

print("So dac trung:", len(feature_columns))
print("So mau train:", len(X_train))
print("So mau test:", len(X_test))

# Khai bao hai mo hinh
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

results = []

# Huan luyen va danh gia
for name, model in models.items():
    print("\n" + "=" * 45)
    print("MO HINH:", name)

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(
        y_test, predictions, pos_label="phish"
    )
    recall = recall_score(
        y_test, predictions, pos_label="phish"
    )
    f1 = f1_score(
        y_test, predictions, pos_label="phish"
    )

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")

    print("\nBao cao chi tiet:")
    print(classification_report(
        y_test,
        predictions,
        labels=["benign", "phish"],
        zero_division=0
    ))

    print("Confusion Matrix:")
    print(confusion_matrix(
        y_test,
        predictions,
        labels=["benign", "phish"]
    ))

    # Luu mo hinh rieng, khong ghi de ban cu
    model_filename = (
        "logistic_regression_v2.joblib"
        if name == "Logistic Regression"
        else "random_forest_v2.joblib"
    )

    model_path = os.path.join(
        MODEL_DIR, model_filename
    )

    joblib.dump(model, model_path)
    print("Da luu mo hinh:", model_path)

    results.append({
        "model": name,
        "accuracy": accuracy,
        "precision_phish": precision,
        "recall_phish": recall,
        "f1_phish": f1
    })

# Luu bang ket qua
results_df = pd.DataFrame(results)

report_path = os.path.join(
    REPORT_DIR, "model_comparison_v2.csv"
)

results_df.to_csv(report_path, index=False)

print("\n" + "=" * 45)
print("BANG SO SANH MO HINH V2")
print(results_df.to_string(index=False))
print("\nDa luu bang so sanh:", report_path)
