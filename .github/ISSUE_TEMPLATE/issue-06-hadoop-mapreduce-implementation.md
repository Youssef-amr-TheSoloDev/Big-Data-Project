---
### Issue #6: Hadoop MapReduce Implementation (Streaming, Mapper, Reducer, Combiner)
**1. Purpose:** 
Implement a Hadoop MapReduce job using Python Streaming with a mapper, reducer, and combiner to perform distributed computation on the dataset stored in HDFS.

**2. Functional Requirements:**
- Write a Python `mapper.py` that parses input records and emits key-value pairs.
- Write a Python `combiner.py` that performs local aggregation before the reduce phase.
- Write a Python `reducer.py` that performs final aggregation and emits results.
- Submit the job via `hadoop jar hadoop-streaming-*.jar` with mapper, combiner, and reducer.
- Read input from HDFS and write output to HDFS.
- Retrieve results to local `data/processed/`.

**3. Technical & Data Requirements:**
- Apache Hadoop Streaming with Python.
- Hadoop JAR: `hadoop-streaming-*.jar`.
- Combiner usage is required (demonstrates map-side partial aggregation).
- Input dataset ≥ 500,000 records or ≥ 200 MB in HDFS.
- Python 3.x for mapper/reducer/combiner scripts.

**4. Acceptance Criteria & Deliverables:**
- `hadoop/mapper/mapper.py` committed.
- `hadoop/reducer/reducer.py` committed.
- `hadoop/combiner/combiner.py` committed.
- `hadoop/scripts/run_streaming_job.sh` (or `.ps1`) committed.
- Terminal execution log of the Hadoop Streaming job saved in `logs/terminal/`.
- Output retrieved from HDFS to `data/processed/`.
