"""Issue #8: turn Hadoop benchmark logs into one JSON results file.

Reads, per size and repetition: the `time -v` capture, the streaming job
log, and the retrieved TSV output. Writes medians per size to
logs/terminal/issue_08_hadoop_results.json (used by notebook 05).
"""

import json
import re
import statistics
from pathlib import Path

ROOT = Path.cwd()
LOG_DIR = ROOT / "logs" / "terminal"
OUTPUT_DIR = Path.home() / "issue08-hadoop-outputs"
RESULTS_PATH = LOG_DIR / "issue_08_hadoop_results.json"
SIZES = {"100k": 100_000, "500k": 500_000, "full": 1_296_675}
REPS = (1, 2, 3)


def find(pattern, text):
    """First regex group in text, or None."""
    match = re.search(pattern, text)
    return match.group(1) if match else None


def to_seconds(clock):
    """GNU time elapsed '0:23.45' -> seconds."""
    total = 0.0
    for part in clock.split(":"):
        total = total * 60 + float(part)
    return total


def parse_time_file(path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    elapsed = find(r"Elapsed \(wall clock\) time.*: (\S+)", text)
    max_rss_kb = find(r"Maximum resident set size \(kbytes\): (\d+)", text)
    return {
        "wall_s": round(to_seconds(elapsed), 4) if elapsed else None,
        "percent_cpu": find(r"Percent of CPU this job got: (\d+)%", text),
        "max_rss_mb": round(int(max_rss_kb) / 1024, 1) if max_rss_kb else None,
        "user_s": find(r"User time \(seconds\): (\S+)", text),
        "sys_s": find(r"System time \(seconds\): (\S+)", text),
    }


def parse_job_log(path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    return {
        "map_input_records": find(r"Map input records=(\d+)", text),
        "combine_output_records": find(r"Combine output records=(\d+)", text),
        "reduce_input_groups": find(r"Reduce input groups=(\d+)", text),
        "job_cpu_time_ms": find(r"CPU time spent \(ms\)=(\d+)", text),
        "map_total_ms": find(r"Total time spent by all maps in occupied slots \(ms\)=(\d+)", text),
        "reduce_total_ms": find(r"Total time spent by all reduces in occupied slots \(ms\)=(\d+)", text),
        "peak_map_memory_bytes": find(r"Peak Map Physical memory \(bytes\)=(\d+)", text),
        "peak_reduce_memory_bytes": find(r"Peak Reduce Physical memory \(bytes\)=(\d+)", text),
        "job_completed_successfully": "completed successfully" in text,
    }


def parse_all_row(path):
    """Dataset-wide totals from a retrieved TSV ('ALL' key row)."""
    for line in path.read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        if fields and fields[0] == "ALL":
            return {
                "transaction_count": int(fields[1]),
                "fraud_count": int(fields[2]),
                "total_amount": float(fields[4]),
            }
    return None


def latest_output(label, rep):
    outputs = sorted(OUTPUT_DIR.glob(f"{label}_rep{rep}_*.tsv"), key=lambda p: p.stat().st_mtime)
    return outputs[-1] if outputs else None


def collect_records():
    records = []
    for label, rows in SIZES.items():
        for rep in REPS:
            time_path = LOG_DIR / f"issue_08_hadoop_{label}_rep{rep}_time.txt"
            log_path = LOG_DIR / f"issue_08_hadoop_{label}_rep{rep}.txt"
            if not time_path.is_file() or not log_path.is_file():
                continue
            output_path = latest_output(label, rep)
            record = {
                "engine": "hadoop_streaming",
                "size_label": label,
                "input_rows": rows,
                "rep": rep,
                "log_file": str(log_path.relative_to(ROOT)),
                "time_file": str(time_path.relative_to(ROOT)),
                "output_file": output_path.name if output_path else None,
                "totals": parse_all_row(output_path) if output_path else None,
            }
            record.update(parse_time_file(time_path))
            record.update(parse_job_log(log_path))
            records.append(record)
    return records


def summarize(records):
    summary = []
    for label, rows in SIZES.items():
        walls = [r["wall_s"] for r in records if r["size_label"] == label and r["wall_s"]]
        if walls:
            summary.append({
                "size_label": label,
                "input_rows": rows,
                "median_wall_s": round(statistics.median(walls), 4),
                "min_wall_s": round(min(walls), 4),
                "max_wall_s": round(max(walls), 4),
                "reps": len(walls),
            })
    return summary


def main():
    records = collect_records()
    if not records:
        raise SystemExit("No benchmark rep files found under logs/terminal/.")

    # Every rep must reproduce the expected row count for its size.
    for record in records:
        totals = record["totals"]
        if totals is None or totals["transaction_count"] != record["input_rows"]:
            raise SystemExit(f"Totals mismatch: {record['size_label']} rep{record['rep']} -> {totals}")

    summary = summarize(records)
    payload = {"records": records, "summary": summary}
    RESULTS_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote {RESULTS_PATH}")
    for row in summary:
        print(row)


if __name__ == "__main__":
    main()
