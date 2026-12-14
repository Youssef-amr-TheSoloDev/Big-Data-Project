"""Issue #7: compare DataFrame, RDD, and Pandas category fraud metrics."""

import logging
import os
import time
from pathlib import Path

import pandas as pd
from pyspark.sql import SparkSession, functions as F


ROOT = Path.cwd()
RAW_PATH = Path(os.environ.get("RAW_DATA_PATH", ROOT / "data/raw/credit_card_transactions.csv"))
LOG_PATH = ROOT / "logs/spark/issue_07_baseline_implementations.log"
SUMMARY_PATH = ROOT / "docs/ISSUE_07_BASELINE_RESULTS.md"
MINIMUM_ROWS = 500_000
SAMPLE_ROWS = int(os.environ.get("BASELINE_SAMPLE_ROWS", "100000"))
RANDOM_SEED = 20261214


def run_baselines():
    if not RAW_PATH.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_PATH}. See docs/DATASET_METADATA.md for acquisition instructions."
        )
    if SAMPLE_ROWS <= 0:
        raise ValueError("BASELINE_SAMPLE_ROWS must be a positive integer")

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("issue_07_baselines")
    logger.setLevel(logging.INFO)
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    file_handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    logger.addHandler(logging.StreamHandler())

    spark = (
        SparkSession.builder.appName("Issue07-Baseline-Implementations")
        .master(os.environ.get("SPARK_MASTER", "local[*]"))
        .getOrCreate()
    )
    sample_df = None
    try:
        logger.info("Reading source=%s", RAW_PATH)
        source_df = (
            spark.read.option("header", True)
            .option("inferSchema", False)
            .option("encoding", "UTF-8")
            .csv(str(RAW_PATH))
        )
        required = {"category", "amt", "is_fraud"}
        missing = required.difference(source_df.columns)
        if missing:
            raise ValueError("Input CSV is missing required columns: " + ", ".join(sorted(missing)))

        valid_df = (
            source_df.select(
                F.trim(F.col("category")).alias("category"),
                F.col("amt").cast("double").alias("amount"),
                F.col("is_fraud").cast("integer").alias("is_fraud"),
            )
            .filter(
                F.col("category").isNotNull()
                & (F.col("category") != "")
                & F.col("amount").isNotNull()
                & F.col("is_fraud").isin(0, 1)
            )
        )
        source_count = valid_df.count()
        if source_count < MINIMUM_ROWS:
            raise ValueError(f"Dataset has {source_count:,} valid rows; at least {MINIMUM_ROWS:,} are required.")
        if SAMPLE_ROWS > source_count:
            raise ValueError(f"Requested sample ({SAMPLE_ROWS:,}) exceeds valid rows ({source_count:,}).")

        # Sample fraction is doubled to make filling the fixed-size sample highly likely.
        sample_fraction = min(1.0, 2.0 * SAMPLE_ROWS / source_count)
        sample_df = valid_df.sample(False, sample_fraction, RANDOM_SEED).limit(SAMPLE_ROWS).cache()
        sample_count = sample_df.count()
        if sample_count != SAMPLE_ROWS:
            raise RuntimeError(f"Could only draw {sample_count:,} rows; requested {SAMPLE_ROWS:,}.")
        logger.info("Valid source rows=%s; sample rows=%s; seed=%s", source_count, sample_count, RANDOM_SEED)

        # DataFrame aggregation: category metrics plus a dataset-wide ALL row.
        started = time.perf_counter()
        category_df = sample_df.groupBy("category").agg(
            F.count(F.lit(1)).alias("transaction_count"),
            F.sum("is_fraud").cast("long").alias("fraud_count"),
            F.sum("amount").alias("total_amount"),
        )
        all_df = sample_df.agg(
            F.count(F.lit(1)).alias("transaction_count"),
            F.sum("is_fraud").cast("long").alias("fraud_count"),
            F.sum("amount").alias("total_amount"),
        ).withColumn("category", F.lit("ALL"))
        dataframe_rows = (
            category_df.unionByName(all_df)
            .withColumn("fraud_rate", F.col("fraud_count") / F.col("transaction_count"))
            .select("category", "transaction_count", "fraud_count", "fraud_rate", "total_amount")
            .collect()
        )
        dataframe_seconds = time.perf_counter() - started
        dataframe_result = {row["category"]: row.asDict() for row in dataframe_rows}

        # RDD transformations and action: map/flatMap, reduceByKey, collect.
        def to_partial_metrics(row):
            value = (1, int(row["is_fraud"]), float(row["amount"]))
            return [(row["category"], value), ("ALL", value)]

        def add_metrics(left, right):
            return left[0] + right[0], left[1] + right[1], left[2] + right[2]

        started = time.perf_counter()
        rdd_rows = (
            sample_df.rdd.flatMap(to_partial_metrics)
            .reduceByKey(add_metrics)
            .map(lambda item: (item[0], item[1][0], item[1][1], item[1][1] / item[1][0], item[1][2]))
            .collect()
        )
        rdd_seconds = time.perf_counter() - started
        rdd_result = {
            row[0]: {
                "category": row[0], "transaction_count": row[1], "fraud_count": row[2],
                "fraud_rate": row[3], "total_amount": row[4],
            }
            for row in rdd_rows
        }

        # Convert exactly the same sample; report transfer time outside Pandas compute time.
        started = time.perf_counter()
        pandas_sample = sample_df.toPandas()
        pandas_conversion_seconds = time.perf_counter() - started

        started = time.perf_counter()
        pandas_category = pandas_sample.groupby("category", as_index=False).agg(
            transaction_count=("is_fraud", "size"),
            fraud_count=("is_fraud", "sum"),
            total_amount=("amount", "sum"),
        )
        pandas_all = pd.DataFrame([{
            "category": "ALL",
            "transaction_count": int(len(pandas_sample)),
            "fraud_count": int(pandas_sample["is_fraud"].sum()),
            "total_amount": float(pandas_sample["amount"].sum()),
        }])
        pandas_result_df = pd.concat([pandas_category, pandas_all], ignore_index=True)
        pandas_result_df["fraud_rate"] = pandas_result_df["fraud_count"] / pandas_result_df["transaction_count"]
        pandas_result = {row["category"]: row for row in pandas_result_df.to_dict(orient="records")}
        pandas_seconds = time.perf_counter() - started

        assert dataframe_result.keys() == rdd_result.keys() == pandas_result.keys(), "Category keys differ"
        for category, expected in dataframe_result.items():
            for other in (rdd_result[category], pandas_result[category]):
                assert int(expected["transaction_count"]) == int(other["transaction_count"]), category
                assert int(expected["fraud_count"]) == int(other["fraud_count"]), category
                assert abs(float(expected["fraud_rate"]) - float(other["fraud_rate"])) <= 1e-12, category
                assert abs(float(expected["total_amount"]) - float(other["total_amount"])) <= 1e-4, category

        results = pd.DataFrame([dataframe_result[key] for key in sorted(dataframe_result)])
        results["dataframe_seconds"] = dataframe_seconds
        results["rdd_seconds"] = rdd_seconds
        results["pandas_seconds"] = pandas_seconds
        results["pandas_conversion_seconds"] = pandas_conversion_seconds
        print(results.round(6).to_string(index=False))

        lines = [
            "# Issue #7 — Baseline Results", "",
            f"- Valid dataset rows: {source_count:,}",
            f"- Comparison sample rows: {sample_count:,} (random seed {RANDOM_SEED})",
            "- Correctness: DataFrame, RDD, and Pandas results match for every category (counts exact; floating point values within tolerance).",
            f"- DataFrame aggregation: {dataframe_seconds:.6f} seconds",
            f"- RDD aggregation: {rdd_seconds:.6f} seconds",
            f"- Pandas aggregation: {pandas_seconds:.6f} seconds",
            f"- Spark sample-to-Pandas conversion (reported separately): {pandas_conversion_seconds:.6f} seconds", "",
            "## Category results", "",
            "| Category | Transactions | Fraud | Fraud rate | Total amount |",
            "|---|---:|---:|---:|---:|",
        ]
        for row in results.itertuples(index=False):
            lines.append(
                f"| {row.category} | {int(row.transaction_count):,} | {int(row.fraud_count):,} "
                f"| {row.fraud_rate:.6%} | {row.total_amount:,.2f} |"
            )
        SUMMARY_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
        logger.info(
            "Results match across APIs; dataframe=%.6fs rdd=%.6fs pandas=%.6fs pandas_conversion=%.6fs",
            dataframe_seconds, rdd_seconds, pandas_seconds, pandas_conversion_seconds,
        )
        print(f"Valid dataset rows: {source_count:,}")
        print(f"Compared {sample_count:,} sampled rows; all three implementations match.")
        print(
            f"DataFrame: {dataframe_seconds:.6f}s | RDD: {rdd_seconds:.6f}s "
            f"| Pandas aggregation: {pandas_seconds:.6f}s"
        )
        print(f"Pandas conversion (separate): {pandas_conversion_seconds:.6f}s")
        print(f"Wrote {SUMMARY_PATH} and {LOG_PATH}")
    finally:
        if sample_df is not None:
            sample_df.unpersist()
        spark.stop()
        logger.info("Spark session stopped")
        print("Spark session stopped.")


run_baselines()
