
import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt

HISTORY_FILE = Path("results/performance_history.csv")
REPORT_DIR = Path("reports")

# Regression thresholds
P95_DEGRADATION_THRESHOLD = 20.0
THROUGHPUT_DROP_THRESHOLD = 20.0
ERROR_RATE_THRESHOLD = 0.01
CHECK_SUCCESS_THRESHOLD = 1.0


def load_history():
    if not HISTORY_FILE.exists():
        raise FileNotFoundError(
            f"History file not found: {HISTORY_FILE}"
        )

    with open(HISTORY_FILE, newline="") as file:
        records = list(csv.DictReader(file))

    if not records:
        raise ValueError("No historical records found.")

    for record in records:
        for field in [
            "vus",
            "throughput",
            "p95_response_ms",
            "error_rate",
            "check_rate",
        ]:
            record[field] = float(record[field])

    return records


def get_run_order(records):
    timestamps = {}

    for record in records:
        run_id = record["run_id"]
        timestamp = datetime.fromisoformat(record["timestamp"])
        timestamps[run_id] = timestamp

    return sorted(timestamps, key=timestamps.get)


def compare_runs(records):
    grouped = defaultdict(list)

    for record in records:
        grouped[record["vus"]].append(record)

    regressions = []

    for vus, runs in grouped.items():
        runs.sort(key=lambda item: item["timestamp"])

        if len(runs) < 2:
            continue

        previous = runs[-2]
        current = runs[-1]

        p95_change = (
            (current["p95_response_ms"] -
             previous["p95_response_ms"])
            / previous["p95_response_ms"] * 100
            if previous["p95_response_ms"] > 0 else 0
        )

        throughput_change = (
            (current["throughput"] -
             previous["throughput"])
            / previous["throughput"] * 100
            if previous["throughput"] > 0 else 0
        )

        if p95_change > P95_DEGRADATION_THRESHOLD:
            regressions.append(
                f"{vus} VUs: p95 response time increased "
                f"by {p95_change:.2f}%."
            )

        if throughput_change < -THROUGHPUT_DROP_THRESHOLD:
            regressions.append(
                f"{vus} VUs: throughput decreased "
                f"by {abs(throughput_change):.2f}%."
            )

        if current["error_rate"] > ERROR_RATE_THRESHOLD:
            regressions.append(
                f"{vus} VUs: HTTP error rate exceeded 1%."
            )

        if current["check_rate"] < CHECK_SUCCESS_THRESHOLD:
            regressions.append(
                f"{vus} VUs: check success rate fell below 100%."
            )

    return regressions


def generate_charts(records):
    REPORT_DIR.mkdir(exist_ok=True)

    grouped = defaultdict(list)

    for record in records:
        grouped[record["vus"]].append(record)

    vus_levels = sorted(grouped)

    # Plot p95 response time across executions.
    plt.figure(figsize=(10, 5))

    for vus in vus_levels:
        runs = sorted(
            grouped[vus],
            key=lambda item: item["timestamp"]
        )

        plt.plot(
            range(1, len(runs) + 1),
            [r["p95_response_ms"] for r in runs],
            marker="o",
            label=f"{int(vus)} VUs"
        )

    plt.title("Historical p95 Response Time")
    plt.xlabel("Execution Number")
    plt.ylabel("p95 Response Time (ms)")
    plt.xticks(range(1, max(
        len(grouped[vus]) for vus in vus_levels
    ) + 1))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        REPORT_DIR / "historical_trends.png",
        dpi=150
    )
    plt.close()

    # Plot throughput across executions.
    plt.figure(figsize=(10, 5))

    for vus in vus_levels:
        runs = sorted(
            grouped[vus],
            key=lambda item: item["timestamp"]
        )

        plt.plot(
            range(1, len(runs) + 1),
            [r["throughput"] for r in runs],
            marker="o",
            label=f"{int(vus)} VUs"
        )

    plt.title("Historical Throughput")
    plt.xlabel("Execution Number")
    plt.ylabel("Throughput (RPS)")
    plt.xticks(range(1, max(
        len(grouped[vus]) for vus in vus_levels
    ) + 1))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        REPORT_DIR / "historical_throughput.png",
        dpi=150
    )
    plt.close()


def generate_report(records, regressions):
    REPORT_DIR.mkdir(exist_ok=True)

    run_order = get_run_order(records)
    report_path = REPORT_DIR / "regression_report.md"

    with open(report_path, "w") as file:
        file.write("# Historical Performance Analysis\n\n")

        file.write("## Execution History\n\n")
        file.write(f"- Total executions: {len(run_order)}\n")
        file.write(f"- Load levels per execution: {len(set(r['vus'] for r in records))}\n\n")

        file.write("## Regression Detection\n\n")

        if regressions:
            file.write("### Potential Regressions Detected\n\n")
            for regression in regressions:
                file.write(f"- {regression}\n")
        else:
            file.write(
                "No regressions detected by the configured "
                "checks, or insufficient comparable executions "
                "are available.\n"
            )

        file.write("\n## Regression Thresholds\n\n")
        file.write(
            f"- p95 response-time increase: > "
            f"{P95_DEGRADATION_THRESHOLD}%\n"
        )
        file.write(
            f"- Throughput reduction: > "
            f"{THROUGHPUT_DROP_THRESHOLD}%\n"
        )
        file.write("- HTTP error rate: > 1%\n")
        file.write("- Check success rate: < 100%\n")

        file.write("\n## Historical Charts\n\n")
        file.write(
            "![Historical p95 Response Time]"
            "(historical_trends.png)\n\n"
        )
        file.write(
            "![Historical Throughput]"
            "(historical_throughput.png)\n"
        )

    print(f"Report generated: {report_path}")


def main():
    records = load_history()
    regressions = compare_runs(records)

    generate_charts(records)
    generate_report(records, regressions)

    print("\nHistorical Performance Analysis")
    print("--------------------------------")

    if regressions:
        print("Potential regressions detected:")
        for regression in regressions:
            print(f"- {regression}")
    else:
        print(
            "No regressions detected by configured checks, "
            "or insufficient comparable executions."
        )

    print("\nCharts generated:")
    print("- reports/historical_trends.png")
    print("- reports/historical_throughput.png")


if __name__ == "__main__":
    main()
