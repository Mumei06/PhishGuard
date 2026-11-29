
import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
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

# Doc du lieu V4
train_df = pd.read_csv(
    os.path.join(DATA_DIR, "train_url_features_v4.csv")
)

test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features_v4.csv")
)

# Khong dung URL goc va nhan lam dac trung
feature_columns = [
    col for col in train_df.columns
    if col not in ["url", "label"]
]

test_feature_columns = [
    col for col in test_df.columns
    if col not in ["url", "label"]
]

# Kiem tra cau truc du lieu
assert feature_columns == test_feature_columns
assert len(feature_columns) == 19
assert not train_df[feature_columns].isnull().any().any()
assert not test_df[feature_columns].isnull().any().any()

X = train_df[feature_columns]
y = train_df["label"]

X_test = test_df[feature_columns]
y_test = test_df["label"]

# Tach validation tu train, giu ty le nhan
X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("So dac trung:", len(feature_columns))
print("Train:", len(X_train))
print("Validation:", len(X_val))
print("Test:", len(X_test))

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

validation_results = []

# Chon mo hinh dua tren F1 cua nhan phish tren validation
for name, model in models.items():
    print("\n" + "=" * 50)
    print("VALIDATION:", name)

    model.fit(X_train, y_train)
    val_predictions = model.predict(X_val)

    val_f1 = f1_score(
        y_val,
        val_predictions,
        pos_label="phish",
        zero_division=0
    )

    val_precision = precision_score(
        y_val,
        val_predictions,
        pos_label="phish",
        zero_division=0
    )

    val_recall = recall_score(
        y_val,
        val_predictions,
        pos_label="phish",
        zero_division=0
    )

    val_accuracy = accuracy_score(y_val, val_predictions)

    print(f"Accuracy:  {val_accuracy:.4f}")
    print(f"Precision: {val_precision:.4f}")
    print(f"Recall:    {val_recall:.4f}")
    print(f"F1-score:  {val_f1:.4f}")

    validation_results.append({
        "model": name,
        "accuracy": val_accuracy,
        "precision_phish": val_precision,
        "recall_phish": val_recall,
        "f1_phish": val_f1
    })

# Chon mo hinh co F1 validation cao nhat
validation_df = pd.DataFrame(validation_results)
validation_df = validation_df.sort_values(
    "f1_phish",
    ascending=False
)

validation_path = os.path.join(
    REPORT_DIR,
    "validation_comparison_v4.csv"
)

validation_df.to_csv(validation_path, index=False)

best_name = validation_df.iloc[0]["model"]
best_model = models[best_name]

print("\nMo hinh duoc chon:", best_name)

# Huan luyen lai mo hinh da chon tren toan bo tap train
best_model.fit(X, y)

# Danh gia mot lan tren tap test
test_predictions = best_model.predict(X_test)

accuracy = accuracy_score(y_test, test_predictions)

precision = precision_score(
    y_test,
    test_predictions,
    pos_label="phish",
    zero_division=0
)

recall = recall_score(
    y_test,
    test_predictions,
    pos_label="phish",
    zero_division=0
)

f1 = f1_score(
    y_test,
    test_predictions,
    pos_label="phish",
    zero_division=0
)

print("\n" + "=" * 50)
print("KET QUA TEST V4:", best_name)
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-score:  {f1:.4f}")

print("\nClassification report:")
print(classification_report(
    y_test,
    test_predictions,
    labels=["benign", "phish"],
    zero_division=0
))

cm = confusion_matrix(
    y_test,
    test_predictions,
    labels=["benign", "phish"]
)

print("Confusion matrix:")
print(cm)

# Ma tran nham lan co thu tu [[TN, FP], [FN, TP]]
tn, fp, fn, tp = cm.ravel()

print("False Positive:", fp)
print("False Negative:", fn)

# Luu mo hinh V4 rieng
model_filename = (
    "logistic_regression_v4.joblib"
    if best_name == "Logistic Regression"
    else "random_forest_v4.joblib"
)

model_path = os.path.join(MODEL_DIR, model_filename)
joblib.dump(best_model, model_path)

# Luu du doan de phan tich loi
prediction_df = pd.DataFrame({
    "url": test_df["url"],
    "label": y_test,
    "predicted_label": test_predictions
})

prediction_df["is_error"] = (
    prediction_df["label"] != prediction_df["predicted_label"]
)

prediction_path = os.path.join(
    REPORT_DIR,
    "test_predictions_v4.csv"
)

prediction_df.to_csv(prediction_path, index=False)

# Luu bao cao ket qua
result_df = pd.DataFrame([{
    "model": best_name,
    "accuracy": accuracy,
    "precision_phish": precision,
    "recall_phish": recall,
    "f1_phish": f1,
    "true_negative": tn,
    "false_positive": fp,
    "false_negative": fn,
    "true_positive": tp,
    "feature_count": len(feature_columns)
}])

result_path = os.path.join(
    REPORT_DIR,
    "model_comparison_v4.csv"
)

result_df.to_csv(result_path, index=False)

print("\nDa luu mo hinh:", model_path)
print("Da luu du doan:", prediction_path)
print("Da luu bao cao:", result_path)
print("Da luu ket qua validation:", validation_path)
print("\nHoan thanh huan luyen V4!")
