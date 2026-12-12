#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HADOOP_HOME="${HADOOP_HOME:-${HOME}/distrobox/sandbox/hadoop-3.4.1}"
HADOOP_CONF_DIR="${PROJECT_HADOOP_CONF_DIR:-${REPO_ROOT}/config/hadoop}"
HADOOP_MAPRED_HOME="${HADOOP_MAPRED_HOME:-${HADOOP_HOME}}"
LOCAL_INPUT="${LOCAL_INPUT:-${REPO_ROOT}/data/raw/credit_card_transactions.csv}"
HDFS_INPUT="${HDFS_INPUT:-/user/${USER}/bigdata-project/raw/credit_card_transactions.csv}"
HDFS_OUTPUT="${HDFS_OUTPUT:-/user/${USER}/bigdata-project/output/fraud_category_summary}"
LOCAL_OUTPUT="${LOCAL_OUTPUT:-${REPO_ROOT}/data/processed/fraud_category_summary.tsv}"
LOG_FILE="${LOG_FILE:-${REPO_ROOT}/logs/terminal/hadoop_streaming_job.txt}"

mkdir -p "$(dirname "${LOG_FILE}")"
exec > >(tee -a "${LOG_FILE}") 2>&1
printf '\n[%s] Starting Hadoop Streaming job\n' "$(date --iso-8601=seconds)"

export HADOOP_HOME HADOOP_CONF_DIR HADOOP_MAPRED_HOME
export PATH="${HADOOP_HOME}/bin:${HADOOP_HOME}/sbin:${PATH}"

if ! command -v hadoop >/dev/null 2>&1 || ! command -v hdfs >/dev/null 2>&1; then
  echo "Could not find hadoop and hdfs. Set HADOOP_HOME to your Hadoop install." >&2
  exit 1
fi

STREAMING_JAR="${STREAMING_JAR:-}"
if [[ -z "${STREAMING_JAR}" ]]; then
  STREAMING_JAR="$(find "${HADOOP_HOME}/share/hadoop/tools/lib" -maxdepth 1 -name 'hadoop-streaming-*.jar' -print -quit)"
fi
if [[ -z "${STREAMING_JAR}" || ! -f "${STREAMING_JAR}" ]]; then
  echo "Hadoop Streaming jar not found under ${HADOOP_HOME}/share/hadoop/tools/lib." >&2
  exit 1
fi

FS_URI="$(hdfs getconf -confKey fs.defaultFS)"
if [[ "${FS_URI}" != hdfs://* ]]; then
  echo "Hadoop is configured for '${FS_URI}', not HDFS." >&2
  echo "Set HADOOP_CONF_DIR to the Hadoop configuration for your running HDFS cluster." >&2
  exit 1
fi

# The streaming mapper/combiner/reducer are Python. The sandbox container has no
# system python3, so default to the "Study" conda environment on the host (the
# host home is mounted into the container). Override with PYTHON_BIN if needed.
PYTHON_BIN="${PYTHON_BIN:-/home/abdallah/miniforge3/envs/Study/bin/python3}"
if [[ ! -x "${PYTHON_BIN}" ]]; then
  PYTHON_BIN="$(command -v python3 || true)"
fi
if [[ -z "${PYTHON_BIN}" || ! -x "${PYTHON_BIN}" ]]; then
  echo "No usable python3 found. Set PYTHON_BIN to the interpreter for the streaming scripts." >&2
  exit 1
fi
echo "Using python: ${PYTHON_BIN} ($("${PYTHON_BIN}" --version 2>&1))"

# Hadoop's -files option parses each entry as a URI and fails on spaces, so stage
# the streaming scripts in a temporary path without spaces when the repository
# path contains them.
STAGING_DIR="$(mktemp -d "${TMPDIR:-/tmp}/hadoop-streaming.XXXXXX")"
trap 'rm -rf "${STAGING_DIR}"' EXIT
cp "${REPO_ROOT}/hadoop/mapper/mapper.py" "${STAGING_DIR}/mapper.py"
cp "${REPO_ROOT}/hadoop/combiner/combiner.py" "${STAGING_DIR}/combiner.py"
cp "${REPO_ROOT}/hadoop/reducer/reducer.py" "${STAGING_DIR}/reducer.py"

if [[ -f "${LOCAL_INPUT}" ]]; then
  hdfs dfs -mkdir -p "$(dirname "${HDFS_INPUT}")"
  if hdfs dfs -test -e "${HDFS_INPUT}"; then
    echo "HDFS input already exists; using ${HDFS_INPUT}"
  else
    hdfs dfs -put "${LOCAL_INPUT}" "${HDFS_INPUT}"
  fi
elif ! hdfs dfs -test -e "${HDFS_INPUT}"; then
  echo "Input not found locally (${LOCAL_INPUT}) or in HDFS (${HDFS_INPUT})." >&2
  exit 1
fi

if hdfs dfs -test -e "${HDFS_OUTPUT}"; then
  echo "Output already exists: ${HDFS_OUTPUT}" >&2
  echo "Set HDFS_OUTPUT to a fresh path before rerunning; the script will not delete data." >&2
  exit 1
fi
if [[ -e "${LOCAL_OUTPUT}" ]]; then
  echo "Local output already exists: ${LOCAL_OUTPUT}" >&2
  echo "Set LOCAL_OUTPUT to a fresh path before rerunning; the script will not overwrite it." >&2
  exit 1
fi

hadoop jar "${STREAMING_JAR}" \
  -files "${STAGING_DIR}/mapper.py,${STAGING_DIR}/combiner.py,${STAGING_DIR}/reducer.py" \
  -mapper "${PYTHON_BIN} mapper.py" \
  -combiner "${PYTHON_BIN} combiner.py" \
  -reducer "${PYTHON_BIN} reducer.py" \
  -input "${HDFS_INPUT}" \
  -output "${HDFS_OUTPUT}"

echo "MapReduce output: ${HDFS_OUTPUT}"
mkdir -p "$(dirname "${LOCAL_OUTPUT}")"
LOCAL_TEMP="$(mktemp "${LOCAL_OUTPUT}.XXXXXX")"
if ! hdfs dfs -cat "${HDFS_OUTPUT}/part-*" > "${LOCAL_TEMP}"; then
  rm -f "${LOCAL_TEMP}"
  echo "Could not retrieve MapReduce part files from HDFS." >&2
  exit 1
fi
mv "${LOCAL_TEMP}" "${LOCAL_OUTPUT}"
echo "Local output: ${LOCAL_OUTPUT}"
cat "${LOCAL_OUTPUT}"
echo "Execution log: ${LOG_FILE}"
