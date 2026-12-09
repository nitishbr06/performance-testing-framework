
# Performance Testing Framework

A performance testing framework built using **k6, Python, FastAPI, Prometheus, Grafana, and Docker** to evaluate application performance under different concurrent user loads.

## Project Overview

This project demonstrates an end-to-end performance testing approach covering load generation, performance measurement, metrics collection, visualization, and automated reporting.

A sample FastAPI application acts as the Application Under Test (AUT). k6 generates concurrent user traffic, Prometheus collects application metrics, and Grafana visualizes performance trends through dashboards.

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
| Docker Compose | Monitoring infrastructure orchestration |
| Matplotlib | Performance charts and graphs |
| Git | Version control |

## Architecture

```mermaid
flowchart TD
    A[Performance Tester] --> B[k6 Load Generator]
    B --> C[FastAPI Application]
    C --> D[Application Metrics]
    D --> E[Prometheus]
    E --> F[Grafana Dashboard]

    B --> G[k6 JSON Summary]
    G --> H[Python Reporting Script]
    H --> I[Performance Report]
    H --> J[Throughput Chart]
    H --> K[Response Time Chart]
```

## Project Structure

```text
performance-testing-framework/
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
│       └── load_test_1000vus.js
│
├── monitoring/
│   └── prometheus/
│       └── prometheus.yml
│
├── reporting/
│   └── validate_results.py
│
├── results/
│   └── summary_<vus>.json
│
├── reports/
│   ├── performance_report.md
│   ├── throughput_chart.png
│   └── response_time_chart.png
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

Install the following tools:

- Python 3.14+
- k6
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd performance-testing-framework
```

### 2. Create Python Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python Dependencies

```python -m pip install -r requirements.txt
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
| Scalability Test | Observe throughput and response-time trends as load increases |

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

| VUs | Total Requests | Throughput (RPS) | Avg Response (ms) | p95 (ms) | Error Rate | Status |
|---:|---:|---:|---:|---:|---:|---|
| 5 | 141 | 4.01 | 1.90 | 3.87 | 0% | PASS |
| 10 | 409 | 8.14 | 1.61 | 2.88 | 0% | PASS |
| 25 | 1141 | 18.96 | 1.49 | 3.44 | 0% | PASS |
| 50 | 2275 | 37.62 | 2.04 | 4.76 | 0% | PASS |
| 100 | 4542 | 75.11 | 1.92 | 4.84 | 0% | PASS |
| 250 | 11351 | 187.55 | 2.03 | 5.11 | 0% | PASS |
| 500 | 22694 | 374.96 | 1.96 | 4.88 | 0% | PASS |
| 750 | 34041 | 561.91 | 2.08 | 4.79 | 0% | PASS |
| 1000 | 45386 | 749.86 | 2.30 | 5.81 | 0% | PASS |

### Performance Observations

- All nine load levels passed the configured performance thresholds.
- HTTP failure rate remained at 0%.
- Functional checks maintained a 100% success rate.
- Throughput increased as virtual-user load increased.
- p95 response time remained below the configured 500 ms threshold.
- No clear performance degradation point was observed up to 1000 VUs under this workload.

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

### Grafana Dashboard

The Grafana dashboard contains five monitoring panels:

1. Total HTTP Requests
2. Request Rate (RPS)
3. Average Response Time (ms)
4. 95th Percentile Response Time (p95)
5. HTTP Requests by Status Code

### Monitoring Workflow

1. Start FastAPI.
2. Start Prometheus and Grafana using Docker Compose.
3. Configure Prometheus as the Grafana data source.
4. Open the Grafana dashboard.
5. Execute k6 performance tests.
6. Observe application metrics and performance trends in Grafana.

## Automated Reporting

The framework includes a Python reporting utility that processes k6 JSON summary files and generates consolidated performance reports.

### Generate Performance Report

After exporting the k6 summary files, run:

```bash
python reporting/validate_results.py
```

### Generated Artifacts

The reporting script generates:

- `reports/performance_report.md` — Consolidated performance results and threshold status.
- `reports/throughput_chart.png` — Throughput visualization.
- `reports/response_time_chart.png` — Response-time visualization.

### Automated Validation

The reporting utility independently evaluates:

- p95 response time against the configured threshold.
- HTTP failure rate against the configured threshold.
- Functional check success rate.

It generates PASS/FAIL status for each load level and an overall execution summary.

## Limitations

- The FastAPI application uses in-memory data rather than a persistent database.
- The application and k6 load generator run on the same MacBook.
- The current workload tests the GET `/products` endpoint.
- Each k6 iteration includes a one-second sleep, creating a paced workload.
- Results represent a local test environment and cannot be treated as production capacity benchmarks.
- Grafana and Prometheus currently monitor application metrics; host-level infrastructure monitoring can be expanded.

## Future Enhancements

- Add database-backed application scenarios.
- Introduce realistic mixed workloads covering GET and POST requests.
- Implement stress, spike, and endurance testing.
- Add CPU, memory, and container resource monitoring.
- Integrate performance tests into GitHub Actions.
- Add configurable performance thresholds by environment.
- Compare performance trends across multiple test executions.

### Architecture Workflow

1. k6 generates HTTP traffic against the FastAPI application.
2. FastAPI exposes application metrics through `/metrics`.
3. Prometheus scrapes application metrics at five-second intervals.
4. Grafana queries Prometheus and displays performance metrics.
5. k6 exports test execution summaries as JSON files.
6. Python processes JSON results and generates Markdown reports and charts.
