
import os
import joblib
import pandas as pd

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Xac dinh thu muc
ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
DATA_DIR = os.path.join(ROOT_DIR, "data")
MODEL_DIR = os.path.join(ROOT_DIR, "models")

os.makedirs(MODEL_DIR, exist_ok=True)

# Doc du lieu
train_df = pd.read_csv(
    os.path.join(DATA_DIR, "train_url_features.csv")
)
test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features.csv")
)

# Chon dac trung
feature_columns = [
    "url_length",
    "dot_count",
    "subdomain_count",
    "host_is_ip",
    "hyphen_count",
    "uses_https"
]

X_train = train_df[feature_columns]
y_train = train_df["label"]

X_test = test_df[feature_columns]
y_test = test_df["label"]

# Khai bao hai mo hinh
models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000, random_state=42)
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        n_jobs=-1
    )
}

results = []

# Huan luyen va danh gia
for name, model in models.items():
    print("\n" + "=" * 50)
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

    print("\nClassification report:")
    print(classification_report(y_test, predictions))

    print("Confusion matrix (benign, phish):")
    print(
        confusion_matrix(
            y_test,
            predictions,
            labels=["benign", "phish"]
        )
    )

    # Luu mo hinh
    filename = (
        name.lower().replace(" ", "_") + ".joblib"
    )
    model_path = os.path.join(MODEL_DIR, filename)
    joblib.dump(model, model_path)

    print("Da luu mo hinh:", model_path)

    results.append({
        "model": name,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1
    })

# Luu bang so sanh
results_df = pd.DataFrame(results)
report_path = os.path.join(
    ROOT_DIR, "reports", "model_comparison.csv"
)

os.makedirs(os.path.dirname(report_path), exist_ok=True)
results_df.to_csv(report_path, index=False)

print("\n=== SO SANH MO HINH ===")
print(results_df.to_string(index=False))
print("\nDa luu bang so sanh:", report_path)
