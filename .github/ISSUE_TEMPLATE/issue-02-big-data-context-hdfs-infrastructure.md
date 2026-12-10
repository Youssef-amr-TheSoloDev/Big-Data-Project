---
### Issue #2: Big Data Context (Five Vs) & HDFS Infrastructure
**1. Purpose:** 
Analyze the dataset through the lens of the Five Vs of Big Data (Volume, Velocity, Variety, Veracity, Value) and set up the Hadoop HDFS infrastructure for distributed storage and ingestion.

**2. Functional Requirements:**
- Write a Five Vs analysis document describing how the dataset exhibits Volume, Velocity, Variety, Veracity, and Value.
- Install and configure a Hadoop cluster (single-node pseudo-distributed or multi-node).
- Format the NameNode and start HDFS + YARN daemons.
- Create HDFS directories (`/user/<username>/bigdata-project/raw`, `processed`, `output`).
- Ingest the raw dataset into HDFS using `hdfs dfs -put`.

**3. Technical & Data Requirements:**
- Apache Hadoop 3.x with HDFS and YARN.
- Java 8 or 11.
- Dataset ≥ 500,000 records or ≥ 200 MB.
- HDFS commands: `hdfs dfs -put`, `hdfs dfs -ls`, `hdfs dfsadmin -report`, `jps`.
- Environment variables: `HADOOP_HOME`, `SPARK_HOME`, `PATH`.

**4. Acceptance Criteria & Deliverables:**
- `docs/FIVE_VS_ANALYSIS.md` committed (1–2 pages).
- HDFS cluster running; verified via `hdfs dfsadmin -report` and `jps`.
- Dataset uploaded to HDFS under `/user/<username>/bigdata-project/raw/`.
- Terminal execution logs of HDFS setup and ingestion saved in `logs/terminal/`.
- Screenshot or text output of HDFS directory listing committed.
