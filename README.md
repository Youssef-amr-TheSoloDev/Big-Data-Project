# Big Data Analytics — Credit Card Fraud Detection

End-to-end big data pipeline with **Apache Spark** and **Apache Hadoop** for detecting fraudulent credit card transactions.

**Deadline:** Monday, 14 December 2026 at 11:59 PM

---

## Table of Contents

- [Big Data Analytics — Credit Card Fraud Detection](#big-data-analytics--credit-card-fraud-detection)
  - [Table of Contents](#table-of-contents)
  - [Overview](#overview)
  - [Tech Stack](#tech-stack)
  - [Quick Start](#quick-start)
  - [Pipeline](#pipeline)
  - [Team \& Contributors](#team--contributors)
  - [Folder Structure](#folder-structure)
  - [Deliverables](#deliverables)
  - [License](#license)
  - [License](#license-1)

---

## Overview

- **Dataset:** Credit Card Transactions Dataset (Kaggle) — 1,296,675 records, ~338 MB
- **Note:** The raw CSV file (~337.74 MB) is too large to commit to Git and is excluded via `.gitignore`. Download it from the Kaggle link in Issue #1 report (`docs/DATASET_METADATA.md`), then place it at `data/raw/credit_card_transactions.csv`.
- **Goal:** Detect fraudulent transactions using PySpark, Hadoop Streaming, and MLlib
- **Output:** Executed notebooks, logs, visualizations, and a 10–14 page PDF report

**Deadline:** Monday, 14 December 2026 at 11:59 PM

---

## Tech Stack

| Layer | Tool |
|-------|------|
| Language | Python 3.x |
| Processing | PySpark (DataFrames, RDDs, SQL, MLlib) |
| Storage | Hadoop HDFS |
| Batch Jobs | Hadoop Streaming (Python) |
| Notebooks | Jupyter |
| Visualization | Matplotlib, Seaborn, Plotly |

---

## Quick Start

```bash
git clone <repo-url>
cd Big-Data-Project
python -m venv venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

---

## Pipeline

1. **Stage data** — Put `credit_card_transactions.csv` in `data/raw/`
2. **Ingest to HDFS** — `bash hadoop/scripts/run_streaming_job.sh`
3. **Hadoop MapReduce** — `bash hadoop/scripts/start_local_hadoop.sh` → `run_streaming_job.sh`
4. **PySpark notebooks** — Run all cells in `notebooks/pyspark/`, ensure `spark.stop()` at the end
5. **Logs** — Saved to `logs/terminal/` and `logs/spark/`

---

## Team & Contributors

| # | GitHub Handle | Role | Contribution |
|---|---------------|------|--------------|
| 1 | [@Youssef-amr-TheSoloDev](https://github.com/Youssef-amr-TheSoloDev) | Project Manager / DevOps / Technical Writer | Project setup, README, dataset metadata (Issue #1), PR review & merge |
| 2 | [@Fadynaaim15](https://github.com/Fadynaaim15) | Data Engineer | Five Vs + HDFS infrastructure (Issue #2), PR #11 |
| 3 | [@Abdulluh11235](https://github.com/Abdulluh11235) | PySpark Developer | Data cleaning & preprocessing (Issue #3), PR #12 |
| 4 | [@ZeeeeCS](https://github.com/ZeeeeCS) | Data Analyst | EDA & statistical profiling (Issue #4), PR #13 |
| 5 | [@Abdallah-M-Rashad](https://github.com/Abdallah-M-Rashad) | Hadoop Developer | Hadoop Streaming MapReduce (Issue #6), PR #14 |
| 6 | [@fadymelad-12](https://github.com/fadymelad-12) | ML Engineer / Visualization | Data visualization & insights (Issue #5), PR #15 |
| 7 | [@mandoghazal](https://github.com/mandoghazal) | ML Engineer | PySpark & Pandas Baselines (Issue #7), PR #16 |
| 8 | [@ezz-eldin-emad](https://github.com/ezz-eldin-emad) | Performance Engineer | Performance & Scalability Testing (Issue #8), PR #17 |
| 9 | [@Adel-Maher](https://github.com/Adel-Maher) | ML Engineer | Advanced Analytics — MLlib Random Forest (Issue #9), PR #18 |
| 10 | [@TLMostafa1650](https://github.com/TLMostafa1650) | Report Writer | Final PDF report compilation |

**Team as a group:**  
`@Youssef-amr-TheSoloDev` `@Fadynaaim15` `@Abdulluh11235` `@ZeeeeCS` `@Abdallah-M-Rashad` `@fadymelad-12` `@mandoghazal` `@ezz-eldin-emad` `@Adel-Maher` `@TLMostafa1650`

---

## Folder Structure

```text
big-data-project/
├── data/
│   ├── raw/                 # Original dataset (credit_card_transactions.csv ≥ 500k records / 200 MB)
│   ├── processed/           # Cleaned & transformed data
│   │   ├── credit_card_transactions_cleaned.parquet
│   │   ├── issue_09_model/    # Trained MLlib PipelineModel + stages
│   │   └── issue_09_predictions.parquet  # Model predictions
│   └── external/            # Third-party reference data (optional)
├── hadoop/
│   ├── mapper/              # Hadoop Streaming mapper.py
│   ├── reducer/             # Hadoop Streaming reducer.py
│   ├── combiner/            # Hadoop Streaming combiner.py
│   └── scripts/             # Shell scripts (start_local_hadoop.sh, run_streaming_job.sh, stop_local_hadoop.sh)
├── notebooks/
│   ├── pyspark/             # 6 PySpark notebooks (01–06)
│   ├── hadoop_streaming/    # Notebooks orchestrating Hadoop jobs
│   └── outputs/             # Executed notebooks with preserved cell outputs
├── src/
│   ├── pyspark/             # Reusable PySpark Python modules
│   ├── utils/               # Helper functions (logging, HDFS utils, Spark session factory)
│   └── config/              # Configuration files
├── docs/
│   ├── report/              # Final 10–14 page PDF report
│   ├── diagrams/            # Architecture and pipeline diagrams
│   ├── INSIGHTS.md          # Analytical insights (Issue #5)
│   ├── DATASET_METADATA.md  # Dataset source, schema, and metadata (Issue #1)
│   ├── EDA_STATISTICAL_SUMMARY.md  # EDA statistical summary (Issue #4)
│   ├── PERFORMANCE_SCALABILITY.md  # Comparison table + written analysis (Issue #8)
│   ├── ISSUE_06_HADOOP_MAPREDUCE.md  # Output schema (Issue #6)
│   └── ISSUE_07_BASELINES.md  # Baseline methodology (Issue #7)
├── logs/
│   ├── terminal/            # Captured terminal execution logs
│   └── spark/               # Spark application logs
├── tests/                   # Unit and integration tests
├── scripts/                 # Automation scripts (make_performance_subsets.py, parse_hadoop_benchmark.py)
└── config/                  # Environment and cluster configuration
```

---

## Deliverables

- Executed Jupyter notebooks with preserved outputs
- Terminal & Spark execution logs
- `requirements.txt` at repository root
- Final PDF report (10–14 pages) in `docs/report/`
- Single compressed `.zip` with all reproducible artifacts

Every Spark session must end with `spark.stop()`.

---

## License

MIT License. Prepared by the Big Data Analytics Project Team — December 14, 2026.

- Executed Jupyter notebooks with preserved outputs
- Terminal & Spark execution logs
- `requirements.txt` at repository root
- Final PDF report (10–14 pages) in `docs/report/`
- Single compressed `.zip` with all reproducible artifacts

Every Spark session must end with `spark.stop()`.

---

## License

MIT License. Prepared by the Big Data Analytics Project Team — December 14, 2026.
