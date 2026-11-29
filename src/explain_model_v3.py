
import os
import joblib
import pandas as pd

from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score, make_scorer

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_DIR = os.path.join(ROOT_DIR, "data")
MODEL_DIR = os.path.join(ROOT_DIR, "models")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# Doc tap kiem tra V3
test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features_v3.csv")
)

feature_columns = [
    col for col in test_df.columns
    if col not in ["url", "label"]
]

X_test = test_df[feature_columns]
y_test = test_df["label"]

# Nap cac mo hinh V3
models = {
    "Logistic Regression V3": joblib.load(
        os.path.join(
            MODEL_DIR, "logistic_regression_v3.joblib"
        )
    ),
    "Random Forest V3": joblib.load(
        os.path.join(
            MODEL_DIR, "random_forest_v3.joblib"
        )
    )
}

# Danh gia tam quan trong bang F1-score cua phish
scorer = make_scorer(
    f1_score,
    pos_label="phish"
)

all_results = []

for name, model in models.items():
    print("\n" + "=" * 45)
    print("MO HINH:", name)

    result = permutation_importance(
        model,
        X_test,
        y_test,
        scoring=scorer,
        n_repeats=5,
        random_state=42,
        n_jobs=-1
    )

    importance_df = pd.DataFrame({
        "feature": feature_columns,
        "importance_mean": result.importances_mean,
        "importance_std": result.importances_std
    })

    importance_df = importance_df.sort_values(
        "importance_mean",
        ascending=False
    )

    print(importance_df.to_string(index=False))

    importance_df["model"] = name
    all_results.append(importance_df)

# Luu bao cao rieng cho V3
combined_df = pd.concat(
    all_results,
    ignore_index=True
)

output_path = os.path.join(
    REPORT_DIR, "feature_importance_v3.csv"
)

combined_df.to_csv(output_path, index=False)

print("\nDa luu ket qua tai:")
print(output_path)
