# 🏦 Big Data Analytics Final Project

**Financial Fraud Detection in Credit Card Transactions**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Apache Spark 3.x](https://img.shields.io/badge/Spark-3.x-E25A1C?logo=apachespark)](https://spark.apache.org/)
[![Apache Hadoop 3.x](https://img.shields.io/badge/Hadoop-3.x-6b2c92?logo=apachehadoop)](https://hadoop.apache.org/)
[![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)](https://jupyter.org/)

**Deadline:** Monday, 14th of December 2026 at 11:59 PM  
**Team Size:** 7–10 students  
**Tech Stack:** Python, PySpark (DataFrames, RDDs, SQL, MLlib), Hadoop (HDFS, Hadoop Streaming)

---

## Table of Contents

- [🏦 Big Data Analytics Final Project](#-big-data-analytics-final-project)
  - [Table of Contents](#table-of-contents)
  - [1. Project Title \& Description](#1-project-title--description)
  - [2. Real-World Problem](#2-real-world-problem)
  - [3. Tech Stack \& Tools](#3-tech-stack--tools)
  - [4. Prerequisites \& Setup](#4-prerequisites--setup)
    - [Running Notebooks with the `spark-env` Toolbox](#running-notebooks-with-the-spark-env-toolbox)
  - [5. How to Run the Pipeline](#5-how-to-run-the-pipeline)
  - [6. Team \& Contributors](#6-team--contributors)
  - [7. Submission Constraints \& Deliverables](#7-submission-constraints--deliverables)
  - [8. Repository Structure](#8-repository-structure)
  - [9. License \& Acknowledgments](#9-license--acknowledgments)

---

## 1. Project Title & Description

**Title:** Financial Fraud Detection in Credit Card Transactions

**Description:** End-to-end big data analytics pipeline using Apache Hadoop and Apache Spark for financial fraud detection in credit card transactions. Ingests the Credit Card Transactions Dataset (≥ 500,000 records or ≥ 200 MB) into HDFS, preprocesses with PySpark, profiles with Spark SQL, runs Hadoop MapReduce (Python Streaming), builds advanced analytics (MLlib or Structured Streaming) to detect fraudulent transactions, and compiles a 10–14 page PDF report. All work is reproducible with preserved Jupyter outputs, terminal logs, `requirements.txt`, and clean `spark.stop()` calls.

---

## 2. Real-World Problem

**Financial Fraud Detection in Transactions**

> Detect fraudulent credit card transactions by examining patterns in transaction amounts, locations (latitude/longitude), merchant categories, and cardholder profiles. The Credit Card Transactions Dataset provides detailed transaction records with an `is_fraud` label, enabling supervised fraud detection, anomaly detection, customer segmentation, transaction classification, geospatial analysis, predictive modeling, and behavioral analysis.

**Dataset:** Credit Card Transactions Dataset (Kaggle) — 1,296,675 records, ~337.74 MB, 24 columns, stored in `data/raw/credit_card_transactions.csv`. Full metadata in `docs/DATASET_METADATA.md`.

**Source:** https://www.kaggle.com/datasets/priyamchoksi/credit-card-transactions-dataset

---

## 3. Tech Stack & Tools

| Category | Technology | Purpose |
|----------|-----------|---------|
| Language | Python 3.x | Primary development |
| Processing | Apache Spark (PySpark) | DataFrames, RDDs, SQL, MLlib, Structured Streaming |
| Storage | Apache Hadoop HDFS | Distributed storage (≥ 500k records / 200 MB) |
| Batch | Hadoop Streaming (Python) | Mapper, Reducer, Combiner |
| Notebooks | Jupyter Notebook | Analysis with preserved outputs |
| Visualization | Matplotlib, Seaborn, Plotly | EDA charts |
| Version Control | Git + GitHub | Source code and issue tracking |

---

## 4. Prerequisites & Setup

- Python 3.8+, Java 8 or 11
- Apache Hadoop 3.x (HDFS + YARN)
- Apache Spark 3.x (PySpark)
- Git

```bash
# Clone repo
git clone <repo-url>
cd <repo>

# Python environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux
pip install --upgrade pip
pip install -r requirements.txt

# Hadoop
hdfs namenode -format        # first time only
start-dfs.sh
start-yarn.sh
hdfs dfsadmin -report

# Spark
export SPARK_HOME=/path/to/spark
export HADOOP_HOME=/path/to/hadoop
export PATH=$SPARK_HOME/bin:$HADOOP_HOME/bin:$PATH
pyspark --version
```

---

### Running Notebooks with the `spark-env` Toolbox

On this Fedora workstation, `spark-env` already contains Spark. This avoids building PySpark’s large wheel in the regular Python environment. One-time setup (the project notebook environment is kept under `~/.cache`):

```bash
flatpak-spawn --host toolbox run -c spark-env python3 -m venv ~/.cache/spark-notebook-venv
flatpak-spawn --host toolbox run -c spark-env ~/.cache/spark-notebook-venv/bin/pip install notebook ipykernel
flatpak-spawn --host cp -aL /usr/lib/jvm/java-25-openjdk ~/.cache/spark-java-runtime
```

Then launch Jupyter from the project root:

```bash
./scripts/run_spark_env_notebook.sh
```

Open the local URL printed by Jupyter, open `notebooks/pyspark/02_eda_statistical_profiling.ipynb`, and select the `Python 3 (ipykernel)` kernel if prompted. The launcher supplies Spark’s bundled PySpark libraries and Java to that kernel. Stop Jupyter with Ctrl+C when finished.

## 5. How to Run the Pipeline

**Step 1 — Stage data:** Place dataset (≥ 500k records / 200 MB) in `data/raw/`.

**Step 2 — Ingest to HDFS:**
```bash
hdfs dfs -mkdir -p /user/<username>/bigdata-project/raw
hdfs dfs -put data/raw/<file.csv> /user/<username>/bigdata-project/raw/
```

Alternatively, `hadoop/scripts/run_streaming_job.sh` uploads
`data/raw/credit_card_transactions.csv` to HDFS automatically if it is not there.

**Step 3 — Hadoop MapReduce (Python Streaming):**
```bash
source config/hadoop_env.sh
bash hadoop/scripts/start_local_hadoop.sh
bash hadoop/scripts/run_streaming_job.sh
```

The `start_local_hadoop.sh` script starts a project-local, single-machine
HDFS/YARN setup and formats its new NameNode directory only if it has not been
initialized before. Use `bash hadoop/scripts/stop_local_hadoop.sh` when finished.

The streaming scripts need Python 3. If `python3` is not on `PATH`, point
`PYTHON_BIN` at a Python 3 interpreter before running the job.

The MapReduce job reports transaction and fraud counts and amount totals for
each category and for the whole dataset. It saves the retrieved TSV under
`data/processed/` and captures the terminal output in
`logs/terminal/hadoop_streaming_job.txt`. See `docs/ISSUE_06_HADOOP_MAPREDUCE.md`
for the output schema and path overrides.

**Step 4 — PySpark notebooks:** Open notebooks in `notebooks/pyspark/`, run all cells, ensure each ends with `spark.stop()`, and save with outputs preserved. For Issue #3, run `notebooks/pyspark/01_data_cleaning_preprocessing.ipynb`; it reads `data/raw/credit_card_transactions.csv` when present, otherwise uses `HDFS_RAW_DATA_PATH` (default `/user/fady_naaim/bigdata-project/raw/credit_card_transactions.csv` on the configured HDFS). Set `RAW_DATA_PATH`, `SPARK_MASTER`, or `OUTPUT_PATH` to override those defaults. The cleaned Parquet output is written to `data/processed/credit_card_transactions_cleaned.parquet`, and the Spark run log is written to `logs/spark/issue_03_data_cleaning.log`. After cleaning, run `notebooks/pyspark/02_eda_statistical_profiling.ipynb`; it profiles the cleaned Parquet data with five Spark SQL questions, numeric descriptive statistics, and categorical frequency tables. It writes the statistical summary to `docs/EDA_STATISTICAL_SUMMARY.md` and the execution log to `logs/spark/issue_04_eda.log`. Set `CLEANED_DATA_PATH` or `SPARK_MASTER` to override its defaults. For Issue #8 (performance/scalability), run `notebooks/pyspark/05_performance_scalability.ipynb` and `scripts/run_hadoop_benchmark.sh`; see `docs/PERFORMANCE_SCALABILITY.md` for method, results, and reproduction steps.

**Step 5 — Logs:** Save terminal and Spark execution logs to `logs/terminal/` and `logs/spark/`.

---

## 6. Team & Contributors

The Big Data Analytics Project Team is a group of students collaborating on the end-to-end fraud detection pipeline. Every member below contributed via a merged pull request and a closed GitHub issue.

| # | GitHub Handle | Role | Contribution |
|---|---------------|------|--------------|
| 1 | [@Youssef-amr-TheSoloDev](https://github.com/Youssef-amr-TheSoloDev) | Project Manager / DevOps / Technical Writer | Project setup, README, dataset acquisition & metadata (Issue #1), PR review & merge |
| 2 | [@Fadynaaim15](https://github.com/Fadynaaim15) | Data Engineer | Five Vs analysis + HDFS infrastructure (Issue #2), PR #11 |
| 3 | [@Abdulluh11235](https://github.com/Abdulluh11235) | PySpark Developer | Data cleaning & preprocessing (Issue #3), PR #12 |
| 4 | [@ZeeeeCS](https://github.com/ZeeeeCS) | Data Analyst | EDA & statistical profiling (Issue #4), PR #13 |
| 5 | [@Abdallah-M-Rashad](https://github.com/Abdallah-M-Rashad) | Hadoop Developer | Hadoop Streaming MapReduce job (Issue #6), PR #14 |
| 6 | [@fadymelad-12](https://github.com/fadymelad-12) | ML Engineer / Visualization | Data visualization & insights (Issue #5), PR #15 |
| 7 | [@mandoghazal](https://github.com/mandoghazal) | ML Engineer | PySpark & Pandas Baselines (Issue #7), PR #16 |
| 8 | [@ezz-eldin-emad](https://github.com/ezz-eldin-emad) | Performance Engineer | Performance Evaluation & Scalability Testing (Issue #8), PR #17 |
| 9 | [@Adel-Maher](https://github.com/Adel-Maher) | ML Engineer | Advanced Analytics — MLlib Random Forest model (Issue #9), PR #18 |

**Team as a group:** `@Youssef-amr-TheSoloDev`, `@Fadynaaim15`, `@Abdulluh11235`, `@ZeeeeCS`, `@Abdallah-M-Rashad`, `@fadymelad-12`, `@mandoghazal`, `@ezz-eldin-emad`, `@Adel-Maher`



## 7. Submission Constraints & Deliverables

1. Dataset: ≥ 500,000 records OR ≥ 200 MB.
2. Report: 10–14 page PDF (`docs/report/`).
3. Code: Single compressed `.zip` with reproducible code.
4. Notebooks: Executed Jupyter notebooks **with preserved cell outputs**.
5. Logs: Terminal and Spark logs included.
6. `requirements.txt` at repository root.
7. `README.md` (this file).
8. Every Spark session must end with `spark.stop()`.
9. Report must include: **5 analytical questions**, **5 insights**, **3 recommendations**.
10. Deadline: **Monday, 14th of December 2026 at 11:59 PM**.

---

## 8. Repository Structure

```
big-data-project/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/                 # Original dataset(s) (≥ 500k records / 200 MB)
│   ├── processed/           # Cleaned / transformed output data
│   └── external/            # Third-party reference data (optional)
├── hadoop/
│   ├── mapper/              # Hadoop Streaming mapper.py scripts
│   ├── reducer/             # Hadoop Streaming reducer.py scripts
│   ├── combiner/            # Hadoop Streaming combiner.py scripts
│   └── scripts/             # Shell scripts to submit streaming jobs
├── notebooks/
│   ├── pyspark/             # PySpark Jupyter notebooks (DataFrames, RDDs, SQL, MLlib, Streaming)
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
│   └── EDA_STATISTICAL_SUMMARY.md  # EDA statistical summary (Issue #4)
├── logs/
│   ├── terminal/            # Captured terminal execution logs
│   └── spark/               # Spark application logs
├── tests/                   # Unit and integration tests
├── scripts/                 # Automation and deployment scripts
└── config/                  # Environment and cluster configuration
```

---

## 9. License & Acknowledgments

This project is licensed under the [MIT License](LICENSE).

**Acknowledgments:** Course instructors, TAs, and open-source communities (Apache Spark, Apache Hadoop, Jupyter, Python).

*Prepared by the Big Data Analytics Project Team — Final Submission, December 14, 2026.*
