
import os
import re
import pandas as pd

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_DIR = os.path.join(ROOT_DIR, "data")

pattern = re.compile(
    r"%3a|%2f|%25|%3d|%26",
    flags=re.IGNORECASE
)

for filename in [
    "train_url_features_v4.csv",
    "test_url_features_v4.csv"
]:
    path = os.path.join(DATA_DIR, filename)
    df = pd.read_csv(path)

    matched = df[
        df["url"].astype(str).apply(
            lambda url: bool(pattern.search(url))
        )
    ]

    print("\nFILE:", filename)
    print("So URL co ma hoa dang kiem tra:", len(matched))

    if len(matched) > 0:
        print(
            matched[["url", "label"]]
            .head(10)
            .to_string(index=False)
        )
