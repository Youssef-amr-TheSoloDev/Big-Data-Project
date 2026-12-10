# Big Data Analytics Final Project

**University Course Project | Big Data Analytics**  
**Deadline:** Monday, 14th of December 2026 at 11:59 PM  
**Team Size:** 7–10 students  
**Tech Stack:** Python, PySpark (DataFrames, RDDs, SQL, MLlib, Structured Streaming), Hadoop (HDFS, Hadoop Streaming with Python)

---

## 1. Project Title & Brief Description

**Project Title:** [Insert Project Title Here]

**Brief Description:**  
This project demonstrates end-to-end big data analytics using Apache Hadoop and Apache Spark. The pipeline ingests a large-scale dataset (≥ 500,000 records or ≥ 200 MB) into HDFS, performs distributed preprocessing with PySpark, conducts statistical profiling via Spark SQL, implements Hadoop MapReduce via Python Streaming (mapper, reducer, combiner), builds baseline and advanced analytics models (MLlib or Structured Streaming), and compiles findings into a 10–14 page PDF report. All work is reproducible, with preserved Jupyter notebook outputs, terminal execution logs, and a clean `spark.stop()` at the end of every Spark session.

---

## 2. Real-World Problem

**[Insert Problem Here]**

> *Example placeholder: "Urban traffic congestion prediction and optimization using historical sensor data to reduce commute times and emissions."*

Replace the text above with the specific real-world problem your team has chosen to solve. The problem should motivate why big data techniques (distributed storage, parallel processing, machine learning) are necessary.

---

## 3. Tech Stack & Tools Used

| Category | Technology | Purpose |
|----------|-----------|---------|
| Language | Python 3.x | Primary development language |
| Big Data Processing | Apache Spark (PySpark) | DataFrames, RDDs, Spark SQL, MLlib, Structured Streaming |
| Distributed Storage | Apache Hadoop HDFS | Ingest and store datasets ≥ 500k records / 200 MB |
| Batch Processing | Hadoop Streaming (Python) | Mapper, Reducer, Combiner implementation |
| Notebooks | Jupyter Notebook | Exploratory analysis, execution with preserved outputs |
| Data Format | CSV / Parquet / JSON | Dataset storage |
| Visualization | Matplotlib, Seaborn, Plotly | EDA charts and interpretation |
| Version Control | Git + GitHub | Source code, issues, project tracking |
| Environment | `requirements.txt`, `venv` / `conda` | Dependency management |


## 4. Prerequisites & Environment Setup

### 4.1 System Requirements
- Python 3.8 or higher
- Java 8 or 11 (required for Apache Spark & Hadoop)
- Apache Hadoop 3.x (with HDFS)
- Apache Spark 3.x (with PySpark)
- Minimum 8 GB RAM (16 GB recommended)
- Git

### 4.2 Install Python Dependencies

```bash
# Clone the repository
git clone https://github.com/<your-org>/<your-repo>.git
cd <your-repo>

# Create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 4.3 Hadoop Cluster Setup

1. **Install Hadoop** (single-node pseudo-distributed or multi-node cluster).
2. **Format the NameNode** (first time only):
   ```bash
   hdfs namenode -format
   ```
3. **Start Hadoop daemons**:
   ```bash
   start-dfs.sh       # Starts NameNode, DataNode, SecondaryNameNode
   start-yarn.sh      # Starts ResourceManager, NodeManager
   ```
4. **Verify HDFS is running**:
   ```bash
   hdfs dfsadmin -report
   jps
   ```
5. **Create HDFS directories for the project**:
   ```bash
   hdfs dfs -mkdir -p /user/<your-username>/bigdata-project
   hdfs dfs -mkdir -p /user/<your-username>/bigdata-project/raw
   hdfs dfs -mkdir -p /user/<your-username>/bigdata-project/processed
   hdfs dfs -mkdir -p /user/<your-username>/bigdata-project/output
   ```

### 4.4 Spark Setup

Ensure `SPARK_HOME` and `HADOOP_HOME` are set in your environment:

```bash
# Example (Windows PowerShell)
$env:SPARK_HOME="C:\spark"
$env:HADOOP_HOME="C:\hadoop"
$env:PATH="$env:SPARK_HOME\bin;$env:HADOOP_HOME\bin;$env:PATH"

# Example (Linux/macOS)
export SPARK_HOME=/opt/spark
export HADOOP_HOME=/opt/hadoop
export PATH=$SPARK_HOME/bin:$HADOOP_HOME/bin:$PATH
```

Verify Spark:
```bash
pyspark --version
```

## 5. How to Run the Pipeline

Follow these steps in order, from HDFS ingestion to PySpark execution.

### Step 1: Acquire and Stage the Dataset
- Place the raw dataset (≥ 500,000 records or ≥ 200 MB) in `data/raw/`.
- Supported formats: `.csv`, `.parquet`, `.json`.

### Step 2: Ingest Data into HDFS
```bash
# Upload raw data to HDFS
hdfs dfs -put data/raw/<dataset_file.csv> /user/<your-username>/bigdata-project/raw/

# Verify upload
hdfs dfs -ls /user/<your-username>/bigdata-project/raw/
```

### Step 3: Run Hadoop MapReduce (Python Streaming)
```bash
# Example job (replace with your own logic)
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -files hadoop/mapper/mapper.py,hadoop/reducer/reducer.py,hadoop/combiner/combiner.py \
  -mapper "python mapper.py" \
  -combiner "python combiner.py" \
  -reducer "python reducer.py" \
  -input /user/<your-username>/bigdata-project/raw/<dataset_file.csv> \
  -output /user/<your-username>/bigdata-project/output/mapreduce-result

# Retrieve results to local
hdfs dfs -get /user/<your-username>/bigdata-project/output/mapreduce-result data/processed/
```

### Step 4: Run PySpark Notebooks
1. Start Jupyter:
   ```bash
   jupyter notebook
   ```
2. Open the relevant notebook under `notebooks/pyspark/`.
3. Execute all cells. Each notebook must:
   - Create a `SparkSession`.
   - Read data from HDFS or local path.
   - Perform DataFrame, RDD, Spark SQL, or MLlib operations.
   - End with a clean `spark.stop()`.
4. Save the notebook **with executed cell outputs preserved**.

### Step 5: Export Processed Data
```bash
# Save processed outputs back to HDFS (optional)
hdfs dfs -put data/processed/ /user/<your-username>/bigdata-project/processed/
```

### Step 6: Generate Terminal Logs
Capture terminal execution logs for every major step and save them under `logs/terminal/` and `logs/spark/`. Example:
```bash
pyspark notebook.ipynb > logs/spark/pyspark_execution.log 2>&1
```

## 6. Team Roles (10 Members)

| # | Role | Responsibility (1 Sentence) |
|---|------|------------------------------|
| 1 | Project Manager | Oversees timeline, task distribution, and ensures the Dec 14, 2026 deadline is met. |
| 2 | Data Engineer | Designs and manages HDFS ingestion, data storage, and pipeline orchestration. |
| 3 | Hadoop Developer | Implements mapper, reducer, and combiner scripts using Hadoop Streaming with Python. |
| 4 | PySpark Developer | Builds DataFrame, RDD, Spark SQL, and preprocessing pipelines in PySpark. |
| 5 | ML Engineer | Develops the MLlib classification/regression model or Structured Streaming application. |
| 6 | Data Analyst | Performs EDA and statistical profiling using Spark SQL and generates visualizations. |
| 7 | Performance Engineer | Conducts scalability and performance evaluation across data sizes and cluster configurations. |
| 8 | QA & Test Engineer | Validates reproducibility, checks clean `spark.stop()` calls, and reviews logs/outputs. |
| 9 | Technical Writer | Authors the 10–14 page PDF report and maintains the README and documentation. |
| 10 | DevOps / Release Engineer | Manages GitHub repository, issues, environment setup, and final compressed deliverable. |

## 7. Submission Constraints & Deliverables

1. **Dataset Size:** Minimum 500,000 records OR 200 MB.
2. **Report:** 10–14 page PDF (see `docs/report/`).
3. **Code:** Single compressed folder (`.zip`) containing reproducible code.
4. **Notebooks:** Jupyter notebooks **with preserved cell outputs** (executed, not empty).
5. **Logs:** Terminal execution logs and Spark application logs included.
6. **Dependencies:** `requirements.txt` at repository root.
7. **Documentation:** `README.md` (this file).
8. **Spark Session Hygiene:** Every PySpark session **must end with `spark.stop()`**.
9. **Analytical Content:** Report must include:
   - **5 Analytical Questions**
   - **5 Insights**
   - **3 Recommendations**
10. **Deadline:** Monday, 14th of December 2026 at 11:59 PM (no extensions).

## 8. Repository Structure

```
big-data-project/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/                 # Original dataset(s) (≥ 500k records / 200 MB)
│   ├── processed/           # Cleaned / transformed output data
│   └── external/            # Third-party reference data (optional)
├── hadoop/
│   ├── mapper/              # Hadoop Streaming mapper.py scripts
│   ├── reducer/             # Hadoop Streaming reducer.py scripts
│   ├── combiner/            # Hadoop Streaming combiner.py scripts (optional but recommended)
│   └── scripts/             # Shell scripts to submit streaming jobs
├── notebooks/
│   ├── pyspark/             # PySpark Jupyter notebooks (DataFrames, RDDs, SQL, MLlib, Streaming)
│   ├── hadoop_streaming/    # Notebooks orchestrating Hadoop jobs
│   └── outputs/             # Executed notebooks with preserved cell outputs (archived)
├── src/
│   ├── pyspark/             # Reusable PySpark Python modules
│   ├── utils/               # Helper functions (logging, HDFS utils, Spark session factory)
│   └── config/              # Configuration files (app config, Spark config)
├── docs/
│   ├── report/              # Final 10–14 page PDF report
│   └── diagrams/            # Architecture and pipeline diagrams
├── logs/
│   ├── terminal/            # Captured terminal execution logs
│   └── spark/               # Spark application logs / stdout-stderr
├── tests/                   # Unit and integration tests
├── scripts/                 # Automation and deployment scripts
└── config/                  # Environment and cluster configuration
```

## 9. License & Acknowledgments

[Insert License, e.g., MIT]  
Acknowledgments to course instructors, teaching assistants, and open-source communities (Apache Spark, Apache Hadoop, Jupyter, Python).

---

*Prepared by the Big Data Analytics Project Team — Final Submission, December 14, 2026.*