
import os
import pandas as pd

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")

train_df = pd.read_csv(
    os.path.join(DATA_DIR, "train_url_features_v3.csv")
)

urls = [
    "https://www.wikipedia.org/",
    "https://www.python.org/",
    "https://www.microsoft.com/"
]

from predict_url_v3 import extract_features

feature_columns = [
    col for col in train_df.columns
    if col not in ["url", "label"]
]

for url in urls:
    print("\n" + "=" * 60)
    print("URL:", url)

    features = extract_features(url)
    query = pd.Series(features)

    #Dem so dac trung khac nhau voi tung URL huan luyen
    differences = (
        train_df[feature_columns]
        .ne(query[feature_columns])
        .sum(axis=1)
    )

    
    #Thong ke tat ca URL co bo dac trung giong het
    exact_matches = train_df.loc[differences == 0].copy()

    print("\nSo URL trung khop tat ca dac trung:",
          len(exact_matches))

    if len(exact_matches) > 0:
        print("\nPhan bo nhan cua cac URL trung khop:")
        print(exact_matches["label"].value_counts().to_string())

        print("\nDanh sach URL trung khop:")
        print(
            exact_matches[["url", "label"]]
            .to_string(index=False)
        )

    #Hien thi 10 URL gan nhat de tham khao
    nearest = train_df.loc[
        differences.nsmallest(10).index
    ].copy()

    nearest["different_features"] = differences.loc[nearest.index]

    print("\n10 URL gan dac trung nhat:")
    print(
        nearest[
            ["url", "label", "different_features"]
        ].to_string(index=False)
    )

