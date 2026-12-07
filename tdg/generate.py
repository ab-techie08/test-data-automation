"""Deterministic test-data generator with optional defect injection.

Usage:
  python -m tdg.generate --rows 1000 --seed 42 --out out/customers.csv
  python -m tdg.generate --rows 1000 --defect-rate 0.05 --out out/dirty.csv
"""
import argparse
import csv
import os
import random

from config.schema import COUNTRIES, FIRST_NAMES, LAST_NAMES, STATUSES


def make_row(rng, idx):
    first = rng.choice(FIRST_NAMES)
    last = rng.choice(LAST_NAMES)
    return {
        "customer_id": idx,
        "first_name": first,
        "last_name": last,
        "email": f"{first.lower()}.{last.lower()}{idx}@example.com",
        "status": rng.choice(STATUSES),
        "country": rng.choice(COUNTRIES),
        "age": rng.randint(18, 85),
        "signup_date": f"20{rng.randint(20, 25)}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}",
    }


def inject_defect(row, rng):
    kind = rng.choice(["null_email", "bad_email", "bad_status", "bad_age", "duplicate_id"])
    if kind == "null_email":
        row["email"] = ""
    elif kind == "bad_email":
        row["email"] = "not-an-email"
    elif kind == "bad_status":
        row["status"] = "pending"
    elif kind == "bad_age":
        row["age"] = rng.choice([-5, 150])
    elif kind == "duplicate_id":
        row["customer_id"] = max(1, row["customer_id"] - 1)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=int, default=100)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--defect-rate", type=float, default=0.0)
    ap.add_argument("--out", default="out/customers.csv")
    args = ap.parse_args()

    rng = random.Random(args.seed)
    rows = []
    for i in range(1, args.rows + 1):
        row = make_row(rng, i)
        if args.defect_rate > 0 and rng.random() < args.defect_rate:
            row = inject_defect(row, rng)
        rows.append(row)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {args.out} (seed={args.seed}, defect_rate={args.defect_rate})")


if __name__ == "__main__":
    main()
