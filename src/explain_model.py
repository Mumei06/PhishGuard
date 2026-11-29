
import os
import joblib
import pandas as pd

from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score, make_scorer

# Xac dinh thu muc du an
ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_DIR = os.path.join(ROOT_DIR, "data")
MODEL_DIR = os.path.join(ROOT_DIR, "models")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# Doc tap test
test_df = pd.read_csv(
    os.path.join(DATA_DIR, "test_url_features.csv")
)

# Danh sach dac trung
feature_columns = [
    "url_length",
    "dot_count",
    "subdomain_count",
    "host_is_ip",
    "hyphen_count",
    "uses_https"
]

X_test = test_df[feature_columns]
y_test = test_df["label"]

# Nap hai mo hinh da huan luyen
models = {
    "Logistic Regression": joblib.load(
        os.path.join(
            MODEL_DIR,
            "logistic_regression.joblib"
        )
    ),
    "Random Forest": joblib.load(
        os.path.join(
            MODEL_DIR,
            "random_forest.joblib"
        )
    )
}

# Uu tien danh gia F1 cua lop phishing
scorer = make_scorer(
    f1_score,
    pos_label="phish"
)

all_results = []

for name, model in models.items():
    print("\n" + "=" * 45)
    print("MO HINH:", name)

    # Do muc anh huong cua tung dac trung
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

    # Them ten mo hinh de so sanh
    importance_df["model"] = name
    all_results.append(importance_df)

# Gop ket qua hai mo hinh
combined_df = pd.concat(
    all_results,
    ignore_index=True
)

# Luu ket qua
output_path = os.path.join(
    REPORT_DIR,
    "feature_importance.csv"
)

combined_df.to_csv(output_path, index=False)

print("\nDa luu ket qua tai:")
print(output_path)
