
import os
import ipaddress
import fsspec
import pandas as pd
import pyarrow.parquet as pq

from urllib.parse import urlsplit, parse_qsl
from collections import Counter

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

BASE_URL = (
    "https://huggingface.co/datasets/"
    "phreshphish/phreshphish/resolve/main/data/"
)

FEATURE_COLUMNS = [
    "url_length",
    "hostname_length",
    "dot_count",
    "subdomain_count",
    "host_is_ip",
    "hyphen_count",
    "uses_https",
    "has_at_symbol",
    "path_length",
    "path_depth",
    "query_param_count",
    "digit_ratio",
    "has_suspicious_keyword",
    "has_double_slash_path",
    "percent_encoded_count",
    "has_punycode"
]


# Doc URL va nhan tu Parquet
def read_parquet(filename):
    url = BASE_URL + filename

    with fsspec.open(url, "rb", block_size=1024 * 1024) as f:
        parquet_file = pq.ParquetFile(f)
        table = parquet_file.read(columns=["url", "label"])

    df = table.to_pandas()
    df = df.dropna(subset=["url", "label"])
    df["url"] = df["url"].astype(str)
    df = df[df["label"].isin(["benign", "phish"])]

    return df


# Phan tich URL, ho tro ca URL thieu giao thuc
def parse_url_consistently(url):
    original_url = str(url).strip()
    parsed = urlsplit(original_url)

    # Chi them // khi URL chua co giao thuc
    # va chua phai URL dang protocol-relative
    if not parsed.scheme and not original_url.startswith("//"):
        parsed = urlsplit("//" + original_url)

    return original_url, parsed


# Trich xuat 16 dac trung tu URL
def extract_features(url):
    original_url, parsed = parse_url_consistently(url)

    hostname = (parsed.hostname or "").lower()
    path = parsed.path or ""

    # Kiem tra dia chi IP
    try:
        ipaddress.ip_address(hostname)
        host_is_ip = 1
    except ValueError:
        host_is_ip = 0

    # Tinh ty le chu so
    digit_ratio = (
        sum(char.isdigit() for char in original_url)
        / max(len(original_url), 1)
    )

    # Tim tu khoa dang ngo
    suspicious_words = [
        "login", "verify", "secure", "account",
        "update", "password", "signin", "confirm"
    ]

    has_suspicious_keyword = int(
        any(word in original_url.lower() for word in suspicious_words)
    )

    # Dem dau cham va ten mien phu
    dot_count = hostname.count(".")
    subdomain_count = max(dot_count - 1, 0)

    # Dem do sau duong dan
    path_depth = len([
        part for part in path.split("/") if part
    ])

    # Dem tham so truy van
    query_param_count = len(parse_qsl(
        parsed.query, keep_blank_values=True
    ))

    return {
        "url_length": len(original_url),
        "hostname_length": len(hostname),
        "dot_count": dot_count,
        "subdomain_count": subdomain_count,
        "host_is_ip": host_is_ip,
        "hyphen_count": hostname.count("-"),
        "uses_https": int(
            urlsplit(original_url).scheme.lower() == "https"
        ),
        "has_at_symbol": int("@" in original_url),
        "path_length": len(path),
        "path_depth": path_depth,
        "query_param_count": query_param_count,
        "digit_ratio": digit_ratio,
        "has_suspicious_keyword": has_suspicious_keyword,
        "has_double_slash_path": int("//" in path),
        "percent_encoded_count": original_url.count("%"),
        "has_punycode": int("xn--" in hostname)
    }


# Chon mau theo nhan
def select_samples(df, label, sample_count):
    group = df[df["label"] == label]

    if len(group) < sample_count:
        raise ValueError(
            f"Khong du mau cho nhan {label}: {len(group)}"
        )

    return group.sample(
        n=sample_count,
        random_state=42
    )


# Tao bang dac trung va giu URL goc de kiem tra loi
def make_feature_table(raw_df):
    records = [
        extract_features(url)
        for url in raw_df["url"]
    ]

    features_df = pd.DataFrame(records)
    features_df = features_df[FEATURE_COLUMNS]

    # Luu URL goc trong CSV de truy vet khi can
    features_df.insert(0, "url", raw_df["url"].values)
    features_df["label"] = raw_df["label"].values

    return features_df


# Doc du lieu huan luyen
print("Dang doc du lieu huan luyen...")

train_parts = [
    read_parquet("train-000.parquet"),
    read_parquet("train-001.parquet")
]

train_raw = pd.concat(train_parts, ignore_index=True)
train_raw = train_raw.drop_duplicates(subset=["url"])

train_selected = pd.concat([
    select_samples(train_raw, "benign", 1000),
    select_samples(train_raw, "phish", 1000)
], ignore_index=True)

train_urls = set(train_selected["url"])

# Doc du lieu kiem tra
print("Dang doc du lieu kiem tra...")

test_parts = [
    read_parquet("test-000.parquet"),
    read_parquet("test-001.parquet")
]

test_raw = pd.concat(test_parts, ignore_index=True)
test_raw = test_raw.drop_duplicates(subset=["url"])
test_raw = test_raw[~test_raw["url"].isin(train_urls)]

test_selected = pd.concat([
    select_samples(test_raw, "benign", 500),
    select_samples(test_raw, "phish", 500)
], ignore_index=True)


# Tao bang dac trung
print("Dang trich xuat dac trung...")

train_df = make_feature_table(train_selected)
test_df = make_feature_table(test_selected)

# Luu thanh file V3 rieng
train_path = os.path.join(
    DATA_DIR, "train_url_features_v3.csv"
)

test_path = os.path.join(
    DATA_DIR, "test_url_features_v3.csv"
)

train_df.to_csv(train_path, index=False)
test_df.to_csv(test_path, index=False)

print("\nHoan thanh tao du lieu V3!")
print("Train:", train_df.shape)
print("Test:", test_df.shape)
print("So dac trung:", len(FEATURE_COLUMNS))

print("\nNhan train:")
print(Counter(train_df["label"]))

print("\nNhan test:")
print(Counter(test_df["label"]))

print("\nDa luu:")
print(train_path)
print(test_path)
