
import os
import random
import ipaddress
import fsspec
import pandas as pd
import pyarrow.parquet as pq
from urllib.parse import urlsplit

# Cau hinh
DATASET_ID = "phreshphish/phreshphish"
BASE_URL = (
    "https://huggingface.co/datasets/"
    + DATASET_ID
    + "/resolve/main/data/"
)

TRAIN_PER_CLASS = 1000
TEST_PER_CLASS = 500
SEED = 42

# Thu muc luu ket qua
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)


# Doc URL va nhan tu mot tep Parquet
def read_parquet(filename):
    file_url = BASE_URL + filename

    print("Dang doc:", filename)

    with fsspec.open(
        file_url,
        "rb",
        block_size=1024 * 1024
    ) as file:
        parquet_file = pq.ParquetFile(file)

        table = parquet_file.read_row_group(
            0,
            columns=["url", "label"]
        )

        urls = table["url"].to_pylist()
        labels = table["label"].to_pylist()

    rows = []

    for url, label in zip(urls, labels):
        if url and label in ["phish", "benign"]:
            rows.append({
                "url": url,
                "label": label
            })

    print("So mau doc duoc:", len(rows))
    return rows


# Trich xuat dac trung tu URL
def extract_features(url):
    try:
        parsed = urlsplit(url)
        hostname = (parsed.hostname or "").lower()

        # Kiem tra hostname co phai dia chi IP
        try:
            ipaddress.ip_address(hostname)
            host_is_ip = 1
        except ValueError:
            host_is_ip = 0

        return {
            "url_length": len(url),
            "dot_count": hostname.count("."),
            "subdomain_count": max(0, hostname.count(".") - 1),
            "host_is_ip": host_is_ip,
            "hyphen_count": hostname.count("-"),
            "uses_https": int(parsed.scheme.lower() == "https")
        }

    except Exception:
        return None


# Chon mau can bang theo nhan
def select_balanced(rows, per_class, excluded_urls=None):
    excluded_urls = excluded_urls or set()

    # Loai URL trung va URL da co trong tap khac
    unique_rows = {}
    for row in rows:
        url = row["url"]

        if url not in excluded_urls:
            unique_rows.setdefault(url, row)

    selected = []
    rng = random.Random(SEED)

    for label in ["benign", "phish"]:
        candidates = [
            row for row in unique_rows.values()
            if row["label"] == label
        ]

        rng.shuffle(candidates)

        if len(candidates) < per_class:
            raise ValueError(
                f"Khong du mau {label}: "
                f"can {per_class}, co {len(candidates)}"
            )

        selected.extend(candidates[:per_class])

    rng.shuffle(selected)
    return selected


# Tao bo du lieu train
print("\n=== TAO TAP TRAIN ===")

train_rows = []
train_rows.extend(read_parquet("train-000.parquet"))
train_rows.extend(read_parquet("train-001.parquet"))

train_selected = select_balanced(
    train_rows,
    TRAIN_PER_CLASS
)

train_urls = {row["url"] for row in train_selected}

print("So mau train da chon:", len(train_selected))


# Tao bo du lieu test
print("\n=== TAO TAP TEST ===")

test_rows = []
test_selected = []

for i in range(21):
    filename = f"test-{i:03d}.parquet"
    new_rows = read_parquet(filename)

    test_rows.extend(new_rows)

    # Chon lai tu cac mau da doc, khong trung tap train
    available = [
        row for row in test_rows
        if row["url"] not in train_urls
    ]

    counts = pd.Series(
        [row["label"] for row in available]
    ).value_counts()

    if (
        counts.get("benign", 0) >= TEST_PER_CLASS
        and counts.get("phish", 0) >= TEST_PER_CLASS
    ):
        test_selected = select_balanced(
            available,
            TEST_PER_CLASS,
            excluded_urls=train_urls
        )
        break

if len(test_selected) != TEST_PER_CLASS * 2:
    raise ValueError(
        "Khong du mau test can bang. "
        "Hay kiem tra lai cac tep test."
    )

print("So mau test da chon:", len(test_selected))


# Chuyen URL thanh bang dac trung
def build_feature_table(rows):
    result = []

    for row in rows:
        features = extract_features(row["url"])

        if features is None:
            continue

        features["label"] = row["label"]
        result.append(features)

    return pd.DataFrame(result)


train_df = build_feature_table(train_selected)
test_df = build_feature_table(test_selected)

# Luu CSV
train_path = os.path.join(DATA_DIR, "train_url_features.csv")
test_path = os.path.join(DATA_DIR, "test_url_features.csv")

train_df.to_csv(train_path, index=False)
test_df.to_csv(test_path, index=False)

# Bao cao ket qua
print("\n=== KET QUA ===")
print("Train:", train_df.shape)
print(train_df["label"].value_counts())

print("\nTest:", test_df.shape)
print(test_df["label"].value_counts())

print("\nSo URL trung giua train va test:",
      len(train_urls.intersection(
          {row["url"] for row in test_selected}
      )))

print("\nDa luu:")
print(train_path)
print(test_path)
