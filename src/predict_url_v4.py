
import os
import re
import ipaddress
import joblib
import pandas as pd

from urllib.parse import urlsplit, parse_qsl, unquote

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(
    ROOT_DIR, "models", "random_forest_v4.joblib"
)

# Nap mo hinh V4
model = joblib.load(MODEL_PATH)

# Danh sach 19 dac trung dung khi huan luyen V4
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
    "has_punycode",
    "nested_url_count",
    "has_encoded_url",
    "suspicious_path_keyword"
]


# Chuan hoa cach phan tich URL giong V4
def parse_url_consistently(url):
    original_url = str(url).strip()
    parsed = urlsplit(original_url)

    if not parsed.scheme and not original_url.startswith("//"):
        parsed = urlsplit("//" + original_url)

    return original_url, parsed


# Trich xuat dung 19 dac trung V4
def extract_features(url):
    original_url, parsed = parse_url_consistently(url)

    hostname = (parsed.hostname or "").lower()
    path = parsed.path or ""
    query = parsed.query or ""
    lower_url = original_url.lower()

    # Kiem tra hostname co phai dia chi IP
    try:
        ipaddress.ip_address(hostname)
        host_is_ip = 1
    except ValueError:
        host_is_ip = 0

    # Tinh ti le ky tu so
    digit_ratio = (
        sum(char.isdigit() for char in original_url)
        / max(len(original_url), 1)
    )

    # Tu khoa dang ngo trong toan bo URL
    suspicious_words = [
        "login", "verify", "secure", "account",
        "update", "password", "signin", "confirm"
    ]

    has_suspicious_keyword = int(
        any(word in lower_url for word in suspicious_words)
    )

    # Tu khoa dang ngo trong path va query
    suspicious_path_words = [
        "login", "verify", "secure", "account",
        "update", "password", "signin", "confirm",
        "support", "customer", "recover", "wallet"
    ]

    suspicious_path_keyword = int(
        any(
            word in (path + "?" + query).lower()
            for word in suspicious_path_words
        )
    )

    # Dem URL long nhau sau khi giai ma toi da 3 lan
    embedded_part = path + "?" + query
    decoded_part = embedded_part

    for _ in range(3):
        new_part = unquote(decoded_part)

        if new_part == decoded_part:
            break

        decoded_part = new_part

    nested_url_count = len(re.findall(
        r"https?://",
        decoded_part,
        flags=re.IGNORECASE
    ))

    # Phat hien dau hieu ma hoa URL
    has_encoded_url = int(
        bool(re.search(
            r"%(?:3a|2f|253a|252f)",
            embedded_part,
            flags=re.IGNORECASE
        ))
    )

    # Tra ve dung ten va thu tu dac trung V4
    features = {
        "url_length": len(original_url),
        "hostname_length": len(hostname),
        "dot_count": hostname.count("."),
        "subdomain_count": max(hostname.count(".") - 1, 0),
        "host_is_ip": host_is_ip,
        "hyphen_count": hostname.count("-"),
        "uses_https": int(
            urlsplit(original_url).scheme.lower() == "https"
        ),
        "has_at_symbol": int("@" in original_url),
        "path_length": len(path),
        "path_depth": len([
            part for part in path.split("/") if part
        ]),
        "query_param_count": len(
            parse_qsl(query, keep_blank_values=True)
        ),
        "digit_ratio": digit_ratio,
        "has_suspicious_keyword": has_suspicious_keyword,
        "has_double_slash_path": int("//" in path),
        "percent_encoded_count": original_url.count("%"),
        "has_punycode": int("xn--" in hostname),
        "nested_url_count": nested_url_count,
        "has_encoded_url": has_encoded_url,
        "suspicious_path_keyword": suspicious_path_keyword
    }

    return features


# Kiem tra URL dau vao
def validate_url(url):
    url = url.strip()

    if not url:
        return False, "URL khong duoc de trong."

    if any(char.isspace() for char in url):
        return False, "URL khong duoc chua khoang trang."

    parsed = urlsplit(url)

    if parsed.scheme.lower() not in ["http", "https"]:
        return False, "URL phai bat dau bang http:// hoac https://."

    if not parsed.hostname:
        return False, "URL khong co hostname hop le."

    if parsed.username or parsed.password:
        return False, "URL khong duoc chua thong tin dang nhap."

    try:
        parsed.port
    except ValueError:
        return False, "Cong (port) trong URL khong hop le."

    try:
        ipaddress.ip_address(parsed.hostname)
    except ValueError:
        # Chap nhan hostname khong phai dia chi IP
        pass

    return True, ""



# Giai thich cac dau hieu tim thay trong URL
def explain_prediction(features, prediction, phish_score):
    print("\n=== GIAI THICH KET QUA ===")

    signals = []

    # Kiem tra cac dau hieu cu the
    if features["path_length"] > 50:
        signals.append(
            "Duong dan URL dai hon 50 ky tu."
        )

    if features["query_param_count"] >= 3:
        signals.append(
            "URL co tu 3 tham so query tro len."
        )

    if features["hyphen_count"] >= 2:
        signals.append(
            "Hostname co nhieu dau gach noi."
        )

    if features["host_is_ip"] == 1:
        signals.append(
            "Hostname dang la dia chi IP."
        )

    if features["has_suspicious_keyword"] == 1:
        signals.append(
            "URL chua tu khoa nhu login, verify, secure, password."
        )

    if features["has_encoded_url"] == 1:
        signals.append(
            "Phat hien dau hieu ma hoa URL."
        )

    if features["nested_url_count"] > 0:
        signals.append(
            "Duong dan hoac query chua URL long ben trong."
        )

    if features["has_punycode"] == 1:
        signals.append(
            "Hostname co chuoi xn-- (Punycode)."
        )

    if features["has_at_symbol"] == 1:
        signals.append(
            "URL co ky tu @; can kiem tra ky hostname thuc te."
        )

    if features["uses_https"] == 0:
        signals.append(
            "URL khong su dung HTTPS."
        )

    if features["percent_encoded_count"] >= 3:
        signals.append(
            "URL co nhieu ky tu % co the dung trong ma hoa."
        )

    if features["suspicious_path_keyword"] == 1:
        signals.append(
            "Path hoac query co tu khoa nhu login, verify, "
            "support, recover hoac wallet."
        )

    if signals:
        print("Dau hieu quan sat duoc:")
        for signal in signals:
            print("- " + signal)
    else:
        print(
            "Chua phat hien cac dau hieu dang duoc kiem tra "
            "boi quy tac giai thich."
        )

    # Thu tu quan trong tong the tu bao cao V4
    global_importance = [
        ("path_length", "Do dai duong dan"),
        ("query_param_count", "So tham so query"),
        ("hyphen_count", "So dau gach noi trong hostname"),
        ("digit_ratio", "Ti le ky tu so"),
        ("uses_https", "Su dung HTTPS"),
        ("percent_encoded_count", "So ky tu %"),
        ("hostname_length", "Do dai hostname"),
        ("has_encoded_url", "Dau hieu URL ma hoa"),
        ("url_length", "Do dai URL"),
        ("suspicious_path_keyword", "Tu khoa trong path/query")
    ]

    print("\nCac dac trung co muc quan trong tong the cao:")
    for feature, description in global_importance[:5]:
        print(
            "- " + description + ": "
            + str(features[feature])
        )

    print(
        "\nLuu y: Danh sach tren dua tren muc quan trong "
        "tong the cua mo hinh, khong phai bang chung rang "
        "cac dac trung nay gay ra du doan cua URL hien tai."
    )

    if 0.40 <= phish_score <= 0.60:
        print(
            "Muc canh bao: Diem phish gan nguong 50%, "
            "nen xem ket qua la chua chac chan."
        )

    if prediction == "phish":
        print(
            "Khuyen nghi: Kiem tra them nguon goc va "
            "ten mien truoc khi dang nhap hoac cung cap du lieu."
        )
    else:
        print(
            "Khuyen nghi: Khong xem ket qua nay la bao dam an toan; "
            "van can kiem tra website truoc khi cung cap du lieu."
        )


# Du doan URL
def predict_url(url):
    features = extract_features(url)

    # Tao DataFrame dung thu tu cot khi huan luyen
    X = pd.DataFrame(
        [[features[col] for col in FEATURE_COLUMNS]],
        columns=FEATURE_COLUMNS
    )

    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]
    classes = list(model.classes_)

    benign_score = probabilities[classes.index("benign")]
    phish_score = probabilities[classes.index("phish")]

    print("\nURL:", url)

    if prediction == "phish":
        print("Ket qua: CO NGUY CO LUA DAO")
    else:
        print("Ket qua: CHUA PHAT HIEN NGUY CO LUA DAO")

    print(f"Diem mo hinh gan nhan benign: {benign_score:.2%}")
    print(f"Diem mo hinh gan nhan phish: {phish_score:.2%}")

    print("\nMot so dac trung URL:")
    print("Do dai URL:", features["url_length"])
    print("Do dai path:", features["path_length"])
    print("So tham so query:", features["query_param_count"])
    print("Co HTTPS:", features["uses_https"])
    print("Co tu khoa dang ngo:", features["has_suspicious_keyword"])
    print("Co URL ma hoa:", features["has_encoded_url"])
    print("So URL long nhau:", features["nested_url_count"])

    print(
        "\nLuu y: Diem tren la dau ra cua mo hinh, "
        "khong phai xac suat an toan thuc te."
    )
    explain_prediction(features, prediction, phish_score)


# Chuong trinh chinh
def main():
    print("=== PhishGuard V4 ===")
    print("Nhap 'exit' de thoat.")

    while True:
        url = input("\nNhap URL can kiem tra: ").strip()

        if url.lower() == "exit":
            print("Da thoat PhishGuard V4.")
            break

        is_valid, error_message = validate_url(url)

        if not is_valid:
            print("Loi:", error_message)
            continue

        try:
            predict_url(url)
        except Exception as error:
            print("Khong the du doan URL:", error)


if __name__ == "__main__":
    main()
