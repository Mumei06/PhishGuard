
import os
import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
MODEL_DIR = os.path.join(ROOT_DIR, "models")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features_v3.csv")
)

feature_columns = [
    col for col in test_df.columns
    if col not in ["url", "label"]
]

X_test = test_df[feature_columns]
y_test = test_df["label"]

model = joblib.load(
    os.path.join(MODEL_DIR, "random_forest_v3.joblib")
)

predictions = model.predict(X_test)

#Tao bang ket qua du doan
results = test_df[["url", "label"]].copy()
results["predicted_label"] = predictions

#Loc cac mau du doan sai
errors = results[
    results["label"] != results["predicted_label"]
].copy()

print("Tong so mau test:", len(test_df))
print("So mau du doan sai:", len(errors))
print("\nMa tran nham lan:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["benign", "phish"]
))

print("\n10 mau du doan sai dau tien:")
print(errors.head(10).to_string(index=False))

output_path = os.path.join(
    REPORT_DIR, "prediction_errors_v3.csv"
)

errors.to_csv(output_path, index=False)

print("\nDa luu danh sach loi tai:")
print(output_path)
