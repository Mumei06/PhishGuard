
import os
import pandas as pd

# Xac dinh thu muc du an
ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_DIR = os.path.join(ROOT_DIR, "data")

# Duong dan hai file CSV
train_path = os.path.join(
    DATA_DIR, "train_url_features.csv"
)

test_path = os.path.join(
    DATA_DIR, "test_url_features.csv"
)

# Doc du lieu
train_df = pd.read_csv(train_path)
test_df = pd.read_csv(test_path)

# Kiem tra tap train
print("=== TAP TRAIN ===")
print("Kich thuoc:", train_df.shape)
print("So gia tri thieu:", train_df.isnull().sum().sum())
print("So dong trung lap:", train_df.duplicated().sum())
print("\nPhan bo nhan:")
print(train_df["label"].value_counts())

# Kiem tra tap test
print("\n=== TAP TEST ===")
print("Kich thuoc:", test_df.shape)
print("So gia tri thieu:", test_df.isnull().sum().sum())
print("So dong trung lap:", test_df.duplicated().sum())
print("\nPhan bo nhan:")
print(test_df["label"].value_counts())

# Xem vai dong dau
print("\n=== 5 DONG DAU TAP TRAIN ===")
print(train_df.head().to_string(index=False))

# Kiem tra cot dac trung
feature_columns = [
    "url_length",
    "dot_count",
    "subdomain_count",
    "host_is_ip",
    "hyphen_count",
    "uses_https"
]

print("\n=== THONG KE DAC TRUNG ===")
print(train_df[feature_columns].describe())
