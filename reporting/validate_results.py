
import json
from pathlib import Path

import matplotlib.pyplot as plt

RESULTS_DIR = Path("results")
REPORT_DIR = Path("reports")

# Performance thresholds
P95_THRESHOLD_MS = 500
ERROR_RATE_THRESHOLD = 0.01
CHECK_SUCCESS_THRESHOLD = 1.0

# Load levels to process
LOAD_LEVELS = [5, 10, 25, 50, 100, 250, 500, 750, 1000]


def load_summary(vus):
    file_path = RESULTS_DIR / f"summary_{vus}vus.json"

    with open(file_path, "r") as file:
        return json.load(file)


def extract_metrics(data, vus):
    metrics = data["metrics"]

    requests = metrics["http_reqs"]["count"]
    throughput = metrics["http_reqs"]["rate"]

    avg_response = metrics["http_req_duration"]["avg"]
    p95_response = metrics["http_req_duration"]["p(95)"]

    error_rate = metrics["http_req_failed"]["value"]
    check_rate = metrics["checks"]["value"]

    passed = (
        p95_response < P95_THRESHOLD_MS
        and error_rate < ERROR_RATE_THRESHOLD
        and check_rate == CHECK_SUCCESS_THRESHOLD
    )

    return {
        "vus": vus,
        "requests": requests,
        "throughput": throughput,
        "avg_response": avg_response,
        "p95_response": p95_response,
        "error_rate": error_rate,
        "check_rate": check_rate,
        "status": "PASS" if passed else "FAIL",
    }


def generate_charts(results):
    REPORT_DIR.mkdir(exist_ok=True)

    vus = [r["vus"] for r in results]
    throughput = [r["throughput"] for r in results]
    p95_response = [r["p95_response"] for r in results]

    # Chart 1: Throughput
    plt.figure(figsize=(10, 5))
    plt.plot(vus, throughput, marker="o")
    plt.title("Throughput vs Virtual Users")
    plt.xlabel("Virtual Users (VUs)")
    plt.ylabel("Requests Per Second (RPS)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "throughput_chart.png", dpi=150)
    plt.close()

    # Chart 2: Response time
    plt.figure(figsize=(10, 5))
    plt.plot(vus, p95_response, marker="o")
    plt.title("p95 Response Time vs Virtual Users")
    plt.xlabel("Virtual Users (VUs)")
    plt.ylabel("p95 Response Time (ms)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "response_time_chart.png", dpi=150)
    plt.close()

    print("Charts generated:")
    print("- reports/throughput_chart.png")
    print("- reports/response_time_chart.png")


def generate_report(results):
    REPORT_DIR.mkdir(exist_ok=True)

    report_path = REPORT_DIR / "performance_report.md"

    with open(report_path, "w") as file:
        file.write("# Performance Test Report\n\n")

        file.write("## Test Configuration\n\n")
        file.write("- Application: FastAPI\n")
        file.write("- Load generator: k6\n")
        file.write("- Endpoint: GET /products\n")
        file.write("- Test levels: 5 to 1000 VUs\n")
        file.write("- Think time: 1 second per iteration\n\n")

        file.write("## Performance Results\n\n")

        file.write(
            "| VUs | Requests | RPS | Avg (ms) | "
            "p95 (ms) | Error Rate | Checks | Status |\n"
        )
        file.write(
            "|---:|---:|---:|---:|---:|---:|---:|---|\n"
        )

        for result in results:
            file.write(
                f"| {result['vus']} "
                f"| {result['requests']} "
                f"| {result['throughput']:.2f} "
                f"| {result['avg_response']:.2f} "
                f"| {result['p95_response']:.2f} "
                f"| {result['error_rate'] * 100:.2f}% "
                f"| {result['check_rate'] * 100:.2f}% "
                f"| {result['status']} |\n"
            )

        passed = sum(r["status"] == "PASS" for r in results)
        failed = len(results) - passed

        file.write("\n## Summary\n\n")
        file.write(f"- Total test levels: {len(results)}\n")
        file.write(f"- Passed: {passed}\n")
        file.write(f"- Failed: {failed}\n")
        file.write(f"- Overall status: {'PASS' if failed == 0 else 'FAIL'}\n")

        file.write("\n## Thresholds\n\n")
        file.write(f"- p95 response time: < {P95_THRESHOLD_MS} ms\n")
        file.write(f"- HTTP failure rate: < {ERROR_RATE_THRESHOLD * 100}%\n")
        file.write("- Check success rate: 100%\n")

        file.write("\n## Performance Charts\n\n")
        file.write("### Throughput\n\n")
        file.write("![Throughput vs Virtual Users](throughput_chart.png)\n\n")
        file.write("### Response Time\n\n")
        file.write("![p95 Response Time vs Virtual Users](response_time_chart.png)\n")

    print(f"\nReport generated: {report_path}")


def main():
    results = []

    for vus in LOAD_LEVELS:
        data = load_summary(vus)
        results.append(extract_metrics(data, vus))

    generate_charts(results)
    generate_report(results)

    print("\nPerformance Test Summary")
    print("------------------------")

    for result in results:
        print(
            f"{result['vus']:>4} VUs | "
            f"{result['throughput']:>8.2f} RPS | "
            f"p95: {result['p95_response']:>7.2f} ms | "
            f"{result['status']}"
        )


if __name__ == "__main__":
    main()
