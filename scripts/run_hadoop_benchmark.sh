#!/usr/bin/env bash
# Issue #8: time the Issue #6 Hadoop Streaming job at 100k / 500k / full.
#
# Start the cluster first:
#   export HADOOP_HOME="$HOME/hadoop-3.4.3"
#   source config/hadoop_env.sh
#   bash hadoop/scripts/start_local_hadoop.sh
#
# Each rep uses fresh output paths (the job runner refuses to overwrite).
# Logs and `time -v` captures go to logs/terminal/; the parser script then
# builds logs/terminal/issue_08_hadoop_results.json.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

export JAVA_HOME="${JAVA_HOME:-/usr/lib/jvm/java-17-openjdk-amd64}"
export HADOOP_HOME="${HADOOP_HOME:-$HOME/hadoop-3.4.3}"
export PYTHON_BIN="${PYTHON_BIN:-$HOME/venv/bin/python}"
export PROJECT_HADOOP_CONF_DIR="${PROJECT_HADOOP_CONF_DIR:-$REPO_ROOT/config/hadoop}"
export HADOOP_CONF_DIR="${HADOOP_CONF_DIR:-$PROJECT_HADOOP_CONF_DIR}"
export HADOOP_MAPRED_HOME="${HADOOP_MAPRED_HOME:-$HADOOP_HOME}"
export PATH="${HADOOP_HOME}/bin:${JAVA_HOME}/bin:${PATH}"

REPS="${REPS:-3}"
RUN_ID="$(date +%s)-$$"
OUT_TSV_DIR="${HOME}/issue08-hadoop-outputs"
LOG_DIR="${REPO_ROOT}/logs/terminal"
mkdir -p "${OUT_TSV_DIR}" "${LOG_DIR}"

# label:raw_csv:input_rows
SIZES=(
  "100k:data/raw/credit_card_transactions_100k.csv:100000"
  "500k:data/raw/credit_card_transactions_500k.csv:500000"
  "full:data/raw/credit_card_transactions.csv:1296675"
)

if ! hdfs dfsadmin -report >/dev/null 2>&1; then
  echo "HDFS is not reachable. Start the cluster first (see header comment)." >&2
  exit 1
fi

for spec in "${SIZES[@]}"; do
  IFS=: read -r label rel_csv rows <<<"$spec"
  local_input="${REPO_ROOT}/${rel_csv}"
  hdfs_input="/user/${USER}/bigdata-project/raw/issue08/${label}/$(basename "$rel_csv")"

  hdfs dfs -mkdir -p "$(dirname "$hdfs_input")"
  if hdfs dfs -test -e "$hdfs_input"; then
    echo "[$label] HDFS input exists: $hdfs_input"
  else
    echo "[$label] Uploading $local_input -> $hdfs_input"
    hdfs dfs -put "$local_input" "$hdfs_input"
  fi

  for ((rep = 1; rep <= REPS; rep++)); do
    hdfs_output="/user/${USER}/bigdata-project/output/issue08/${label}_rep${rep}_${RUN_ID}"
    local_output="${OUT_TSV_DIR}/${label}_rep${rep}_${RUN_ID}.tsv"
    log_file="${LOG_DIR}/issue_08_hadoop_${label}_rep${rep}.txt"
    time_file="${LOG_DIR}/issue_08_hadoop_${label}_rep${rep}_time.txt"
    echo "[$label rep$rep] output: $hdfs_output"
    /usr/bin/time -v -o "$time_file" \
      env LOCAL_INPUT="$local_input" \
          HDFS_INPUT="$hdfs_input" \
          HDFS_OUTPUT="$hdfs_output" \
          LOCAL_OUTPUT="$local_output" \
          LOG_FILE="$log_file" \
      bash hadoop/scripts/run_streaming_job.sh
  done
done

"$PYTHON_BIN" scripts/parse_hadoop_benchmark.py
