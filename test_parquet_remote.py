
import fsspec
import pyarrow.parquet as pq
from collections import Counter

# Tep danh cho kiem tra mo hinh
url = (
    "https://huggingface.co/datasets/"
    "phreshphish/phreshphish/resolve/main/"
    "data/test-000.parquet"
)

# Mo tep tu xa
with fsspec.open(
    url,
    "rb",
    block_size=1024 * 1024
) as f:
    parquet_file = pq.ParquetFile(f)

    print("Tong so mau:", parquet_file.metadata.num_rows)
    print("So cot:", len(parquet_file.schema.names))

    # Chi doc URL va nhan
    table = parquet_file.read_row_group(
        0,
        columns=["url", "label"]
    )

    urls = [x.as_py() for x in table["url"]]
    labels = [x.as_py() for x in table["label"]]

# Thong ke nhan
counts = Counter(labels)

print("\nPhan bo nhan:")
for label, count in counts.items():
    print(f"{label}: {count}")

print("\nSo URL duy nhat:", len(set(urls)))
print("So URL bi lap:", len(urls) - len(set(urls)))
