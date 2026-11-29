
import os
import joblib
import pandas as pd
from urllib.parse import urlsplit

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(ROOT_DIR, "models", "random_forest_v3.joblib")

#Tai mo hinh V3
model = joblib.load(MODEL_PATH)

#Trich xuat dac trung giong V3
def extract_features(original_url):
    original_url = str(original_url).strip()

    parsed = urlsplit(original_url)

    if not parsed.scheme and not original_url.startswith("//"):
        parsed = urlsplit("//" + original_url)

    hostname = parsed.hostname or ""
    path = parsed.path or ""

    #Dem so tham so truy van
    query_params = [
        item for item in parsed.query.split("&") if item
    ]

    #Tinh ti le ky tu so trong URL
    digit_ratio = (
        sum(char.isdigit() for char in original_url)
        / len(original_url)
        if original_url else 0
    )

    features = {
        "url_length": len(original_url),
        "hostname_length": len(hostname),
        "dot_count": hostname.count("."),
        "subdomain_count": max(hostname.count(".") - 1, 0),
        "host_is_ip": int(
            all(part.isdigit() for part in hostname.split("."))
            and len(hostname.split(".")) == 4
        ),
        "hyphen_count": hostname.count("-"),
        "uses_https": int(
            urlsplit(original_url).scheme.lower() == "https"
        ),
        "has_at_symbol": int("@" in original_url),
        "path_length": len(path),
        "path_depth": len([
            part for part in path.split("/") if part
        ]),
        "query_param_count": len(query_params),
        "digit_ratio": digit_ratio,
        "has_suspicious_keyword": int(
            any(word in original_url.lower() for word in [
                "login", "verify", "update", "secure",
                "account", "password", "banking"
            ])
        ),
        "has_double_slash_path": int("//" in path),
        "percent_encoded_count": original_url.count("%"),
        "has_punycode": int("xn--" in hostname.lower())
    }

    return features


#Kiem tra URL dau vao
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

    return True, ""


#Du doan URL
def predict_url(url):
    features = extract_features(url)

    #Dam bao thu tu cot khop voi du lieu huan luyen
    X = pd.DataFrame([features])

    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]

    classes = list(model.classes_)
    benign_probability = probabilities[classes.index("benign")]
    phish_probability = probabilities[classes.index("phish")]

    print("\nURL:", url)
    print("Ket qua:", "CO NGUY CO LUA DAO" if prediction == "phish"
          else "CHUA PHAT HIEN NGUY CO LUA DAO")
    print(f"Xac suat mo hinh gan nhan benign: {benign_probability:.2%}")
    print(f"Xac suat mo hinh gan nhan phish: {phish_probability:.2%}")
    print("Luu y: Ket qua chi mang tinh tham khao, khong dam bao an toan.")


#Chuong trinh chinh
def main():
    print("=== PhishGuard V3 ===")
    print("Nhap 'exit' de thoat.")

    while True:
        url = input("\nNhap URL can kiem tra: ").strip()

        if url.lower() == "exit":
            print("Da thoat PhishGuard V3.")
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
