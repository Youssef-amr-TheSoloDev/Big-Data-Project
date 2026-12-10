# Five Vs of Big Data — Credit Card Transactions Dataset

## Dataset overview

This project uses the **Credit Card Transactions Dataset** from Kaggle for the problem of financial fraud detection in credit card transactions.

- **Source:** https://www.kaggle.com/datasets/priyamchoksi/credit-card-transactions-dataset
- **File:** `credit_card_transactions.csv` (CSV, UTF-8)
- **Size:** approximately 337.7 MB (reported by the local file and HDFS)
- **Records:** 1,296,675 transactions (excluding the header)
- **Attributes:** 24 columns
- **Target:** `is_fraud` (`0` = legitimate, `1` = fraudulent)
- **Observed transaction-time range:** 2019-01-01 00:00:18 to 2020-06-21 12:13:37

The dataset exceeds the project’s recommended minimum size of 500,000 records or 200 MB.

## 1. Volume

The dataset contains **1,296,675 transaction records** and occupies approximately **337.7 MB**. This exceeds both of the project’s recommended size thresholds (500,000 records and 200 MB). The dataset is large enough to demonstrate ingestion into HDFS and to support later distributed processing experiments using Hadoop and Spark.

For this project, the raw file is stored in HDFS at:

`/user/fady_naaim/bigdata-project/raw/credit_card_transactions.csv`

The HDFS listing and size check reported the file as **337.7 MB**.

## 2. Velocity

Each transaction has a `trans_date_trans_time` timestamp, and the observed records cover the period from **January 1, 2019** through **June 21, 2020**. The presence of transaction timestamps makes it possible to analyze transaction activity over time, such as hourly, daily, or monthly patterns, in later processing stages.

However, this is a **static historical CSV dataset**, not a live data feed. Its timestamps describe when transactions occurred; they do not reveal the rate at which records were originally generated, collected, or delivered to the project. Therefore, the dataset supports temporal analysis, but an actual real-time ingestion velocity or events-per-second rate cannot be established from the available file alone.

## 3. Variety

The dataset contains **24 columns** with multiple data types and business meanings:

- **Temporal:** `trans_date_trans_time`, `unix_time`, `dob`
- **Financial:** `amt`
- **Categorical / descriptive:** `merchant`, `category`, `gender`, `job`, `first`, `last`
- **Geospatial:** `lat`, `long`, `merch_lat`, `merch_long`
- **Location and population:** `street`, `city`, `state`, `zip`, `city_pop`, `merch_zipcode`
- **Identifiers and target:** `Unnamed: 0`, `cc_num`, `trans_num`, `is_fraud`

The `category` field contains **14 distinct transaction categories** in the inspected dataset. This combination of numerical, categorical, temporal, location, and identifier fields enables several types of analysis, including transaction-pattern, geographic, merchant-category, and fraud-label analysis. The file is nevertheless a structured CSV dataset; it is not a mixture of text, images, audio, or streaming sources.

## 4. Veracity

A CSV profiling check found **195,973 missing values** in `merch_zipcode`, equal to approximately **15.11%** of all records. The other 23 columns had no blank values in the executed missing-value check. A separate check found **0 duplicate `trans_num` transaction IDs**.

The target label is highly imbalanced:

- Legitimate (`is_fraud = 0`): **1,289,169** records (**99.421%**)
- Fraudulent (`is_fraud = 1`): **7,506** records (**0.579%**)

This imbalance is important when evaluating fraud-detection models: accuracy alone could be misleading, so later model evaluation should consider metrics suited to imbalanced classification, such as precision, recall, F1-score, and PR-AUC.

These checks provide an initial view of data quality, not a complete validation. In particular, zero duplicate transaction IDs does not prove that there are no duplicate rows, and the missing-value check does not validate every field’s semantic correctness or range. Missing merchant ZIP codes should be treated as missing information, not automatically as fraudulent transactions.

## 5. Value

The dataset has practical value because it includes a fraud target label (`is_fraud`) together with transaction amount, time, merchant, category, cardholder, and location attributes. These fields can be used to investigate differences between legitimate and fraudulent transactions, identify categories or time periods with different fraud patterns, examine geographic patterns, and develop and evaluate fraud-detection approaches.

The observed class distribution also highlights an important business and analytical challenge: fraudulent transactions form only **0.579%** of this dataset. A useful solution must therefore identify fraud cases while controlling false positives, rather than relying only on overall accuracy. Evidence-based findings and recommendations will be produced during the later EDA and modeling phases; this document describes the dataset’s analytical potential and does not claim model performance or business impact that has not yet been measured.

## Summary

The dataset demonstrates **Volume** through its 1.296 million records and 337.7 MB size; **Velocity** through transaction timestamps that enable historical time-based analysis, with no live-ingestion rate available; **Variety** through 24 structured fields spanning several data types and 14 transaction categories; **Veracity** through measurable missing merchant ZIP codes, a unique transaction-ID check, and a strongly imbalanced target; and **Value** through its potential to support evidence-based credit-card fraud analysis and detection.
