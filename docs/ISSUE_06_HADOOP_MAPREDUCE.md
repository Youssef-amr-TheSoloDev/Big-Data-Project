# Issue #6 — Hadoop MapReduce with Python Streaming

This job summarizes transaction volume and fraud by transaction category. It uses
the `is_fraud` field as the label and `amt` as the transaction amount.

## What the job does

- `hadoop/mapper/mapper.py` parses each CSV row and emits counts and amount totals
  for legitimate and fraudulent transactions, by category and for the whole file.
- `hadoop/combiner/combiner.py` adds those partial values locally before Hadoop
  shuffles them across the cluster.
- `hadoop/reducer/reducer.py` computes transaction count, fraud count, fraud
  percentage, total amount, and fraudulent amount for each group.
- `hadoop/scripts/run_streaming_job.sh` stages the raw CSV to HDFS when
  it exists locally, launches Streaming, and prints the resulting output.
- The runner downloads the final HDFS part files as
  `data/processed/fraud_category_summary.tsv` and records the terminal output in
  `logs/terminal/hadoop_streaming_job.txt`.

The result is tab-separated. Keys are `ALL` for the dataset-wide summary and
`CATEGORY:<category>` for each category. The value columns are:

```text
transaction_count  fraud_count  fraud_rate_percent  total_amount  fraud_amount
```

The denominator for fraud rate is the number of records in that group. The
Combiner only sums counts and amounts, so its result is safe if Hadoop invokes it
zero, one, or multiple times.

## Start the project-local Hadoop cluster

The project uses its own Hadoop configuration in `config/hadoop/` and keeps
HDFS/YARN data under `~/.local/share/hadoop/big-data-project/`. It does not edit
the installed Hadoop configuration. From the repository root:

```bash
source config/hadoop_env.sh
bash hadoop/scripts/start_local_hadoop.sh
```

The startup script formats the dedicated NameNode directory only when it is
empty, starts HDFS and YARN daemons, and waits for both services. To stop them:

```bash
bash hadoop/scripts/stop_local_hadoop.sh
```

Place `credit_card_transactions.csv` at `data/raw/credit_card_transactions.csv`,
or set `HDFS_INPUT` to an existing HDFS path. Then run:

```bash
bash hadoop/scripts/run_streaming_job.sh
```

The default HDFS paths are under `/user/$USER/bigdata-project/`. Override
`HDFS_INPUT`, `HDFS_OUTPUT`, `LOCAL_INPUT`, `LOCAL_OUTPUT`, `LOG_FILE`,
`HADOOP_HOME`, `PROJECT_HADOOP_CONF_DIR`, `PYTHON_BIN`, or `STREAMING_JAR` when
needed. The runner refuses to overwrite existing HDFS or local output.

The streaming scripts need Python 3. The runner defaults to the host `Study`
conda environment (`/home/abdallah/miniforge3/envs/Study/bin/python3`) and falls
back to `python3` on `PATH`; set `PYTHON_BIN` to use a different interpreter.

The discovered Hadoop distribution is at
`$HOME/distrobox/sandbox/hadoop-3.4.1`. Hadoop commands must run in the
environment where Java and Hadoop are configured; source `config/hadoop_env.sh`
there if the project is mounted into that environment.
