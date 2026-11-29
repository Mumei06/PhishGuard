
import os
import ipaddress
import joblib

from urllib.parse import urlsplit, parse_qsl

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(
    ROOT_DIR, "models", "random_forest_v2.joblib"
)

# Nap mo hinh da huan luyen
model = joblib.load(MODEL_PATH)


# Trich xuat dung 16 dac trung nhu luc huan luyen
def extract_features(url):
    original_url = url.strip()
    parsed = urlsplit(original_url)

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

    dot_count = hostname.count(".")
    subdomain_count = max(dot_count - 1, 0)

    path_depth = len([
        part for part in path.split("/") if part
    ])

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
        "uses_https": int(parsed.scheme.lower() == "https"),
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


# Nhan URL va kiem tra
while True:
    url = input(
        "\nNhap URL (go exit de thoat): "
    ).strip()

    if url.lower() == "exit":
        print("Da ket thuc chuong trinh.")
        break

    # Chi chap nhan URL HTTP hoac HTTPS
    try:
        parsed = urlsplit(url)

        if (
            parsed.scheme.lower() not in ["http", "https"]
            or not parsed.hostname
            or any(char.isspace() for char in url)
            or parsed.username is not None
            or parsed.password is not None
        ):
            print(
                "URL khong hop le. "
                "Hay nhap URL bat dau bang http:// hoac https://"
            )
            continue

        # Kiem tra hostname hop le
        _ = parsed.port

    except ValueError:
        print("URL khong hop le.")
        continue

    # Tao du lieu theo dung thu tu mo hinh
    features = extract_features(url)

    feature_names = [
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

    import pandas as pd

    X = pd.DataFrame(
        [[features[name] for name in feature_names]],
        columns=feature_names
    )

    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]

    class_index = list(model.classes_).index(prediction)
    confidence = probabilities[class_index] * 100

    print("\nKet qua du doan:")
    print("URL:", url)

    if prediction == "phish":
        print("Phan loai: CO DAU HIEU PHISHING")
    else:
        print("Phan loai: BENIGN")

    print(f"Do tin cay theo mo hinh: {confidence:.2f}%")
    print(
        "Luu y: Day la du doan cua mo hinh, "
        "khong phai ket luan chac chan ve muc do an toan."
    )
