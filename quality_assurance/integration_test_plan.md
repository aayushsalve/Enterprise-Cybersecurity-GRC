# Integration Test Plan

## Scope

Eight end-to-end workflows use the Phase 1-11 simulated datasets and existing tests:

1. Asset → enterprise risk → control mapping → residual risk → dashboard/report.
2. Control → applicability → implementation → evidence → gap → dashboard/report.
3. Audit planning → checklist → evidence → finding → CAPA → report.
4. Vendor registration → classification/questionnaire → risk → contract/monitoring → report.
5. Incident → severity → evidence/timeline → notification analysis → CAPA → report.
6. Process → BIA → dependencies → recovery objective → exercise → dashboard.
7. Asset → recovery objective → backup → DR test → validation/report.
8. Source data → validation → metrics → filtering/exports → executive PDF/XLSX/JSON.

## Method

Run focused pytest suites, consolidated validators, report generation, Streamlit AppTest and local HTTP smoke tests. Live response or regulatory actions are explicitly out of scope.
