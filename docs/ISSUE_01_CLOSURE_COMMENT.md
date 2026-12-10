# Issue #1 — Closed: Problem Formulation & Dataset Acquisition

> Status: **Closed / Completed**  
> Problem: **Financial Fraud Detection in Transactions**  
> Completed: **2026-12-10**

## Summary of work achieved

Issue #1 (Problem Formulation & Dataset Acquisition) has been completed for the **Financial Fraud Detection in Transactions** problem using the Credit Card Transactions Dataset from Kaggle.

## What was done

### 1. Real-world problem documented (`README.md` Section 1 & 2)
- **Project title:** Financial Fraud Detection in Credit Card Transactions
- **Problem statement:** Financial Fraud Detection in Transactions — detect fraudulent credit card transactions by examining transaction amounts, locations (latitude/longitude), merchant categories, and cardholder profiles.
- Dataset linked to the problem with source URL.

### 2. Dataset acquired and placed in `data/raw/`
- **File:** `data/raw/credit_card_transactions.csv`
- **Source:** https://www.kaggle.com/datasets/priyamchoksi/credit-card-transactions-dataset
- **Download date (UTC):** 2026-12-10
- **Format:** CSV (UTF-8)
- **File size:** 354,147,665 bytes (~337.74 MB) — meets the ≥ 200 MB constraint
- **Data records:** 1,296,675 (excluding header) — meets the ≥ 500,000 records constraint
- **Target label:** `is_fraud` (0 = legitimate, 1 = fraudulent)

> Note: The raw CSV (> 200 MB) is excluded from Git via `.gitignore` (`data/raw/*.csv`) and is not committed. Download instructions are documented in `docs/DATASET_METADATA.md`.

### 3. Dataset metadata recorded (`docs/DATASET_METADATA.md`)
Committed with:
- Source URL, download date, record count, file size, format
- Full column schema (24 columns with inferred types and descriptions)
- Download / acquisition instructions
- Minimum-constraint verification (≥ 500k records and ≥ 200 MB)

### 4. Dataset readability verified (`logs/terminal/dataset_inspection_issue1.log`)
Ran `scripts/inspect_dataset_issue1.py` (Python standard library, `csv` module):
- File opens and parses as valid UTF-8 CSV.
- Schema intact: 24 columns including the `is_fraud` target label.
- 1,296,675 data records (≥ 500,000 ✓).
- ~337.74 MB (≥ 200 MB ✓).
- `is_fraud` distribution (first 100k rows): 0 = 99,010; 1 = 990.
- **Result: READABILITY CHECK PASSED.** Dataset is ready for Issue #2 (HDFS ingestion) and Issue #3 (PySpark cleaning).

## Files changed / added

| File | Action | Purpose |
|------|--------|---------|
| `README.md` | Modified | Sections 1 & 2 updated with fraud detection problem title, description, problem statement, dataset summary, and source |
| `README.md` | Modified | Section 8 structure updated to reference `docs/DATASET_METADATA.md` |
| `docs/DATASET_METADATA.md` | Added | Dataset source, schema, metadata, download instructions, constraint verification |
| `scripts/inspect_dataset_issue1.py` | Added | Dataset readability verification script (standard library) |
| `logs/terminal/dataset_inspection_issue1.log` | Added | Terminal log of dataset download/inspection |
| `docs/ISSUE_01_CLOSURE_COMMENT.md` | Added | This closure record |

## Acceptance criteria (Issue #1) — all met

- [x] Raw dataset file placed in `data/raw/` (not committed to Git; > 200 MB, download instructions documented)
- [x] `DATASET_METADATA.md` committed with source, record count, size, format, and schema
- [x] Problem statement documented in `README.md` Section 2
- [x] Terminal logs of dataset download/inspection saved in `logs/terminal/`

## Ready for next issue

Issue #1 is complete. The dataset is acquired, documented, and verified, so the project can proceed to **Issue #2: Big Data Context (Five Vs) & HDFS Infrastructure**.

---
*This comment documents the work achieved for Issue #1. Closing issue.*