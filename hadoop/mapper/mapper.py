#!/usr/bin/env python3
"""Emit transaction-count and amount totals by category and fraud label."""

import csv
import sys
from decimal import Decimal, InvalidOperation


ZERO = Decimal("0")


def emit(category: str, fraud: int, amount: Decimal) -> None:
    # legit_count, fraud_count, legit_amount, fraud_amount
    counts = [0, 0]
    amounts = [ZERO, ZERO]
    counts[fraud] = 1
    amounts[fraud] = amount
    value = f"{counts[0]}\t{counts[1]}\t{amounts[0]}\t{amounts[1]}"
    print(f"ALL\t{value}")
    print(f"CATEGORY:{category}\t{value}")


def main() -> None:
    reader = csv.reader(sys.stdin)
    for row_number, row in enumerate(reader, start=1):
        if not row:
            continue
        if len(row) > 22 and row[22].strip().lower() == "is_fraud":
            continue
        try:
            if len(row) < 24:
                raise ValueError(f"expected 24 columns, found {len(row)}")
            fraud = int(row[22].strip())
            if fraud not in (0, 1):
                raise ValueError("is_fraud must be 0 or 1")
            amount = Decimal(row[5].strip())
            if not amount.is_finite():
                raise ValueError("amt must be finite")
            category = row[4].strip() or "(unknown)"
            emit(category, fraud, amount)
        except (ValueError, InvalidOperation, IndexError) as error:
            print(f"Skipping malformed CSV row {row_number}: {error}", file=sys.stderr)


if __name__ == "__main__":
    main()
