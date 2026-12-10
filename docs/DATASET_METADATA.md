# Dataset Metadata — Issue #1 (Problem Formulation & Dataset Acquisition)

## 1. Overview

| Field | Value |
|-------|-------|
| **Dataset** | Credit Card Transactions Dataset |
| **Real-world problem** | Financial Fraud Detection in Transactions |
| **Source (Kaggle)** | https://www.kaggle.com/datasets/priyamchoksi/credit-card-transactions-dataset |
| **Download date (UTC)** | 2026-12-10 |
| **File** | `data/raw/credit_card_transactions.csv` |
| **Format** | CSV (UTF-8) |
| **File size** | 354,147,665 bytes (~337.74 MB) |
| **Data records** | 1,296,675 (excluding header) |
| **Columns** | 24 |
| **Target label** | `is_fraud` (0 = legitimate, 1 = fraudulent) |
| **Minimum constraint met?** | Yes — ≥ 500,000 records AND ≥ 200 MB |
| **License** | Public Kaggle dataset; subject to Kaggle Terms of Use. Confirm dataset-specific license before redistribution. |

> Note: Per `.gitignore` (`data/raw/*.csv`), the raw CSV (> 200 MB) is **not committed to Git**. Download instructions are documented below.

## 2. Column Schema

| # | Column | Type (inferred) | Description |
|---|--------|-----------------|-------------|
| 1 | `Unnamed: 0` | int | Row index |
| 2 | `trans_date_trans_time` | datetime | Transaction date and time |
| 3 | `cc_num` | int | Credit card number |
| 4 | `merchant` | string | Merchant name |
| 5 | `category` | string | Transaction category (e.g., grocery_pos, entertainment, misc_net) |
| 6 | `amt` | float | Transaction amount |
| 7 | `first` | string | Cardholder first name |
| 8 | `last` | string | Cardholder last name |
| 9 | `gender` | string | Cardholder gender (F/M) |
| 10 | `street` | string | Cardholder street address |
| 11 | `city` | string | Cardholder city |
| 12 | `state` | string | Cardholder state |
| 13 | `zip` | string | Cardholder ZIP code |
| 14 | `lat` | float | Cardholder latitude |
| 15 | `long` | float | Cardholder longitude |
| 16 | `city_pop` | int | City population |
| 17 | `job` | string | Cardholder job |
| 18 | `dob` | date | Cardholder date of birth |
| 19 | `trans_num` | string | Transaction ID |
| 20 | `unix_time` | int | Unix timestamp of transaction |
| 21 | `merch_lat` | float | Merchant latitude |
| 22 | `merch_long` | float | Merchant longitude |
| 23 | `is_fraud` | int | Fraud label (0 = legitimate, 1 = fraudulent) |
| 24 | `merch_zipcode` | string | Merchant ZIP code |

## 3. Download / Acquisition Instructions

The raw file is too large (> 200 MB) to commit to Git and is excluded via `.gitignore`. To obtain it:

1. Go to: https://www.kaggle.com/datasets/priyamchoksi/credit-card-transactions-dataset
2. Sign in to Kaggle and accept the dataset terms.
3. Download `credit_card_transactions.csv`.
4. Place the file at: `data/raw/credit_card_transactions.csv`
5. Run the verification script:
   ```bash
   python scripts/inspect_dataset_issue1.py
   ```
6. Terminal log is saved at: `logs/terminal/dataset_inspection_issue1.log`

## 4. Readability Verification (Issue #1 Acceptance)

Verified with `scripts/inspect_dataset_issue1.py` (Python standard library, `csv` module) on 2026-12-10:

- File opens and parses as valid UTF-8 CSV.
- Schema intact: 24 columns including the `is_fraud` target label.
- 1,296,675 data records (≥ 500,000 ✓).
- ~337.74 MB (≥ 200 MB ✓).
- `is_fraud` distribution (first 100k rows): 0 = 99,010; 1 = 990.

**Result: READABILITY CHECK PASSED.** Dataset is ready for Issue #2 (HDFS ingestion) and Issue #3 (PySpark cleaning).
