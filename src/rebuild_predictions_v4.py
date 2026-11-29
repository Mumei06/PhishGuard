
import os
import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix, classification_report

#Lay duong dan thu muc du an
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
MODEL_DIR = os.path.join(ROOT_DIR, "models")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

#Duong dan file du lieu va mo hinh V3
test_path = os.path.join(DATA_DIR, "test_url_features_v3.csv")
model_path = os.path.join(MODEL_DIR, "random_forest_v3.joblib")

#Doc du lieu kiem thu
test_df = pd.read_csv(test_path)

#Lay dung 16 dac trung da dung khi huan luyen
feature_columns = [
    col for col in test_df.columns
    if col not in ["url", "label"]
]

X_test = test_df[feature_columns]
y_test = test_df["label"]

#Kiem tra du lieu truoc khi du doan
assert len(test_df) == 1000, "So luong mau kiem thu khong dung 1000"
assert len(feature_columns) == 16, "So luong dac trung khong dung 16"
assert not X_test.isnull().any().any(), "Du lieu co gia tri thieu"

#Tai mo hinh Random Forest V3
model = joblib.load(model_path)

#Du doan lai toan bo tap kiem thu
predictions = model.predict(X_test)

#Tao bang ket qua day du
results_df = test_df[["url", "label"]].copy()
results_df["predicted_label"] = predictions
results_df["is_error"] = (
    results_df["label"] != results_df["predicted_label"]
)

#Tinh va in cac chi so danh gia
error_count = int(results_df["is_error"].sum())
correct_count = len(results_df) - error_count

print("=" * 50)
print("KIEM TRA DU DOAN V4 - MO HINH RANDOM FOREST V3")
print("So mau kiem thu:", len(results_df))
print("So dac trung:", len(feature_columns))
print("Du doan dung:", correct_count)
print("Du doan sai:", error_count)

print("\nBao cao phan loai:")
print(classification_report(
    y_test,
    predictions,
    labels=["benign", "phish"],
    zero_division=0
))

print("Ma tran nham lan:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["benign", "phish"]
))

#Thong ke cac loai loi
false_positive = (
    (results_df["label"] == "benign")
    & (results_df["predicted_label"] == "phish")
).sum()

false_negative = (
    (results_df["label"] == "phish")
    & (results_df["predicted_label"] == "benign")
).sum()

print("\nFalse Positive:", int(false_positive))
print("False Negative:", int(false_negative))

#Luu ket qua vao file V4 rieng, khong ghi de file V3
os.makedirs(REPORT_DIR, exist_ok=True)

output_path = os.path.join(
    REPORT_DIR,
    "test_predictions_v4.csv"
)

results_df.to_csv(output_path, index=False)

print("\nDa luu ket qua tai:")
print(output_path)

#Dam bao moi mau deu co nhan du doan
assert results_df["predicted_label"].notna().all()
assert results_df["is_error"].sum() == error_count

print("\nKiem tra hoan tat!")
