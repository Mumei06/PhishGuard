
import os
import joblib
import pandas as pd
import shap

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(
    ROOT_DIR, "models", "random_forest_v4.joblib"
)

DATA_PATH = os.path.join(
    ROOT_DIR, "data", "train_url_features_v4.csv"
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
    "has_punycode",
    "nested_url_count",
    "has_encoded_url",
    "suspicious_path_keyword"
]


def main():
    print("=== PHISHGUARD V4 - SHAP ===")

    # Nap mo hinh va du lieu huan luyen lam du lieu nen
    model = joblib.load(MODEL_PATH)

    train_df = pd.read_csv(DATA_PATH)
    X_train = train_df[FEATURE_COLUMNS]

    # Nhap URL can giai thich
    url = input("Nhap URL can giai thich: ").strip()

    if not url:
        print("URL khong duoc de trong.")
        return

    # Tai su dung ham trich xuat dac trung cua V4
    from predict_url_v4 import extract_features

    features = extract_features(url)

    X_input = pd.DataFrame(
        [[features[col] for col in FEATURE_COLUMNS]],
        columns=FEATURE_COLUMNS
    )

    # Du doan
    prediction = model.predict(X_input)[0]
    classes = list(model.classes_)
    phish_index = classes.index("phish")

    print("\nURL:", url)
    print("Nhan du doan:", prediction)

    # Tao bo giai thich SHAP cho Random Forest
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_input)

    # Xu ly cac dang dau ra SHAP khac nhau
    if isinstance(shap_values, list):
        phish_values = shap_values[phish_index][0]
    else:
        values = shap_values

        if values.ndim == 3:
            # Dang (so mau, so dac trung, so lop)
            phish_values = values[0, :, phish_index]
        elif values.ndim == 2:
            # Dang (so mau, so dac trung)
            phish_values = values[0]
        else:
            raise ValueError(
                "Dinh dang SHAP khong duoc ho tro: "
                + str(values.shape)
            )

    explanation_df = pd.DataFrame({
        "feature": FEATURE_COLUMNS,
        "value": [features[col] for col in FEATURE_COLUMNS],
        "shap_value": phish_values
    })

    explanation_df["abs_shap"] = (
        explanation_df["shap_value"].abs()
    )

    explanation_df = explanation_df.sort_values(
        "abs_shap",
        ascending=False
    )

    print("\nTop 10 dac trung co dong gop SHAP lon nhat:")
    print(
        explanation_df[
            ["feature", "value", "shap_value"]
        ].head(10).to_string(index=False)
    )

    print(
        "\nSHAP duong thuong day dau ra ve phia lop phish; "
        "SHAP am thuong day theo chieu nguoc lai."
    )

    print(
        "Luu y: SHAP giai thich dau ra mo hinh, "
        "khong xac nhan website thuc te la lua dao."
    )


if __name__ == "__main__":
    main()
