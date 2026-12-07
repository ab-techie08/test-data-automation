# Test Data Automation (Python)

Generates realistic, repeatable test data for ETL testing — replacing the
manual effort of hand-crafting test files. Built to demonstrate the kind of
test-data automation that cut manual test-data effort by ~90% on production
ETL programmes.

## What it does
- Generates customer/order-style records from a simple schema config
- Deterministic output: the same seed produces the same data, every time,
  so test results are reproducible
- Deliberate defect injection (nulls, duplicates, bad formats) at a
  configurable rate, to test data-quality and reject handling
- Volume control: generate 100 or 1,000,000 rows from the same config

## Run it
```bash
pip install -r requirements.txt
python -m tdg.generate --rows 1000 --seed 42 --out out/customers.csv
python -m tdg.generate --rows 1000 --seed 42 --defect-rate 0.05 --out out/customers_dirty.csv
```

## Layout
- `tdg/generate.py` — generator CLI
- `config/schema.py` — field definitions (types, ranges, value lists)

## Why it matters
ETL testing fails when test data is an afterthought. Automating generation
— including the bad data — means every pipeline change can be regression
tested on demand, with defects that mirror real production issues.
