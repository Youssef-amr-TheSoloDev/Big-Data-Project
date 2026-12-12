#!/usr/bin/env bash
# Source this file to use the Hadoop distribution in ~/distrobox/sandbox.
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export HADOOP_HOME="${HADOOP_HOME:-${HOME}/distrobox/sandbox/hadoop-3.4.1}"
export HADOOP_CONF_DIR="${PROJECT_HADOOP_CONF_DIR:-${PROJECT_ROOT}/config/hadoop}"
export HADOOP_MAPRED_HOME="${HADOOP_MAPRED_HOME:-${HADOOP_HOME}}"
if [[ -z "${JAVA_HOME:-}" ]] && command -v java >/dev/null 2>&1; then
  JAVA_BIN="$(readlink -f "$(command -v java)")"
  export JAVA_HOME="$(dirname "$(dirname "${JAVA_BIN}")")"
fi
export PATH="${HADOOP_HOME}/bin:${HADOOP_HOME}/sbin:${PATH}"
