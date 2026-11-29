# 🛡️ PhishGuard

**Hệ thống dự báo nguy cơ lừa đảo phishing thông qua phân tích URL bằng học máy**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Random%20Forest-F7931E?logo=scikitlearn&logoColor=white)
![SHAP](https://img.shields.io/badge/Explainable%20AI-SHAP-blueviolet)

PhishGuard là ứng dụng web dùng học máy để phân tích **cấu trúc chuỗi URL** và dự báo URL đó có dấu hiệu phishing hay không. Ngoài nhãn dự đoán (`benign` / `phish`), hệ thống dùng **SHAP** để chỉ ra những đặc trưng nào ảnh hưởng nhiều nhất đến kết quả, giúp người dùng hiểu *vì sao* mô hình đưa ra dự đoán đó.

> ⚠️ **Lưu ý:** PhishGuard là sản phẩm thử nghiệm, chỉ **dự báo nguy cơ** dựa trên đặc trưng URL. Hệ thống không truy cập nội dung website, không kiểm tra chứng chỉ hay danh tiếng tên miền. Kết quả không phải bằng chứng tuyệt đối rằng một website an toàn hay độc hại — đừng dùng nó làm căn cứ duy nhất khi nhập mật khẩu hoặc thông tin tài chính.

---

## 📸 Giao diện

<!--
  Cách thêm ảnh: bỏ file .png vào thư mục docs/images/ với đúng tên bên dưới,
  hoặc đổi đường dẫn cho khớp với tên file của bạn.
-->

<table>
  <tr>
    <td align="center"><img src="docs/images/welcome.png" alt="Màn hình chào" width="420"><br><sub>Màn hình chào</sub></td>
    <td align="center"><img src="docs/images/mode-select.png" alt="Chọn chế độ quét" width="420"><br><sub>Chọn chế độ quét</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/basic-mode.png" alt="Basic Mode" width="420"><br><sub>Basic Mode — đồng hồ rủi ro</sub></td>
    <td align="center"><img src="docs/images/advanced-mode.png" alt="Advanced Mode với SHAP" width="420"><br><sub>Advanced Mode — điểm số và SHAP</sub></td>
  </tr>
</table>

## ✨ Tính năng

- **Phân tích URL tức thì**: nhập URL, nhận nhãn dự đoán cùng điểm của hai lớp `benign` và `phish`.
- **Hai chế độ giao diện**
  - **Basic Mode** (Quét cơ bản): kết quả trực quan dạng đồng hồ, lời khuyên ngắn gọn, dễ dùng cho người không rành công nghệ.
  - **Advanced Mode** (Quét chuyên sâu): hiển thị điểm số mô hình và các yếu tố ảnh hưởng theo SHAP.
- **Giải thích dự đoán bằng SHAP**: tối đa 10 đặc trưng đóng góp lớn nhất vào kết quả.
- **Lớp tên miền tin cậy (whitelist)**: hạ điểm cho các tên miền lớn đã biết, kèm các chốt an toàn chống lợi dụng.
- **Song ngữ Việt / Anh**: chuyển đổi nhanh ngay trên giao diện.
- **REST API** `/api/analyze` để tích hợp vào ứng dụng khác.

## 🚀 Chạy nhanh

### Cách 1: Windows (khuyến nghị)

Nhấp đúp vào **`start_phishguard.bat`**. File này sẽ tự động:

1. Tạo môi trường ảo tại `%LOCALAPPDATA%\PhishGuard\venv` (đường dẫn ngắn để tránh lỗi giới hạn 260 ký tự của Windows) và tạo lại nếu môi trường cũ bị hỏng
2. Cài các thư viện trong `requirements.txt` nếu còn thiếu
3. Khởi động server và mở trình duyệt tại <http://127.0.0.1:5000>

> Yêu cầu: đã cài [Python 3.12](https://www.python.org/downloads/) và tick *Add Python to PATH*.

### Cách 2: Chạy thủ công

```bash
# 1. Clone dự án (nên đặt ở đường dẫn ngắn, ví dụ C:\PhishGuard)
git clone <URL-repo-cua-ban>
cd <ten-thu-muc>

# 2. Tạo và kích hoạt môi trường ảo
python -m venv .venv
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

# 3. Cài thư viện
pip install -r requirements.txt

# 4. Chạy ứng dụng
python app.py
```

Mở trình duyệt tại <http://127.0.0.1:5000>.

> Nếu `pip` báo lỗi *No such file or directory* với đường dẫn rất dài, hãy chuyển dự án sang thư mục có đường dẫn ngắn hơn hoặc bật Windows Long Paths.

## 🔌 API

**`POST /api/analyze`**

```json
{ "url": "https://example.com" }
```

Phản hồi thành công gồm các trường chính:

| Trường | Ý nghĩa |
|---|---|
| `success` | Trạng thái xử lý |
| `prediction` | Nhãn hiển thị: `benign` hoặc `phish` |
| `benign_score`, `phish_score` | Điểm hiển thị của từng lớp (có thể đã bị giới hạn bởi whitelist) |
| `trusted_domain`, `matched_domain` | URL có thuộc tên miền tin cậy không, và khớp với tên miền nào |
| `model_prediction`, `model_benign_score`, `model_phish_score` | Kết quả **gốc** của mô hình, trước khi áp dụng whitelist |
| `features` | Giá trị 19 đặc trưng được trích xuất |
| `explanations` | Tối đa 10 đặc trưng xếp theo \|SHAP\| giảm dần (giải thích điểm gốc của mô hình) |
| `warning` | Cảnh báo về giới hạn của kết quả |

URL không hợp lệ (thiếu `http://`/`https://`, thiếu hostname, có khoảng trắng, chứa thông tin đăng nhập nhúng…) sẽ trả về `success: false` kèm thông báo lỗi.

## 🧠 Cách hoạt động

```
Người dùng nhập URL
        │
        ▼
 Kiểm tra URL hợp lệ  ──✗──► Trả thông báo lỗi
        │ ✓
        ▼
 Trích xuất 19 đặc trưng
        │
        ▼
 Random Forest  ──► nhãn + điểm benign / phish
        │
        ▼
 Lớp whitelist tên miền tin cậy ──► hạ điểm nếu khớp (có chốt an toàn)
        │
        ▼
 SHAP TreeExplainer ──► top 10 đặc trưng ảnh hưởng nhất
        │
        ▼
 Hiển thị trên Basic / Advanced Mode
```

### 19 đặc trưng URL

| Nhóm | Đặc trưng |
|---|---|
| Độ dài & cấu trúc | `url_length`, `hostname_length`, `path_length`, `path_depth`, `query_param_count` |
| Hostname | `dot_count`, `subdomain_count`, `hyphen_count`, `host_is_ip`, `has_punycode` |
| Ký tự & mã hóa | `digit_ratio`, `percent_encoded_count`, `has_at_symbol`, `has_double_slash_path`, `has_encoded_url`, `nested_url_count` |
| Giao thức & từ khóa | `uses_https`, `has_suspicious_keyword`, `suspicious_path_keyword` |

### Mô hình & kết quả

Mô hình là **Random Forest** (`n_estimators=200`) huấn luyện trên 2.000 mẫu cân bằng (1.000 `benign` / 1.000 `phish`) và đánh giá trên tập test độc lập 1.000 mẫu (500 / 500). Nguồn dữ liệu được tham chiếu trong script xây dựng dataset là **PhreshPhish** (Hugging Face).

**V4** (mô hình mặc định) — kết quả trên tập test gốc:

| Chỉ số (lớp `phish`) | Giá trị |
|---|---|
| Accuracy | 84,7% |
| Precision | 87,6% |
| Recall | 80,8% |
| F1-score | 84,1% |

|  | Dự đoán `benign` | Dự đoán `phish` |
|---|---|---|
| **Thực tế `benign`** | 443 (TN) | 57 (FP) |
| **Thực tế `phish`** | 96 (FN) | 404 (TP) |

**V5** (huấn luyện lại với dữ liệu tăng cường, xem mục dưới) — cùng script `src/train_model_v5.py`:

| Tập đánh giá | Mô hình | Accuracy | Recall (phish) | FP |
|---|---|---|---|---|
| Test gốc | V4 | 84,7% | 80,8% | 57 |
| Test gốc | V5 | 80,7% | 68,2% | 34 |
| Test tăng cường (nhiều biến thể URL) | V4 | 63,2% | 88,1% | 1.321 |
| Test tăng cường (nhiều biến thể URL) | V5 | 78,8% | 66,7% | 245 |

V5 ổn định hơn trước các biến thể URL (báo nhầm ít hơn nhiều) nhưng bỏ sót nhiều phishing hơn trên test gốc. Chi tiết xem trong [`reports/`](reports/).

> Đây là kết quả trên bộ test của dự án, không đảm bảo hiệu năng tương tự trên mọi URL ngoài thực tế.

## 🔁 Huấn luyện lại

**Huấn luyện V4:**

```bash
python src/build_dataset_v4.py   # Tạo lại dữ liệu đặc trưng (cần kết nối mạng)
python src/train_model_v4.py     # Huấn luyện và đánh giá
```

**Huấn luyện V5 (dữ liệu tăng cường):**

```bash
python src/train_model_v5.py     # Tạo models/random_forest_v5.joblib và reports/model_comparison_v5.csv
```

Để ứng dụng web dùng V5, mở `src/predict_url_v4.py` và đổi tên file mô hình trong `MODEL_PATH` từ `random_forest_v4.joblib` thành `random_forest_v5.joblib`.

### Vì sao có V5?

Trong dữ liệu huấn luyện V4, **không có URL benign nào chứa tham số truy vấn** (`?a=b&...`), và URL benign thường có path sâu hơn URL phishing. Mô hình vì thế học đường tắt "có query hoặc tên miền trần ⇒ phishing" và chấm điểm cao cho cả những URL hợp lệ như link video YouTube:

<p align="center">
  <img src="docs/images/basic-mode-v4-false-positive.png" alt="URL YouTube bị chấm 83% khi dùng V4" width="640"><br>
  <sub>Ví dụ False Positive với V4: link YouTube bị chấm 83% phishing.</sub>
</p>

V5 khắc phục bằng cách áp dụng **cùng một bộ biến thể** (tên miền trần, thêm/bỏ dấu `/`, thêm/bỏ query) cho cả hai lớp, để các đặc trưng này không còn tương quan với nhãn.

## ✅ Tên miền tin cậy (whitelist)

Danh sách nằm ở [`data/trusted_domains.txt`](data/trusted_domains.txt) (mỗi dòng một tên miền, có thể tự thêm/bớt). URL thuộc tên miền trong danh sách sẽ bị giới hạn điểm phishing hiển thị ở mức tối đa 5%. Điểm gốc của mô hình vẫn được trả về trong các trường `model_*` của API.

Để whitelist không bị lợi dụng, có ba chốt an toàn trong [`src/trusted_domains.py`](src/trusted_domains.py):

1. **Khớp theo ranh giới dấu chấm**: `youtube.com` khớp `www.youtube.com`, nhưng **không** khớp `youtube.com.evil.com` hay `evil-youtube.com`.
2. **Loại các host cho phép người dùng đăng nội dung** (`sites.google.com`, `docs.google.com`, `github.io`, `blogspot.com`…), dù tên miền mẹ nằm trong danh sách.
3. **Không áp dụng** khi URL có dấu hiệu redirect (chứa URL khác), ký tự `@`, địa chỉ IP hoặc punycode.

> Đây là quy tắc bổ sung ngoài mô hình, không phải điều mô hình tự học được. Phần giải thích SHAP vẫn mô tả điểm gốc của mô hình.

## 📁 Cấu trúc dự án

```
PhishGuard/
├── app.py                    # Điểm vào: Flask app + API /api/analyze
├── start_phishguard.bat      # Khởi động nhanh trên Windows
├── requirements.txt          # Danh sách thư viện
├── src/
│   ├── predict_url_v4.py     # Nạp mô hình, validate URL, trích xuất 19 đặc trưng
│   ├── web_backend.py        # Logic phân tích + whitelist + giải thích SHAP
│   ├── trusted_domains.py    # Lớp whitelist tên miền tin cậy
│   ├── build_dataset_v4.py   # Tạo dữ liệu đặc trưng
│   ├── train_model_v4.py     # Huấn luyện, chọn và đánh giá mô hình V4
│   ├── train_model_v5.py     # Huấn luyện V5 với dữ liệu tăng cường
│   └── ...                   # Các script V1–V3, phân tích lỗi, feature importance
├── models/                   # Mô hình đã huấn luyện (.joblib)
├── data/
│   ├── trusted_domains.txt   # Danh sách tên miền tin cậy
│   └── *_url_features*.csv   # Dữ liệu đặc trưng train / test
├── reports/                  # Báo cáo đánh giá, phân tích lỗi, độ quan trọng đặc trưng
├── docs/images/              # Ảnh minh họa dùng trong README
├── templates/index.html      # Giao diện web
└── static/                   # CSS, JavaScript, hình ảnh
```

## ⚠️ Hạn chế

- Chỉ phân tích **chuỗi URL**, không xét nội dung trang, chứng chỉ SSL hay độ tuổi tên miền.
- Dữ liệu huấn luyện nhỏ (2.000 mẫu) và có thiên lệch (xem mục *Vì sao có V5?*), nên độ chính xác trên tập test gốc có thể cao hơn hiệu năng thực tế.
- Các biến thể URL tương đương (thêm dấu `/` cuối, tham số truy vấn) vẫn có thể cho điểm khác nhau.
- Whitelist chỉ che các tên miền đã biết; không giúp phát hiện phishing đặt trên nền tảng cho phép đăng nội dung (ví dụ trang giả mạo trên `sites.google.com` vẫn có thể bị mô hình chấm thấp).
- Từ khóa như `login`, `verify`, `account` cũng xuất hiện ở website hợp pháp; HTTPS không đồng nghĩa với website đáng tin.

## 🗺️ Hướng phát triển

- Bổ sung URL benign thực tế (ví dụ từ danh sách Tranco top domain) và đặc trưng ở mức tên miền
- Phân tích sâu các trường hợp False Positive / False Negative
- Bổ sung đặc trưng ngoài URL (WHOIS, chứng chỉ, nội dung trang)
- Hiển thị trên giao diện khi whitelist được áp dụng

## 🙏 Ghi nhận

- Dữ liệu: [PhreshPhish](https://huggingface.co/datasets) trên Hugging Face
- Ý tưởng giao diện Basic Mode tham khảo từ [Speedtest.net](https://www.speedtest.net/)
- Thư viện: Flask, scikit-learn, pandas, joblib, SHAP

## 📄 Giấy phép

Chưa chỉ định giấy phép. Hãy thêm file `LICENSE` (ví dụ MIT) trước khi công khai nếu bạn muốn người khác được phép sử dụng lại mã nguồn.
