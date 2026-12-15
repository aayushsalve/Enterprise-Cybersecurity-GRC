# Performance Test Report

## Environment

Windows local environment, Python 3.12.10. Results are local single-machine observations, not enterprise-scale benchmarks.

## Actual Results

| Operation | Mean seconds |
| --- | ---: |
| Load real project datasets | 0.2209 |
| Validate real datasets | 0.0954 |
| Calculate executive metrics | 0.0221 |
| Aggregate risk heatmap | 0.0030 |
| Parse 1,000 synthetic records | 0.0015 |
| Aggregate 1,000-row heatmap | 0.0029 |
| Parse 10,000 synthetic records | 0.0033 |
| Aggregate 10,000-row heatmap | 0.0034 |
| Generate JSON executive report | 0.0354 |
| Generate PDF executive report | 0.1048 |

The live Streamlit endpoint returned HTTP 200. AppTest rendered all 17 pages. Synthetic fixtures were temporary and not added to source registers.

## Observations

Performance is adequate for the current file-backed project. Larger production workloads require pagination, a database, indexed queries, background jobs and formal load testing.
