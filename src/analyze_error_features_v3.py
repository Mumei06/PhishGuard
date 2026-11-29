
import os
import pandas as pd

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features_v3.csv")
)

errors_df = pd.read_csv(
    os.path.join(REPORT_DIR, "prediction_errors_v3.csv")
)

feature_columns = [
    col for col in test_df.columns
    if col not in ["url", "label"]
]

#Gan nhan du doan sai vao du lieu test
results = test_df.merge(
    errors_df[["url", "predicted_label"]],
    on="url",
    how="left"
)

results["is_error"] = (
    results["label"] != results["predicted_label"]
)

#Phan tich rieng tung nhom loi
groups = {
    "False Positive": results[
        (results["label"] == "benign")
        & (results["predicted_label"] == "phish")
    ],
    "False Negative": results[
        (results["label"] == "phish")
        & (results["predicted_label"] == "benign")
    ]
}

for name, group in groups.items():
    print("\n" + "=" * 50)
    print(name)
    print("So mau:", len(group))

    if len(group) > 0:
        print("\nGia tri trung binh cua cac dac trung:")
        print(
            group[feature_columns]
            .mean()
            .sort_values(ascending=False)
            .round(4)
            .to_string()
        )

#Luu du lieu test kem nhan du doan de phan tich sau
output_path = os.path.join(
    REPORT_DIR, "test_predictions_v3.csv"
)

results.to_csv(output_path, index=False)

print("\nDa luu ket qua tai:")
print(output_path)
