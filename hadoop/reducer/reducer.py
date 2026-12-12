#!/usr/bin/env python3
"""Write fraud rate and transaction-amount summaries per category."""

import sys
from decimal import Decimal, InvalidOperation


def main() -> None:
    current_key = None
    legit_count = fraud_count = 0
    legit_amount = fraud_amount = Decimal("0")

    def flush() -> None:
        if current_key is None:
            return
        total_count = legit_count + fraud_count
        fraud_rate = (Decimal(fraud_count) * 100 / total_count) if total_count else Decimal("0")
        total_amount = legit_amount + fraud_amount
        print(
            f"{current_key}\t{total_count}\t{fraud_count}\t{fraud_rate:.4f}\t"
            f"{total_amount:.2f}\t{fraud_amount:.2f}"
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
