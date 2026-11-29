
import os
import pandas as pd

#Xac dinh thu muc du an
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

#Duong dan file
test_path = os.path.join(DATA_DIR, "test_url_features_v3.csv")
prediction_path = os.path.join(REPORT_DIR, "test_predictions_v4.csv")

#Doc du lieu
test_data = pd.read_csv(test_path)
results = pd.read_csv(prediction_path)

#Kiem tra cot can thiet
required_columns = ["url", "label", "predicted_label"]

for column in required_columns:
    if column not in results.columns:
        raise ValueError(f"Thieu cot trong file du doan: {column}")

#Ghep dac trung voi ket qua du doan
results = results.merge(
    test_data,
    on=["url", "label"],
    how="left",
    validate="one_to_one",
    suffixes=("", "_test")
)

#Kiem tra viec ghep du lieu
if results["url_length"].isna().any():
    raise ValueError("Co mau khong ghep duoc dac trung URL.")

#Lay cac mau phishing bi du doan thanh benign
false_negatives = results[
    (results["label"] == "phish")
    & (results["predicted_label"] == "benign")
].copy()

print("TONG QUAN FALSE NEGATIVE")
print("Tong so mau kiem thu:", len(results))
print("So phishing bi bo sot:", len(false_negatives))

if len(false_negatives) > 0:
    #Cac dac trung can kiem tra
    feature_columns = [
        "url_length",
        "hostname_length",
        "path_length",
        "path_depth",
        "percent_encoded_count",
        "has_at_symbol",
        "has_suspicious_keyword",
        "has_double_slash_path"
    ]

    #Sap xep URL dai nhat len dau
    false_negatives = false_negatives.sort_values(
        by="url_length",
        ascending=False
    )

    print("\n20 URL phishing bi bo sot dai nhat:")
    print(
        false_negatives[
            ["url", "label", "predicted_label"] + feature_columns
        ].head(20).to_string(index=False)
    )

    #Luu danh sach rieng
    output_path = os.path.join(
        REPORT_DIR,
        "false_negatives_v4.csv"
    )

    false_negatives.to_csv(output_path, index=False)

    print("\nDa luu danh sach tai:")
    print(output_path)

else:
    print("Khong co false negative trong ket qua.")
