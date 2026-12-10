"""
Issue #1 — Problem Formulation & Dataset Acquisition
Dataset readability verification script for the Credit Card Transactions dataset.
Problem: Financial Fraud Detection in Transactions
Source: https://www.kaggle.com/datasets/priyamchoksi/credit-card-transactions-dataset

Uses only the Python standard library (csv module) so it runs without pandas/PySpark.
"""
import csv
import os
from datetime import datetime, timezone

PATH = "data/raw/credit_card_transactions.csv"


def main():
    size_bytes = os.path.getsize(PATH)
    size_mb = size_bytes / (1024 * 1024)

    print("=" * 70)
    print("ISSUE #1 — DATASET READABILITY VERIFICATION")
    print("Problem: Financial Fraud Detection in Transactions")
    print("=" * 70)
    print(f"File: {PATH}")
    print(f"Inspection run at (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"File size: {size_bytes:,} bytes (~{size_mb:.2f} MB)")
    print()

    with open(PATH, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        print("SCHEMA (columns):")
        for i, col in enumerate(header, 1):
            print(f"  {i:2d}. {col}")
        print(f"\nTotal columns: {len(header)}")
        print()

        print("FIRST 3 DATA ROWS (truncated to 60 chars per field):")
        for idx, row in zip(range(3), reader):
            truncated = [(c[:60] + "..." if len(c) > 60 else c) for c in row]
            print(f"  Row {idx}: {truncated}")
        print()

        # Count remaining data rows
        remaining = sum(1 for _ in reader)
    row_count = 3 + remaining  # 3 rows already read + remaining
    print(f"Data records (rows excluding header): {row_count:,}")
    print(f"Meets >= 500,000 records: {row_count >= 500000}")
    print(f"Meets >= 200 MB: {size_mb >= 200}")
    print()

    # Fraud label distribution on a 100k-row sample (is_fraud is last column)
    fraud_counts = {}
    sampled = 0
    with open(PATH, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if sampled >= 100000:
                break
            val = row.get("is_fraud", "")
            fraud_counts[val] = fraud_counts.get(val, 0) + 1
            sampled += 1
    print(f"is_fraud value counts (first {sampled:,} rows):")
    for k in sorted(fraud_counts):
        print(f"  {k}: {fraud_counts[k]:,}")
    print()
    print("READABILITY CHECK: PASSED — CSV readable, schema intact.")


if __name__ == "__main__":
    main()
