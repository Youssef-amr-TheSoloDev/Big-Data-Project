"""Issue #8: make nested 100k/500k subsets from the full raw CSV.

A seeded random sample picks the row indexes. The 100k subset is the first
100,000 indexes of the shuffled sample, so it sits inside the 500k subset.
Rows are written back in their original order.
"""

import argparse
import csv
import random
from pathlib import Path

SEED = 42
ROWS_100K = 100_000
ROWS_500K = 500_000


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/raw/credit_card_transactions.csv")
    parser.add_argument("--output-dir", default="data/raw")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # First pass: read the header and count the data rows.
    with input_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        total_rows = sum(1 for _ in reader)
    if total_rows < ROWS_500K:
        raise SystemExit(f"Input has only {total_rows:,} rows, need {ROWS_500K:,}.")

    label_index = header.index("is_fraud")

    # Pick the indexes: shuffled sample of 500k, first 100k of it is the small subset.
    rng = random.Random(SEED)
    sampled = rng.sample(range(total_rows), ROWS_500K)
    rng.shuffle(sampled)
    in_500k = set(sampled)
    in_100k = set(sampled[:ROWS_100K])

    path_100k = output_dir / "credit_card_transactions_100k.csv"
    path_500k = output_dir / "credit_card_transactions_500k.csv"
    counts = {"100k": 0, "500k": 0}
    fraud_counts = {"100k": 0, "500k": 0}

    # Second pass: copy the picked rows to the two subset files.
    with input_path.open(newline="", encoding="utf-8") as fin, \
            path_100k.open("w", newline="", encoding="utf-8") as fout_100k, \
            path_500k.open("w", newline="", encoding="utf-8") as fout_500k:
        reader = csv.reader(fin)
        next(reader)  # skip the header, written back below
        writer_100k = csv.writer(fout_100k, lineterminator="\n")
        writer_500k = csv.writer(fout_500k, lineterminator="\n")
        writer_100k.writerow(header)
        writer_500k.writerow(header)

        for index, row in enumerate(reader):
            if index not in in_500k:
                continue
            is_fraud = row[label_index] == "1"
            writer_500k.writerow(row)
            counts["500k"] += 1
            fraud_counts["500k"] += is_fraud
            if index in in_100k:
                writer_100k.writerow(row)
                counts["100k"] += 1
                fraud_counts["100k"] += is_fraud

    for label, path in (("100k", path_100k), ("500k", path_500k)):
        rate = fraud_counts[label] / counts[label]
        print(f"{path}: rows={counts[label]:,} fraud={fraud_counts[label]:,} fraud_rate={rate:.4%}")


if __name__ == "__main__":
    main()
