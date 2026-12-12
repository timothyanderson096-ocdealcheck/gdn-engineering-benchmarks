# Reproduce the five RGB workloads and check the top 100

The public reference uses Python scalar arithmetic and a stable full sort. It verifies the input bytes, ordered table and score sum for each workload. You can use the same files to check another implementation. Performance measurements for the private implementation require a separate run.

## Run the check

From this directory, use a clean Python 3.12 environment. The original check used CPython 3.12.16 on Linux x86-64.

```sh
python -m pip install numpy==2.3.5 pandas==2.2.3 scikit-learn==1.8.0 Pillow==13.0.0
python reference.py
python reference.py --rows > top100.csv
```

Expect five PASS lines. The optional CSV contains all 500 selected rows, including the original zero-based position and exact hexadecimal score. A mismatch exits with an error. If a photograph's input digest differs, check the JPEG decoder before comparing the results. The recorded run used libjpeg-turbo 3.2.0 through Pillow.

## What the script checks

Each input has 273,280 rows of three unsigned bytes in red, green, blue order. Flatten scikit-learn’s sample images `china.jpg` and `flower.jpg` in row-major order. For the next two inputs, seed a NumPy PCG64 generator once with 20101020261210. Draw the full random array from 0–255 and then the ties array from 0–3, inclusive, directly as uint8. The final input has every byte set to 127.

Score every row as `(0.2126 × R + 0.7152 × G) + 0.0722 × B` with binary64 arithmetic, rounding each product and addition separately. Select the 100 highest scores in descending order. Keep the earlier position first when scores tie. The all-equal fixture should return positions 0 through 99. Sum the selected scores in that order with pandas Series.sum on float64 values.

For each workload, [expected.json](expected.json) contains three fields.

| Field | Encoding |
| --- | --- |
| `input_sha256` | SHA-256 of the contiguous RGB bytes |
| `table_sha256` | SHA-256 of 100 concatenated records in ranked order. Each record is 19 bytes with a little-endian signed int64 position, little-endian binary64 score and three unsigned RGB bytes. Python struct format is `<qdBBB`. |
| `score_sum_hex` | The final binary64 sum formatted with Python float.hex() |

OC Labs compared both native and portable V20.10-C2 outputs with this reference on all five workloads. All ten comparisons matched, including the ordered rows and exact sum. The checks also confirmed unchanged input bytes. This is an internal correctness check. The script uses public inputs and runs without GDN.
