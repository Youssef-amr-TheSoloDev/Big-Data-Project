---
### Issue #7: PySpark & Baseline Implementations (DataFrames, RDDs, Pandas)
**1. Purpose:** 
Implement baseline analytics using PySpark DataFrames, PySpark RDDs, and a Pandas comparison to demonstrate the three core Spark abstractions and establish baseline metrics for performance comparison.

**2. Functional Requirements:**
- Implement the same analytical computation using PySpark DataFrames API.
- Implement the same computation using PySpark RDDs (transformations and actions).
- Implement a single-node Pandas baseline on a sample for comparison.
- Compare results across DataFrames, RDDs, and Pandas for correctness.
- Record execution time for each approach.
- Every Spark session must end with a clean `spark.stop()`.

**3. Technical & Data Requirements:**
- PySpark DataFrames API.
- PySpark RDD API (`map`, `filter`, `reduceByKey`, `collect`, etc.).
- Pandas (single-node baseline).
- Dataset ≥ 500,000 records or ≥ 200 MB.
- Timing/logging of each implementation.

**4. Acceptance Criteria & Deliverables:**
- `notebooks/pyspark/04_baseline_implementations.ipynb` committed with executed outputs.
- DataFrames implementation cell.
- RDDs implementation cell.
- Pandas baseline cell.
- Comparison summary (results + execution times).
- `spark.stop()` called at end of each Spark session.
- Logs saved in `logs/spark/`.
