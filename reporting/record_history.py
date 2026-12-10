
import csv
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

RESULTS_DIR = Path("results")
HISTORY_FILE = RESULTS_DIR / "performance_history.csv"

LOAD_LEVELS = [5, 10, 25, 50, 100, 250, 500, 750, 1000]

FIELDS = [
    "run_id",
    "timestamp",
    "vus",
    "requests",
    "throughput",
    "avg_response_ms",
    "p95_response_ms",
    "error_rate",
    "check_rate",
]


def load_summary(vus):
    file_path = RESULTS_DIR / f"summary_{vus}vus.json"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing result file: {file_path}"
        )

    with open(file_path, "r") as file:
        return json.load(file)


def extract_metrics(data, vus, run_id, timestamp):
    metrics = data["metrics"]

    return {
        "run_id": run_id,
        "timestamp": timestamp,
        "vus": vus,
        "requests": metrics["http_reqs"]["count"],
        "throughput": round(metrics["http_reqs"]["rate"], 4),
        "avg_response_ms": round(
            metrics["http_req_duration"]["avg"], 4
        ),
        "p95_response_ms": round(
            metrics["http_req_duration"]["p(95)"], 4
        ),
        "error_rate": round(
            metrics["http_req_failed"]["value"], 6
        ),
        "check_rate": round(
            metrics["checks"]["value"], 6
        ),
    }


def save_history(records):
    RESULTS_DIR.mkdir(exist_ok=True)

    file_exists = HISTORY_FILE.exists()

    with open(HISTORY_FILE, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if not file_exists:
            writer.writeheader()

        writer.writerows(records)


def main():
    run_id = str(uuid.uuid4())[:8]

    timestamp = datetime.now(timezone.utc).isoformat(
        timespec="seconds"
    )

    records = []

    for vus in LOAD_LEVELS:
        data = load_summary(vus)

        records.append(
            extract_metrics(data, vus, run_id, timestamp)
        )

    save_history(records)

    print("\nHistorical Performance Data Saved")
    print("----------------------------------")
    print(f"Run ID: {run_id}")
    print(f"Timestamp: {timestamp}")
    print(f"Test levels recorded: {len(records)}")
    print(f"History file: {HISTORY_FILE}")


if __name__ == "__main__":
    main()
