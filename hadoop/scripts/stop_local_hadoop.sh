#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
source "${REPO_ROOT}/config/hadoop_env.sh"

yarn --daemon stop nodemanager
yarn --daemon stop resourcemanager
hdfs --daemon stop datanode
hdfs --daemon stop namenode
echo "Stopped the project-local Hadoop daemons. HDFS data remains under ${HOME}/.local/share/hadoop/big-data-project."
