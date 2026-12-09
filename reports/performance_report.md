# Performance Test Report

## Test Configuration

- Application: FastAPI
- Load generator: k6
- Endpoint: GET /products
- Test levels: 5 to 1000 VUs
- Think time: 1 second per iteration

## Performance Results

| VUs | Requests | RPS | Avg (ms) | p95 (ms) | Error Rate | Checks | Status |
|---:|---:|---:|---:|---:|---:|---:|---|
| 5 | 141 | 4.01 | 1.90 | 3.87 | 0.00% | 100.00% | PASS |
| 10 | 409 | 8.14 | 1.61 | 2.88 | 0.00% | 100.00% | PASS |
| 25 | 1141 | 18.96 | 1.49 | 3.44 | 0.00% | 100.00% | PASS |
| 50 | 2275 | 37.62 | 2.04 | 4.76 | 0.00% | 100.00% | PASS |
| 100 | 4542 | 75.11 | 1.92 | 4.84 | 0.00% | 100.00% | PASS |
| 250 | 11351 | 187.55 | 2.03 | 5.11 | 0.00% | 100.00% | PASS |
| 500 | 22694 | 374.96 | 1.96 | 4.88 | 0.00% | 100.00% | PASS |
| 750 | 34041 | 561.91 | 2.08 | 4.79 | 0.00% | 100.00% | PASS |
| 1000 | 45386 | 749.86 | 2.30 | 5.81 | 0.00% | 100.00% | PASS |

## Summary

- Total test levels: 9
- Passed: 9
- Failed: 0
- Overall status: PASS

## Thresholds

- p95 response time: < 500 ms
- HTTP failure rate: < 1.0%
- Check success rate: 100%

## Performance Charts

### Throughput

![Throughput vs Virtual Users](throughput_chart.png)

### Response Time

![p95 Response Time vs Virtual Users](response_time_chart.png)
