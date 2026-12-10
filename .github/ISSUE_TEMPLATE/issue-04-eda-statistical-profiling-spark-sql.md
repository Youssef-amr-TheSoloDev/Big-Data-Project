---
### Issue #4: Exploratory Data Analysis (EDA) & Statistical Profiling (Spark SQL)
**1. Purpose:** 
Perform exploratory data analysis and statistical profiling using Spark SQL to answer 5 predefined analytical questions and generate summary statistics for the dataset.

**2. Functional Requirements:**
- Register the cleaned DataFrame as a temporary Spark SQL view.
- Write and execute at least 5 Spark SQL queries corresponding to 5 analytical questions.
- Compute descriptive statistics (count, mean, min, max, stddev, percentiles) for numeric columns.
- Profile categorical columns (distinct counts, frequency distributions).
- Document each query, its purpose, and the result.

**3. Technical & Data Requirements:**
- PySpark Spark SQL (`spark.sql()`, `createOrReplaceTempView`).
- Cleaned dataset from Issue #3 (≥ 500k records).
- 5 analytical questions must be defined and answered.
- Jupyter Notebook with preserved cell outputs.

**4. Acceptance Criteria & Deliverables:**
- `notebooks/pyspark/02_eda_statistical_profiling.ipynb` committed with executed outputs.
- At least 5 Spark SQL queries executed, each mapped to an analytical question.
- Statistical summary table committed (Markdown or CSV).
- `spark.stop()` called at end of session.
- Execution logs saved in `logs/spark/`.
