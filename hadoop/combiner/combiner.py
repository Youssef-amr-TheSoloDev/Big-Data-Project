#!/usr/bin/env python3
"""Locally sum mapper values before the shuffle phase."""

import sys
from decimal import Decimal, InvalidOperation


def main() -> None:
    current_key = None
    legit_count = fraud_count = 0
    legit_amount = fraud_amount = Decimal("0")

    def flush() -> None:
        if current_key is not None:
            print(
                f"{current_key}\t{legit_count}\t{fraud_count}\t"
                f"{legit_amount}\t{fraud_amount}"
            )

    for line_number, line in enumerate(sys.stdin, start=1):
        fields = line.rstrip("\n").split("\t")
        try:
            if len(fields) != 5:
                raise ValueError("expected key and four values")
            key = fields[0]
            values = (int(fields[1]), int(fields[2]), Decimal(fields[3]), Decimal(fields[4]))
            if current_key is not None and key != current_key:
                flush()
                legit_count = fraud_count = 0
                legit_amount = fraud_amount = Decimal("0")
            current_key = key
            legit_count += values[0]
            fraud_count += values[1]
            legit_amount += values[2]
            fraud_amount += values[3]
        except (ValueError, InvalidOperation) as error:
            print(f"Skipping malformed intermediate row {line_number}: {error}", file=sys.stderr)
    flush()


if __name__ == "__main__":
    main()
