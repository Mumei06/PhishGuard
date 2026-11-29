
import pandas as pd
import shap

from urllib.parse import urlsplit

from .trusted_domains import check_trusted_domain
from .predict_url_v4 import (
    model,
    FEATURE_COLUMNS,
    extract_features,
    validate_url,
)

# Diem phishing toi da hien thi cho ten mien nam trong whitelist
TRUSTED_MAX_PHISH_SCORE = 0.05

# Tao bo giai thich SHAP khi can su dung
_explainer = None


def get_explainer():
    global _explainer

    if _explainer is None:
        _explainer = shap.TreeExplainer(model)

    return _explainer


def analyze_url(url):
    # Kiem tra URL dau vao
    url = url.strip()
    is_valid, error_message = validate_url(url)

    if not is_valid:
        return {
            "success": False,
            "error": error_message,
        }

    # Trich xuat 19 dac trung theo dung thu tu V4
    features = extract_features(url)

    X_input = pd.DataFrame(
        [[features[col] for col in FEATURE_COLUMNS]],
        columns=FEATURE_COLUMNS,
    )

    # Du doan bang mo hinh da huan luyen
    prediction = str(model.predict(X_input)[0])
    probabilities = model.predict_proba(X_input)[0]
    classes = list(model.classes_)

    benign_score = float(
        probabilities[classes.index("benign")]
    )
    phish_score = float(
        probabilities[classes.index("phish")]
    )

    # Lop whitelist: ha diem cho ten mien dang tin cay da biet.
    # Giu lai diem goc cua mo hinh de minh bach.
    model_prediction = prediction
    model_benign_score = benign_score
    model_phish_score = phish_score

    hostname = urlsplit(url).hostname or ""
    trusted, matched_domain = check_trusted_domain(hostname, features)

    if trusted:
        phish_score = min(phish_score, TRUSTED_MAX_PHISH_SCORE)
        benign_score = 1.0 - phish_score
        prediction = "benign"

    # Tinh SHAP cho lop phish
    shap_values = get_explainer().shap_values(X_input)
    phish_index = classes.index("phish")

    if isinstance(shap_values, list):
        phish_values = shap_values[phish_index][0]

    else:
        values = shap_values

        if values.ndim == 3:
            phish_values = values[0, :, phish_index]

        elif values.ndim == 2:
            phish_values = values[0]

        else:
            raise ValueError(
                f"SHAP shape khong duoc ho tro: {values.shape}"
            )

    # Sap xep cac dac trung theo do lon dong gop SHAP
    explanations = []

    for index, feature_name in enumerate(FEATURE_COLUMNS):
        shap_value = float(phish_values[index])

        explanations.append({
            "feature": feature_name,
            "value": float(features[feature_name]),
            "shap_value": shap_value,
        })

    explanations.sort(
        key=lambda item: abs(item["shap_value"]),
        reverse=True,
    )

    return {
        "success": True,
        "prediction": prediction,
        "benign_score": benign_score,
        "phish_score": phish_score,
        "features": features,
        "explanations": explanations[:10],
        "trusted_domain": trusted,
        "matched_domain": matched_domain,
        "model_prediction": model_prediction,
        "model_benign_score": model_benign_score,
        "model_phish_score": model_phish_score,
        "warning": (
            "Model scores are not proof of real-world safety "
            "or phishing."
            + (
                f" Domain '{matched_domain}' is on the trusted list, so "
                "the displayed score was capped; raw model scores are in "
                "model_* fields."
                if trusted else ""
            )
        ),
    }
