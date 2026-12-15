# Integration Test Results

Actual `scripts/run_integration_tests.py` workflows all passed:

- Enterprise risk: **31 passed**
- Compliance: **29 passed**
- Internal audit: **15 passed**
- Vendor risk: **34 passed**
- Incident response: **15 passed**
- Business continuity: **5 passed**
- Disaster recovery: **7 passed**
- Executive reporting: **6 passed**

All 17 Streamlit pages rendered without AppTest exceptions and the local endpoint returned HTTP 200. PDF, XLSX, CSV, JSON and Markdown report generation completed.

Detailed machine-readable evidence: `reports/generated/integration_test_results.json`.
