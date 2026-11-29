
import os
import pandas as pd

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

results = pd.read_csv(
    os.path.join(REPORT_DIR, "test_predictions_v3.csv")
)

false_negatives = results[
    (results["label"] == "phish")
    & (results["predicted_label"] == "benign")
].copy()

#Sap xep URL dai nhat len dau
false_negatives = false_negatives.sort_values(
    by="url_length",
    ascending=False
)

columns = [
    "url",
    "url_length",
    "path_length",
    "path_depth",
    "percent_encoded_count",
    "has_at_symbol",
    "has_suspicious_keyword"
]

print("So URL phishing bi bo sot:", len(false_negatives))
print("\n20 URL bi bo sot co URL dai nhat:")
print(
    false_negatives[columns]
    .head(20)
    .to_string(index=False)
)
