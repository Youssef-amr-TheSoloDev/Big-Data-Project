---
### Issue #5: Data Visualization & Interpretation
**1. Purpose:** 
Create visualizations from EDA results to interpret patterns, trends, and outliers, and produce 5 key insights that address the real-world problem.

**2. Functional Requirements:**
- Generate at least 5 visualizations (e.g., histograms, bar charts, scatter plots, box plots, heatmaps, time series).
- Use Matplotlib, Seaborn, or Plotly.
- Interpret each chart and write a short insight (total 5 insights).
- Save figures to `docs/diagrams/` or `notebooks/outputs/`.
- Ensure visualizations are legible, labeled, and include legends/titles.

**3. Technical & Data Requirements:**
- Python visualization libraries: Matplotlib, Seaborn, Plotly.
- Output from Spark SQL EDA (Issue #4) converted to Pandas for plotting (toPySpark `.toPandas()` on sampled data).
- Jupyter Notebook with preserved cell outputs and rendered images.
- 5 insights must be documented.

**4. Acceptance Criteria & Deliverables:**
- `notebooks/pyspark/03_data_visualization.ipynb` committed with executed outputs and embedded images.
- Image files saved in `docs/diagrams/`.
- 5 written insights committed (Markdown cells in notebook or separate `INSIGHTS.md`).
- `spark.stop()` called at end of session if Spark is used.
