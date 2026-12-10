---
### Issue #9: Advanced Analytics (Track A: MLlib OR Track B: Structured Streaming)
**1. Purpose:** 
Implement advanced analytics using either Track A (PySpark MLlib for classification/regression/clustering) OR Track B (PySpark Structured Streaming for real-time processing), producing a trained model or streaming application with evaluation metrics.

**2. Functional Requirements (Track A - MLlib):**
- Split data into training and test sets (e.g., 80/20).
- Train an MLlib model (classification, regression, or clustering).
- Evaluate model using appropriate metrics (accuracy, RMSE, F1, silhouette, etc.).
- Save the trained model and predictions.
- Every Spark session must end with a clean `spark.stop()`.

**2. Functional Requirements (Track B - Structured Streaming):**
- Define a streaming DataFrame from a socket, Kafka, or directory source.
- Apply streaming transformations (aggregation, windowing, filtering).
- Write output to console, file, or memory sink.
- Start and stop the streaming query gracefully.
- Every Spark session must end with a clean `spark.stop()`.

**3. Technical & Data Requirements:**
- PySpark MLlib (`pyspark.ml`) OR PySpark Structured Streaming (`spark.readStream`).
- Dataset ≥ 500,000 records or ≥ 200 MB.
- Evaluation metrics (RegressionEvaluator, MulticlassClassificationEvaluator, etc.).
- Jupyter Notebook with preserved cell outputs.

**4. Acceptance Criteria & Deliverables:**
- `notebooks/pyspark/06_advanced_analytics.ipynb` committed with executed outputs.
- Trained model saved (Track A) OR streaming query code (Track B).
- Evaluation metrics reported.
- `spark.stop()` called at end of session.
- Logs saved in `logs/spark/`.
