
import os
import pandas as pd

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_DIR = os.path.join(ROOT_DIR, "data")

NEW_FEATURES = [
    "nested_url_count",
    "has_encoded_url",
    "suspicious_path_keyword"
]

for filename in [
    "train_url_features_v4.csv",
    "test_url_features_v4.csv"
]:
    path = os.path.join(DATA_DIR, filename)
    df = pd.read_csv(path)

    print("\nFILE:", filename)

    for feature in NEW_FEATURES:
        print("\nDac trung:", feature)
        print("So gia tri khac 0:", int((df[feature] != 0).sum()))

        print("\nPhan bo theo nhan:")
        print(df.groupby("label")[feature].agg(
            ["count", "mean", "max"]
        ).to_string())

    print("\nMot so URL co nested_url_count > 0:")
    cols = ["url", "label", "nested_url_count"]
    print(
        df.loc[df["nested_url_count"] > 0, cols]
        .head(5)
        .to_string(index=False)
    )
