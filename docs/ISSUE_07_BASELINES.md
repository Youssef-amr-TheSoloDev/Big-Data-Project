# Issue #7 — PySpark and Pandas Baselines

The notebook `notebooks/pyspark/04_baseline_implementations.ipynb` compares
category-level transaction counts, fraud counts, fraud rates, and transaction
amount totals using DataFrames, RDDs, and a Pandas single-node baseline.

## Method

- The raw source must contain at least 500,000 valid records with `category`,
  `amt`, and `is_fraud` fields.
- A seeded random sample (100,000 rows by default) is materialized once and
  reused by each API. This keeps the Pandas run practical and makes the results
  directly comparable.
- Each approach computes metrics by category and for the entire sample. Counts
  must match exactly; fraud rates and amount totals are checked within a small
  floating point tolerance.
- Per-API times include each aggregation action and result collection.
  Source-reading, sampling, and Spark-to-Pandas transfer times are excluded from
  those timings; transfer time is reported separately.
- The result table is printed and written to
  `docs/ISSUE_07_BASELINE_RESULTS.md`. The run log is written to
  `logs/spark/issue_07_baseline_implementations.log`.

## Run

Acquire the CSV as described in `DATASET_METADATA.md`, install the packages in
`requirements.txt`, then run the notebook from the repository root using the
project Spark environment. Optional environment variables are `RAW_DATA_PATH`,
`SPARK_MASTER`, and `BASELINE_SAMPLE_ROWS`.

The raw CSV is excluded from Git. The comparison notebook and implementation
are committed, but the executed outputs and timing log must be generated in an
environment with both the dataset and PySpark available.
