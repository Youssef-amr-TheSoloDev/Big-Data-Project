---
### Issue #3: Data Cleaning & Preprocessing Pipeline (PySpark)
**1. Purpose:** 
Build a PySpark-based data cleaning and preprocessing pipeline that reads raw data from HDFS/local, handles missing values, removes duplicates, transforms data types, and writes cleaned output to `data/processed/`.

**2. Functional Requirements:**
- Read raw dataset into a PySpark DataFrame from HDFS or local path.
- Handle missing/null values (drop, impute, or flag).
- Remove duplicate records.
- Cast columns to appropriate data types.
- Normalize/standardize text fields where applicable.
- Save cleaned DataFrame to `data/processed/` as Parquet or CSV.
- Every Spark session must end with a clean `spark.stop()`.

**3. Technical & Data Requirements:**
- Apache Spark 3.x (PySpark DataFrames API).
- Input dataset ≥ 500,000 records or ≥ 200 MB.
- PySpark functions: `dropna()`, `fillna()`, `dropDuplicates()`, `cast()`, `withColumn()`.
- Jupyter Notebook with preserved cell outputs.

**4. Acceptance Criteria & Deliverables:**
- `notebooks/pyspark/01_data_cleaning_preprocessing.ipynb` committed with executed outputs.
- Cleaned dataset written to `data/processed/`.
- Notebook cell showing `spark.stop()` at the end.
- Terminal/Spark execution logs saved in `logs/spark/`.
- `requirements.txt` updated with PySpark dependency.
