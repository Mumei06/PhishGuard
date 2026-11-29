from datasets import load_dataset
from collections import Counter

# Doc dataset theo luong, khong tai toan bo
ds = load_dataset(
    "phreshphish/phreshphish",
    split="train",
    streaming=True
)

# Lay thu 10 mau dau tien
labels = Counter()
html_sizes = []
missing_html = 0
sample_count = 0

for item in ds.take(10):
    sample_count += 1

    # Dem nhan
    labels[str(item.get("label"))] += 1

    # Kiem tra kich thuoc HTML
    html = item.get("html") or ""
    html_sizes.append(len(html))

    # Dem HTML bi thieu
    if not html:
        missing_html += 1

print("Sample count:", sample_count)
print("Labels:", dict(labels))
print("HTML sizes:", html_sizes)
print("Missing HTML:", missing_html)