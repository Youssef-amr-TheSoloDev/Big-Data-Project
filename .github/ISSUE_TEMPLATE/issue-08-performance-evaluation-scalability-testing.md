---
### Issue #8: Performance Evaluation & Scalability Testing
**1. Purpose:** 
Evaluate the performance and scalability of the PySpark and Hadoop MapReduce implementations across different data sizes and cluster configurations, documenting speedup and resource usage.

**2. Functional Requirements:**
- Run the PySpark pipeline on at least two different data sizes (e.g., 100k vs full 500k+ records).
- Run the Hadoop Streaming job and record execution time.
- Measure execution time, CPU, and memory usage where possible.
- Plot scalability curves (execution time vs. data size).
- Document observations on parallelism, partitioning, and bottlenecks.
- Every Spark session must end with a clean `spark.stop()`.

**3. Technical & Data Requirements:**
- PySpark with Spark UI (http://<driver>:4040) for stage/task metrics.
- Hadoop Streaming job timing.
- Dataset subsets of varying sizes (all derived from the ≥ 500k record dataset).
- Matplotlib/Seaborn for scalability plots.
- Terminal logs capturing `time` output or Spark UI metrics.

**4. Acceptance Criteria & Deliverables:**
- `notebooks/pyspark/05_performance_scalability.ipynb` committed with executed outputs.
- Scalability plot(s) saved in `docs/diagrams/`.
- Performance comparison table (PySpark vs Hadoop Streaming, different data sizes).
- Terminal/Spark logs saved in `logs/spark/` and `logs/terminal/`.
- `spark.stop()` called at end of each Spark session.
- Brief written scalability analysis (Markdown).
