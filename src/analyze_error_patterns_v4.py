
#Import thu vien
import os
import pandas as pd

#Xac dinh thu muc du an
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

#Duong dan file
TEST_PATH = os.path.join(DATA_DIR, "test_url_features_v3.csv")
PREDICTION_PATH = os.path.join(REPORT_DIR, "test_predictions_v4.csv")

#Kiem tra file
for path in [TEST_PATH, PREDICTION_PATH]:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Khong tim thay file: {path}")

#Doc du lieu
test_data = pd.read_csv(TEST_PATH)
predictions = pd.read_csv(PREDICTION_PATH)

#Kiem tra cot
required_columns = {"url", "label", "predicted_label"}

if not required_columns.issubset(predictions.columns):
    raise ValueError(
        "File du doan phai co cac cot: "
        "url, label, predicted_label."
    )

if not {"url", "label"}.issubset(test_data.columns):
    raise ValueError("File test thieu cot url hoac label.")

#Dam bao moi URL trong moi file la duy nhat
if test_data.duplicated(["url", "label"]).any():
    raise ValueError("Du lieu test co URL va label bi trung.")

if predictions.duplicated(["url", "label"]).any():
    raise ValueError("Du lieu du doan co URL va label bi trung.")

#Chi lay cot ket qua du doan can thiet
prediction_columns = predictions[
    ["url", "label", "predicted_label"]
]

#Ghep dac trung voi ket qua du doan
merged = test_data.merge(
    prediction_columns,
    on=["url", "label"],
    how="left",
    validate="one_to_one"
)

#Kiem tra cac mau co du doan
if merged["predicted_label"].isna().any():
    raise ValueError("Co mau test chua co ket qua du doan.")

#Phan loai ket qua
merged["result_group"] = "correct"

merged.loc[
    (merged["label"] == "benign") &
    (merged["predicted_label"] == "phish"),
    "result_group"
] = "false_positive"

merged.loc[
    (merged["label"] == "phish") &
    (merged["predicted_label"] == "benign"),
    "result_group"
] = "false_negative"

#Lay danh sach dac trung
feature_columns = [
    col for col in test_data.columns
    if col not in ["url", "label"]
]

#Tinh gia tri trung binh theo nhom
group_means = merged.groupby(
    "result_group"
)[feature_columns].mean().T

#So sanh voi nhom du doan dung
if "correct" in group_means.columns:
    for group in ["false_positive", "false_negative"]:
        if group in group_means.columns:
            group_means[f"{group}_minus_correct"] = (
                group_means[group] - group_means["correct"]
            )

#Luu bao cao V4, khong ghi de file V3
os.makedirs(REPORT_DIR, exist_ok=True)

output_path = os.path.join(
    REPORT_DIR,
    "error_pattern_comparison_v4.csv"
)

group_means.to_csv(output_path)

#In ket qua
print("SO LUONG MAU THEO NHOM")
print(merged["result_group"].value_counts().to_string())

print("\nSO SANH DAC TRUNG")
print(group_means.round(4).to_string())

print(f"\nDa luu bao cao: {output_path}")
