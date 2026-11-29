
#Import thu vien xu ly du lieu
import os
import pandas as pd

#Xac dinh thu muc goc cua du an
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT_DIR, "data")

#Doc du lieu kiem thu V3
data_path = os.path.join(DATA_DIR, "test_url_features_v3.csv")

if not os.path.exists(data_path):
    raise FileNotFoundError(
        f"Khong tim thay file du lieu: {data_path}"
    )

df = pd.read_csv(data_path)

#Kiem tra cac cot bat buoc
if "label" not in df.columns:
    raise ValueError("Du lieu khong co cot label.")

#Lay danh sach dac trung, loai bo URL va nhan
feature_columns = [
    col for col in df.columns
    if col not in ["url", "label"]
]

#So sanh gia tri trung binh giua hai nhom
means = df.groupby("label")[feature_columns].mean().T

#Tinh chenh lech phish - benign
if "phish" not in means.columns or "benign" not in means.columns:
    raise ValueError(
        "Can co hai nhom label: benign va phish. "
        f"Cac nhom hien co: {list(means.columns)}"
    )

means["difference"] = means["phish"] - means["benign"]
means["absolute_difference"] = means["difference"].abs()

#Sap xep dac trung co chenh lech lon nhat len dau
means = means.sort_values(
    "absolute_difference",
    ascending=False
)

#In ket qua
print("SO SANH DAC TRUNG BENIGN VA PHISH - V3")
print(f"So mau kiem thu: {len(df)}")
print(f"So dac trung: {len(feature_columns)}")
print()
print(means.round(4).to_string())
print("\nDa hoan thanh so sanh dac trung.")
