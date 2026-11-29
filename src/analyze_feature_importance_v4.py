
#Import thu vien
import pandas as pd
import joblib
from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score

#Doc du lieu V4
train_df = pd.read_csv("data/train_url_features_v4.csv")
test_df = pd.read_csv("data/test_url_features_v4.csv")

#Tach dac trung va nhan
drop_cols = ["url", "label"]
feature_cols = [c for c in train_df.columns if c not in drop_cols]

X_test = test_df[feature_cols]
y_test = test_df["label"]

#Tai mo hinh Random Forest V4
model = joblib.load("models/random_forest_v4.joblib")

#Tinh permutation importance tren tap test
result = permutation_importance(
    model,
    X_test,
    y_test,
    scoring="f1_macro",
    n_repeats=10,
    random_state=42,
    n_jobs=-1
)

#Tao bang ket qua
importance_df = pd.DataFrame({
    "feature": feature_cols,
    "importance_mean": result.importances_mean,
    "importance_std": result.importances_std
})

#Sap xep tu cao xuong thap
importance_df = importance_df.sort_values(
    by="importance_mean",
    ascending=False
)

#Luu bao cao
importance_df.to_csv(
    "reports/feature_importance_v4.csv",
    index=False
)

#In ket qua
print("\nTOP 10 DAC TRUNG V4")
print(importance_df.head(10).to_string(index=False))

print("\nBA DAC TRUNG MOI")
new_features = [
    "nested_url_count",
    "has_encoded_url",
    "suspicious_path_keyword"
]

print(
    importance_df[
        importance_df["feature"].isin(new_features)
    ].to_string(index=False)
)

print("\nDa luu: reports/feature_importance_v4.csv")

