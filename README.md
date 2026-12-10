
# Performance Testing Framework

![Load Tests](https://img.shields.io/badge/Load_Tests-100%25_Passed-brightgreen)

A performance testing framework built using **k6, Python, FastAPI, Prometheus, Grafana, and Docker** to evaluate application performance under different concurrent user loads.

## Project Overview

This project demonstrates an end-to-end performance testing approach covering load generation, performance measurement, metrics collection, visualization, and automated reporting.

A sample FastAPI application acts as the Application Under Test (AUT). k6 generates concurrent user traffic, Prometheus collects application metrics, and Grafana visualizes performance trends through dashboards.

The framework also integrates **cAdvisor** to monitor Docker container-level resource utilization, including CPU and memory usage. These metrics are collected by Prometheus and visualized through Grafana dashboards, providing visibility into application and container performance during load tests.

Python processes k6 summary JSON files and generates performance reports with charts.

### Project Objectives

- Design and execute performance tests at multiple virtual-user levels.
- Measure throughput, response time, percentiles, and error rates.
- Evaluate application behavior under increasing concurrent load.
- Collect application metrics using Prometheus.
- Build Grafana dashboards for real-time monitoring.
- Generate automated performance reports and charts.
- Identify potential performance bottlenecks and degradation trends.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Reporting automation and result analysis |
| FastAPI | Sample application under test |
| Uvicorn | ASGI application server |
| k6 | Load and performance testing |
| Prometheus | Application metrics collection |
| Grafana | Performance dashboards and visualization |
| cAdvisor | Docker container CPU and memory monitoring |
| Docker Compose | Monitoring infrastructure orchestration |
| Matplotlib | Performance charts and graphs |
| Git | Version control |

## Architecture

```mermaid

flowchart TD
    A[Performance Test Engineer] --> B[k6 Performance Tests]
    B --> C[FastAPI Application]

    C --> D[Application Metrics]
    D --> E[Prometheus]
    F[cAdvisor] --> E
    E --> G[Grafana Dashboard]

    B --> H[JSON Test Results]
    H --> I[validate_results.py]
    I --> J[Performance Report and Charts]

    H --> K[record_history.py]
    K --> L[Performance History CSV]
    L --> M[analyze_history.py]
    M --> N[Regression Report and Historical Charts]

    O[GitHub Actions] --> B

```
### Architecture Workflow

1. k6 generates HTTP traffic against the FastAPI application.
2. FastAPI exposes application metrics through `/metrics`.
3. Prometheus scrapes application metrics at five-second intervals.
4. Grafana queries Prometheus and displays performance metrics.
5. k6 exports test execution summaries as JSON files.
6. Python processes JSON results and generates Markdown reports and charts.
7. `record_history.py` appends performance metrics from each test execution to `results/performance_history.csv`.
8. `analyze_history.py` compares recent executions, identifies potential performance regressions, and generates historical trend charts and a regression report.

## Project Structure

```text
performance-testing-framework/
│
├── .github/
│   └── workflows/
│       └── performance-tests.yml
│
├── app/
│   └── main.py
│
├── tests/
│   └── performance/
│       ├── smoke_test.js
│       ├── load_test.js
│       ├── load_test_10vus.js
│       ├── load_test_25vus.js
│       ├── load_test_50vus.js
│       ├── load_test_100vus.js
│       ├── load_test_250vus.js
│       ├── load_test_500vus.js
│       ├── load_test_750vus.js
│       ├── load_test_1000vus.js
│       ├── mixed_workload.js
│       ├── stress_test.js
│       └── endurance_test.js
│
├── monitoring/
│   └── prometheus/
│       └── prometheus.yml
├── reporting/
│   ├── validate_results.py
│   ├── record_history.py
│   └── analyze_history.py
│
├── results/
│   ├── summary_<vus>vus.json
│   └── performance_history.csv
│
├── reports/
│   ├── performance_report.md
│   ├── throughput_chart.png
│   ├── response_time_chart.png
│   ├── grafana-dashboard.png
│   ├── regression_report.md
│   ├── historical_trends.png
│   └── historical_throughput.png│
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

Install the following tools:

- Python 3.14+ for local development
- GitHub Actions uses Python 3.13
- k6
- Docker Desktop
- Git

**Additional Tools:**
- [Install k6](https://grafana.com/docs/k6/latest/set-up/install-k6/)
- [Install Docker Desktop](https://docs.docker.com/desktop/)

### 1. Clone the Repository

```bash
git clone https://github.com/nitishbr06/performance-testing-framework.git
cd performance-testing-framework
```

### 2. Create Python Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
python -m pip install -r requirements.txt
```
### 4. Start FastAPI Application

```bash
python -m uvicorn app.main:app --reload
```

Application URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

Application metrics:

http://127.0.0.1:8000/metrics

### 5. Start Prometheus and Grafana

Ensure Docker Desktop is running.

```bash
docker compose up -d
```

Verify containers:

```bash
docker compose ps
```

Prometheus:

http://localhost:9090

Grafana:

http://localhost:3000

### 6. Stop Monitoring Services

```bash
docker compose down
```

## Performance Test Strategy

### Test Scenarios

| Test Type | Purpose |
|---|---|
| Smoke Test | Verify application behavior under minimal load |
| Load Test | Evaluate performance under increasing concurrent users |
| Scalability Test | Observe throughput and response-time trends |
| Mixed Workload Test | Execute concurrent GET and POST operations |
| Stress Test | Evaluate behavior under progressively increasing load |
| Endurance Test | Observe behavior under sustained load |

### Load Test Configuration

The framework executes tests at the following virtual-user levels:

**5, 10, 25, 50, 100, 250, 500, 750, and 1000 VUs**

Each load test uses three stages:

1. Ramp-up: Gradually increase virtual users.
2. Steady state: Maintain the target user load.
3. Ramp-down: Gradually stop virtual users.

### Performance Metrics

- **Throughput (RPS):** Number of HTTP requests processed per second.
- **Average Response Time:** Average time taken to process requests.
- **p90 Response Time:** Time within which 90% of requests complete.
- **p95 Response Time:** Time within which 95% of requests complete.
- **Error Rate:** Percentage of failed HTTP requests.
- **Check Success Rate:** Percentage of successful functional validations.

### Performance Thresholds

| Metric | Threshold |
|---|---|
| p95 Response Time | Less than 500 ms |
| HTTP Failure Rate | Less than 1% |
| Check Success Rate | 100% |

### Execute Performance Tests

Run individual tests:

```bash
k6 run tests/performance/smoke_test.js
k6 run tests/performance/load_test.js
k6 run tests/performance/load_test_100vus.js
k6 run tests/performance/load_test_1000vus.js
```

Export test results:

```bash
k6 run --summary-export=results/summary_5vus.json tests/performance/load_test.js
```

## Performance Test Results

The following results were collected from the local FastAPI application using k6.

| Virtual Users (VUs) | Requests | Throughput (RPS) | Avg Response (ms) | p95 Response (ms) | Error Rate | Status |
|--------------------:|---------:|----------------:|------------------:|------------------:|-----------:|:------:|
| 5     | 141    | 4.01   | 1.50 | 3.11  | 0% | PASS |
| 10    | 408    | 8.14   | 1.54 | 2.92  | 0% | PASS |
| 25    | 1,141  | 18.97  | 1.47 | 3.12  | 0% | PASS |
| 50    | 2,277  | 37.65  | 1.59 | 3.41  | 0% | PASS |
| 100   | 4,546  | 75.18  | 1.36 | 3.23  | 0% | PASS |
| 250   | 11,359 | 187.57 | 1.83 | 4.80  | 0% | PASS |
| 500   | 22,692 | 374.55 | 2.78 | 9.98  | 0% | PASS |
| 750   | 33,937 | 559.06 | 4.47 | 20.40 | 0% | PASS |
| 1000  | 45,274 | 746.23 | 5.34 | 26.76 | 0% | PASS |

**Result:** All nine load test executions passed the configured performance thresholds, with 0% HTTP request failures and 100% check success.

**Pass Criteria:**
- p95 response time < 500 ms
- HTTP error rate < 1%
- Check success rate = 100%

### Additional Performance Test Scenarios

#### 1. Mixed Workload Test

Executed concurrent GET `/products` and POST `/orders` requests using 5 virtual users.

| Metric | Result |
|---|---:|
| Total Requests | 282 |
| Throughput | 8.03 RPS |
| Average Response Time | 1.26 ms |
| p95 Response Time | 2.96 ms |
| HTTP Failure Rate | 0% |
| Checks Passed | 100% |

#### 2. Stress Test

Gradually increased the workload from 25 to 500 virtual users to evaluate application behavior under increasing load.

| Metric | Result |
|---|---:|
| Maximum Virtual Users | 500 |
| Total Requests | 25,552 |
| Throughput | 297.42 RPS |
| Average Response Time | 2.85 ms |
| p95 Response Time | 9.88 ms |
| Maximum Response Time | 93.93 ms |
| HTTP Failure Rate | 0% |
| Checks Passed | 100% |

#### 3. Endurance Test

Maintained 25 virtual users for a seven-minute test to observe application stability under sustained load.

| Metric | Result |
|---|---:|
| Virtual Users | 25 |
| Duration | 7 minutes |
| Total Requests | 17,976 |
| Throughput | 42.77 RPS |
| Average Response Time | 2.71 ms |
| p95 Response Time | 7.19 ms |
| HTTP Failure Rate | 0% |
| Checks Passed | 100% |

**Observation:** All three additional scenarios passed their configured performance thresholds. No HTTP failures or interrupted iterations were reported.

**Test Environment Note:** These results were collected on a local machine where the FastAPI application and k6 load generator shared system resources. They represent local test observations, not production capacity guarantees.

### Performance Observations

- Throughput increased consistently as virtual users increased, reaching approximately 746 RPS at 1,000 VUs.
- p95 response time increased at higher load levels, reaching 26.76 ms at 1,000 VUs.
- All executions remained within the configured p95 threshold of 500 ms.
- No HTTP request failures were observed, and all checks passed.
- Results are based on a local test environment where the application and k6 load generator share the same machine.

### Important Test Environment Limitation

The FastAPI application and k6 load generator run on the same MacBook. Therefore, these results represent a controlled local test environment and should not be interpreted as production capacity.

The one-second sleep between iterations also means this is a paced workload rather than an unrestricted maximum-throughput test.

## Performance Charts

### Throughput vs Virtual Users

![Throughput Chart](reports/throughput_chart.png)

The chart illustrates how request throughput changes as concurrent virtual users increase.

### Response Time vs Virtual Users

![Response Time Chart](reports/response_time_chart.png)

The chart illustrates average and p95 response-time trends across different load levels.

**Historical Performance Charts:**

In addition to the current execution charts, the framework generates historical charts to compare performance across multiple test runs:

- `historical_trends.png` — Tracks p95 response-time changes across executions.
- `historical_throughput.png` — Tracks throughput changes across executions.

These charts help identify performance trends and potential regressions over time.

### Historical Performance Visualization

**Historical p95 Response-Time Trends**

![Historical Response-Time Trends](reports/historical_trends.png)

**Historical Throughput Trends**

![Historical Throughput Trends](reports/historical_throughput.png)

## Monitoring and Observability

The framework uses Prometheus and Grafana to monitor application behavior during performance tests.

### Prometheus

Prometheus collects FastAPI application metrics through the `/metrics` endpoint.

Scrape interval: 5 seconds.

Key metrics include:

- HTTP request count
- HTTP request duration
- HTTP request and response sizes
- Python garbage collection metrics
- Python runtime information

### Grafana Performance Dashboard

The Grafana dashboard provides real-time visibility into application
performance and container resource utilization.

It includes:

- Total HTTP Requests
- Request Rate (RPS)
- Average Response Time
- 95th Percentile Response Time
- HTTP Requests by Status Code
- Container CPU Usage
- Container Memory Usage

![Grafana Performance Dashboard](reports/grafana-dashboard.png)

### Monitoring Workflow

1. Start FastAPI.
2. Start Prometheus and Grafana using Docker Compose.
3. Configure Prometheus as the Grafana data source.
4. Open the Grafana dashboard.
5. Execute k6 performance tests.
6. Observe application metrics and performance trends in Grafana.

## Automated Reporting

The framework includes Python-based reporting utilities that process k6 JSON summary files, validate performance thresholds, maintain historical execution records, and detect potential performance regressions.

### 1. Generate Performance Report

After exporting the k6 summary files, run:

```bash
python reporting/validate_results.py
```

### 2. Historical Performance Tracking

The framework maintains historical performance metrics across multiple test executions using CSV-based storage.

Record a new execution after refreshing the k6 summary JSON files:

```bash
python reporting/record_history.py
```

The history includes:

- Unique execution ID and UTC timestamp.
- Virtual users (VUs) and total requests.
- Throughput (requests per second).
- Average and p95 response time.
- HTTP error rate and functional check success rate.

Historical data is stored in:

`results/performance_history.csv`

**Execution Notes:**
- Generate all nine load-test summary JSON files before recording a new execution.
- Each recording creates a unique execution ID grouping the nine load levels.
- At least two recorded executions are required for meaningful historical comparison.
- Run `record_history.py` only once per fresh batch to avoid recording duplicate measurements.
- Historical records are currently maintained locally in CSV format and are not yet persisted across GitHub Actions runs.

### 3. Historical Trend Analysis and Regression Detection

Analyze historical executions and identify potential performance regressions:

```bash
python reporting/analyze_history.py
```

The analysis compares the latest execution against the previous execution at each load level.

Configured regression thresholds:

- p95 response-time increase greater than 20%.
- Throughput reduction greater than 20%.
- HTTP error rate greater than 1%.
- Functional check success rate below 100%.

The analysis generates:

- `reports/regression_report.md` — Historical execution summary and potential regression findings.
- `reports/historical_trends.png` — Historical p95 response-time trends.
- `reports/historical_throughput.png` — Historical throughput trends.

Regression findings are reported as potential regressions and should be investigated before concluding that an application defect exists.

### 4. Generated Performance Artifacts

The reporting utilities generate:

- `reports/performance_report.md` — Consolidated performance results and threshold status.
- `reports/throughput_chart.png` — Throughput visualization.
- `reports/response_time_chart.png` — Response-time visualization.
- `reports/regression_report.md` — Historical performance analysis and regression findings.
- `reports/historical_trends.png` — Historical p95 response-time chart.
- `reports/historical_throughput.png` — Historical throughput chart.

### 5. Automated Validation

The reporting utilities independently evaluate:

- p95 response time against the configured threshold.
- HTTP failure rate against the configured threshold.
- Functional check success rate.
- Historical p95 response-time degradation.
- Historical throughput reduction.

The framework generates PASS/FAIL status for individual load levels and reports potential regressions across comparable executions.

## CI/CD Integration – GitHub Actions

The framework integrates GitHub Actions to automate performance test execution.

### Workflow Triggers

- Push to the main branch.
- Pull requests targeting the main branch.
- Manual execution through GitHub Actions.

### Pipeline Execution

1. Checkout the repository.
2. Set up Python 3.13.
3. Install Python dependencies.
4. Set up k6.
5. Start the FastAPI application.
6. Verify application health.
7. Execute the k6 smoke test.
8. Execute the k6 load test.
9. Upload test execution summaries as GitHub Actions artifacts.

### Test Execution Scope

The CI pipeline executes lightweight smoke and load tests.

Stress and endurance tests are executed separately to avoid running heavier workloads on every code change.

### Test Artifacts

The workflow uploads:

- `ci-smoke-summary.json`
- `ci-load-summary.json`

Artifacts are retained for 14 days.

GitHub Actions workflow:

`.github/workflows/performance-tests.yml`

[View GitHub Actions Pipeline](https://github.com/nitishbr06/performance-testing-framework/actions)

**Historical Tracking Limitation:**

Historical performance tracking currently uses local CSV-based storage (`results/performance_history.csv`). GitHub Actions uploads individual test summaries as workflow artifacts, but persistent historical comparison across CI executions has not yet been implemented.

## Limitations

- The FastAPI application uses in-memory data rather than a persistent database.
- The application and k6 load generator run on the same MacBook, so results are specific to the local test environment.
- Baseline load tests primarily exercise the GET `/products` endpoint; mixed workload testing additionally covers GET `/products` and POST `/orders`.
- Each k6 iteration includes a one-second sleep, creating a paced workload rather than an unrestricted maximum-throughput test.
- cAdvisor monitors container-level CPU and memory utilization; comprehensive host-level macOS monitoring is not included.
- The GitHub Actions pipeline executes smoke and lightweight load tests. Stress and endurance tests remain separate executions.
- Results should not be interpreted as production capacity benchmarks.

## Future Enhancements

- Add spike testing to evaluate application behavior during sudden traffic surges.
- Introduce database-backed application scenarios for more realistic testing.
- Add configurable performance thresholds for different environments.
- Explore distributed load generation to simulate larger workloads.
- Extend infrastructure monitoring with host-level resource metrics.

## Conclusion

This project demonstrates an end-to-end performance testing framework covering load generation, stress and endurance testing, application monitoring, historical performance analysis, automated reporting, regression detection, and CI/CD execution.

Using k6, FastAPI, Prometheus, Grafana, cAdvisor, Python, and GitHub Actions, the framework provides a structured approach to evaluating application behavior across different workload levels.

The implementation demonstrates the ability to:
- Design and execute load, stress, endurance, and mixed-workload tests.
- Monitor application metrics and container resource utilization.
- Validate response times, throughput, HTTP error rates, and functional checks against defined thresholds.
- Generate automated performance reports and visualizations.
- Maintain historical execution records and identify potential performance regressions.
- Integrate smoke and lightweight load tests into a GitHub Actions pipeline.

The framework also highlights practical considerations such as test-environment resource constraints and the importance of comparing repeatable executions before drawing performance conclusions.

Future enhancements could include database-backed workloads, spike testing, distributed load generation, persistent CI-based historical tracking, and deeper infrastructure monitoring.

## Author

**Nitish Bharadwaj R**

Senior QA Engineer | Performance Testing | API & Automation Testing | AI Voice & Chatbot Evaluation

GitHub: https://github.com/nitishbr06