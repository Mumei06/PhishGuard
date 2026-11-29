
import os
import re
import ipaddress
import fsspec
import pandas as pd
import pyarrow.parquet as pq

from urllib.parse import urlsplit, parse_qsl, unquote
from collections import Counter

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

BASE_URL = (
    "https://huggingface.co/datasets/"
    "phreshphish/phreshphish/resolve/main/data/"
)

BASE_FEATURES = [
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

NEW_FEATURES = [
    "nested_url_count",
    "has_encoded_url",
    "suspicious_path_keyword"
]

FEATURE_COLUMNS = BASE_FEATURES + NEW_FEATURES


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


def parse_url_consistently(url):
    original_url = str(url).strip()
    parsed = urlsplit(original_url)

    if not parsed.scheme and not original_url.startswith("//"):
        parsed = urlsplit("//" + original_url)

    return original_url, parsed


def extract_features(url):
    original_url, parsed = parse_url_consistently(url)

    hostname = (parsed.hostname or "").lower()
    path = parsed.path or ""
    query = parsed.query or ""
    lower_url = original_url.lower()

    try:
        ipaddress.ip_address(hostname)
        host_is_ip = 1
    except ValueError:
        host_is_ip = 0

    digit_ratio = (
        sum(char.isdigit() for char in original_url)
        / max(len(original_url), 1)
    )

    suspicious_words = [
        "login", "verify", "secure", "account",
        "update", "password", "signin", "confirm"
    ]

    suspicious_path_words = [
        "login", "verify", "secure", "account",
        "update", "password", "signin", "confirm",
        "support", "customer", "recover", "wallet"
    ]

    has_suspicious_keyword = int(
        any(word in lower_url for word in suspicious_words)
    )

    suspicious_path_keyword = int(
        any(word in (path + "?" + query).lower()
            for word in suspicious_path_words)
    )

    dot_count = hostname.count(".")
    subdomain_count = max(dot_count - 1, 0)

    path_depth = len([
        part for part in path.split("/") if part
    ])

    query_param_count = len(
        parse_qsl(query, keep_blank_values=True)
    )

    
    # Phan URL co the chua URL long nhau
    embedded_part = path + "?" + query

    # Giai ma toi da 3 lan de phat hien URL long nhau
    decoded_part = embedded_part

    for _ in range(3):
        new_part = unquote(decoded_part)

        if new_part == decoded_part:
            break

        decoded_part = new_part

    # Dem URL HTTP/HTTPS trong phan path va query sau giai ma
    nested_url_count = len(re.findall(
        r"https?://",
        decoded_part,
        flags=re.IGNORECASE
    ))

    # Phat hien dau hieu ma hoa lien quan den URL
    has_encoded_url = int(
        bool(re.search(
            r"%(?:3a|2f|253a|252f)",
            embedded_part,
            flags=re.IGNORECASE
        ))
    )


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
        "has_punycode": int("xn--" in hostname),
        "nested_url_count": nested_url_count,
        "has_encoded_url": has_encoded_url,
        "suspicious_path_keyword": suspicious_path_keyword
    }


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


def make_feature_table(raw_df):
    records = [
        extract_features(url)
        for url in raw_df["url"]
    ]

    features_df = pd.DataFrame(records)
    features_df = features_df[FEATURE_COLUMNS]

    features_df.insert(0, "url", raw_df["url"].values)
    features_df["label"] = raw_df["label"].values

    return features_df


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

print("Dang trich xuat dac trung V4...")

train_df = make_feature_table(train_selected)
test_df = make_feature_table(test_selected)

train_path = os.path.join(
    DATA_DIR, "train_url_features_v4.csv"
)

test_path = os.path.join(
    DATA_DIR, "test_url_features_v4.csv"
)

train_df.to_csv(train_path, index=False)
test_df.to_csv(test_path, index=False)

print("\nHoan thanh tao du lieu V4!")
print("Train:", train_df.shape)
print("Test:", test_df.shape)
print("So dac trung:", len(FEATURE_COLUMNS))

print("\nNhan train:")
print(Counter(train_df["label"]))

print("\nNhan test:")
print(Counter(test_df["label"]))

print("\nKiem tra gia tri thieu:")
print("Train:", int(train_df.isna().sum().sum()))
print("Test:", int(test_df.isna().sum().sum()))

print("\nThong ke 3 dac trung moi:")
print(train_df[NEW_FEATURES].describe().to_string())

print("\nDa luu:")
print(train_path)
print(test_path)

