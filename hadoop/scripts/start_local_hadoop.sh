#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
source "${REPO_ROOT}/config/hadoop_env.sh"

NAME_DIR="${HOME}/.local/share/hadoop/big-data-project/tmp/dfs/name"
NAME_VERSION="${NAME_DIR}/current/VERSION"

if [[ -f "${NAME_VERSION}" ]]; then
  echo "Using the existing NameNode metadata at ${NAME_DIR}"
elif [[ -d "${NAME_DIR}" ]] && [[ -n "$(find "${NAME_DIR}" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
  echo "NameNode data exists but has no VERSION file; refusing to format it." >&2
  exit 1
else
  echo "Formatting a new, project-specific NameNode directory."
  hdfs namenode -format -nonInteractive
fi

is_running() {
  local java_class="$1"
  jps -l | grep -Fq "${java_class}"
}

if ! is_running org.apache.hadoop.hdfs.server.namenode.NameNode; then
  hdfs --daemon start namenode
fi
if ! is_running org.apache.hadoop.hdfs.server.datanode.DataNode; then
  hdfs --daemon start datanode
fi
if ! is_running org.apache.hadoop.yarn.server.resourcemanager.ResourceManager; then
  yarn --daemon start resourcemanager
fi
if ! is_running org.apache.hadoop.yarn.server.nodemanager.NodeManager; then
  yarn --daemon start nodemanager
fi

for attempt in {1..30}; do
  if hdfs dfs -mkdir -p "/user/${USER}/bigdata-project/raw" >/dev/null 2>&1 && \
     hdfs dfsadmin -report 2>/dev/null | grep -q 'Live datanodes (1)'; then
    break
  fi
  if [[ "${attempt}" == 30 ]]; then
    echo "HDFS did not become ready. Check the Hadoop logs under ${HADOOP_HOME}/logs." >&2
    exit 1
  fi
  sleep 1
done

for attempt in {1..30}; do
  if yarn node -list 2>/dev/null | grep -Eq 'Total Nodes:[[:space:]]*[1-9]'; then
    break
  fi
  if [[ "${attempt}" == 30 ]]; then
    echo "YARN did not report a live NodeManager. Check the Hadoop logs under ${HADOOP_HOME}/logs." >&2
    exit 1
  fi
  sleep 1
done

echo "Local Hadoop is ready: $(hdfs getconf -confKey fs.defaultFS)"
jps
