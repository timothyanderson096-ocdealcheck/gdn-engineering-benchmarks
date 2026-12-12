"""Regenerate the public RGB fixtures and check the exact top-100 results."""

import argparse
import csv
import hashlib
import json
import struct
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.datasets import load_sample_image


ROWS = 273_280
TOP = 100
SEED = 20_101_020_261_210


def fixtures():
    """Make the two decoded photographs and three synthetic inputs in order."""
    for label in ("china", "flower"):
        image = load_sample_image(label + ".jpg")
        yield label, image.reshape(ROWS, 3).copy(order="C")

    stream = np.random.Generator(np.random.PCG64(SEED))
    for label, alphabet_size in (("random", 256), ("ties", 4)):
        yield label, stream.integers(alphabet_size, size=(ROWS, 3), dtype=np.uint8)
    yield "all_equal", np.full((ROWS, 3), 127, dtype=np.uint8)


def reference_rows(pixels):
    """Score every row with Python scalars and sort all positions stably."""
    scores = []
    for red, green, blue in pixels.tolist():
        red_green = red * 0.2126 + green * 0.7152
        scores.append(red_green + blue * 0.0722)

    order = sorted(range(len(scores)), key=scores.__getitem__, reverse=True)
    selected = [
        (i, scores[i], *pixels[i].tolist()) for i in order[:TOP]
    ]
    score_sum = pd.Series([row[1] for row in selected], dtype="float64").sum()
    return selected, float(score_sum)


def fingerprints(pixels, rows, total):
    """Use a fixed-width, little-endian encoding with no alignment padding."""
    table = b"".join(struct.pack("<qdBBB", *row) for row in rows)
    return {
        "input_sha256": hashlib.sha256(pixels.tobytes(order="C")).hexdigest(),
        "table_sha256": hashlib.sha256(table).hexdigest(),
        "score_sum_hex": total.hex(),
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--rows", action="store_true", help="Emit verified rows as CSV")
    args = cli.parse_args()
    reference = Path(__file__).with_name("expected.json")
    expected = json.loads(reference.read_text(encoding="utf-8"))
    verified = {}
    for name, pixels in fixtures():
        rows, total = reference_rows(pixels)
        actual = fingerprints(pixels, rows, total)
        for key, value in actual.items():
            if value != expected.get(name, {}).get(key):
                raise SystemExit(f"FAIL {name} {key} measured {value}")
        verified[name] = rows
    if set(verified) != set(expected):
        raise SystemExit("FAIL unexpected fixture names in expected.json")

    if args.rows:
        output = csv.writer(sys.stdout, lineterminator="\n")
        output.writerow(["workload", "rank", "index", "score_hex", "red", "green", "blue"])
        for name, rows in verified.items():
            for rank, (i, score, red, green, blue) in enumerate(rows, start=1):
                output.writerow([name, rank, i, score.hex(), red, green, blue])
    else:
        for name, rows in verified.items():
            print(f"PASS {name} input, {len(rows)} ordered rows, score sum")


if __name__ == "__main__":
    main()
