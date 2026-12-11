#!/usr/bin/env sh
set -eu

PROJECT_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
PYTHON_ENV="${SPARK_NOTEBOOK_ENV:-$HOME/.cache/spark-notebook-venv}"
JAVA_ENV="${SPARK_JAVA_HOME:-$HOME/.cache/spark-java-runtime}"

if [ ! -x "$PYTHON_ENV/bin/jupyter" ]; then
    echo "Notebook environment not found at $PYTHON_ENV. See the spark-env instructions in README.md." >&2
    exit 1
fi
if [ ! -x "$JAVA_ENV/bin/java" ]; then
    echo "Java runtime not found at $JAVA_ENV. See the spark-env instructions in README.md." >&2
    exit 1
fi

exec /usr/bin/flatpak-spawn --host toolbox run -c spark-env env \
    JAVA_HOME="$JAVA_ENV" \
    SPARK_HOME=/opt/spark \
    PYTHONPATH=/opt/spark/python/lib/pyspark.zip:/opt/spark/python/lib/py4j-0.10.9.9-src.zip \
    SPARK_LOCAL_IP=127.0.0.1 \
    SPARK_MASTER='local[*]' \
    HADOOP_HOME= \
    HADOOP_CONF_DIR= \
    "$PYTHON_ENV/bin/jupyter" lab \
    --notebook-dir "$PROJECT_ROOT" \
    --no-browser --ip 0.0.0.0 --port 8888
