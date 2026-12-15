# Final Project Report

## 1. Abstract

This report summarizes the complete educational Enterprise Cybersecurity GRC Assessment & Management Framework for the fictional XYZ Technologies Pvt. Ltd. It covers governance, risk, compliance, audit, vendors, incidents, resilience, a local dashboard and final validation.

## 2. Executive Summary

The project integrates 12 phases and 57 core GRC datasets into a 17-module Streamlit application. Phase 12 adds QA/release CSV registers, bringing the current auto-discovered total to 64. Latest local results: 64 datasets loaded, zero missing, zero blocking centralized validation errors, 184 tests passed, Ruff passed, all report formats generated and the dashboard returned HTTP 200.

Current dynamic statistics: **350 project files, 137 Markdown documents, 98 Python modules, 63 CSV datasets, 5 YAML files, 17 dashboard modules and 23 test files.**

## 3. Problem and Scope

The project addresses disconnected GRC documentation by creating linked, validated and reportable records. Production operation, legal advice, certification, live audit and real incident response are out of scope.

## 4. Organization and Method

The organization is fictional: 250 employees, Mumbai, IT services and cloud solutions. The method combines standards-aligned documentation, 5×5 risk analysis, evidence-aware assessment, automated validation and reusable data-driven metrics.

## 5. Phase Deliverables

Phases 1-4 established governance, 40 assets and 32 risks. Phase 5 delivered 93 Annex A controls. Phase 6 added 66 NIST outcomes and 31 Indian obligations. Phase 7 created 12 Draft policies. Phase 8 added 211 audit checks and 18 simulated findings. Phase 9 created 24 vendors and 48 vendor risks. Phase 10 created 25 incidents, 18 BIA processes and 20 recovery objectives. Phase 11 created the local dashboard. Phase 12 adds QA, release and portfolio evidence.

## 6. Application Architecture

```mermaid
flowchart LR
    A[Source Records] --> B[Registry and Safe Loader]
    B --> C[Normalization and Validation]
    C --> D[Domain and Metric Engines]
    D --> E[17 Dashboard Views]
    D --> F[Reporting Engine]
    F --> G[Controlled Exports]
```

## 7. Testing and Security

- Pytest: 184 passed.
- Coverage: 57% across dashboard/scripts; core critical modules have focused tests, but the proposed 80% target is not yet met.
- Ruff: passed.
- pip-audit: no known vulnerabilities after pytest upgrade.
- Bandit: no High/Medium findings; low fixed-subprocess patterns recorded.
- detect-secrets: completed; cache/generated entropy false positives reviewed as non-secret.
- Streamlit: 17 modules AppTest-rendered and local HTTP 200.

## 8. Limitations

Git history and remote publication were verified at `https://github.com/aayushsalve/Enterprise-Cybersecurity-GRC`; CI and security GitHub Actions both passed. Production authentication/RBAC, database, TLS, encrypted persistence and secure hosted deployment remain out of scope. Visual testing is live/browser smoke plus AppTest, not a formal accessibility/cross-browser assessment.

## 9. Conclusion and Recommendations

The project is recommended as **Release Candidate 1.0.0-rc.1** and is published for portfolio review with passing remote CI and security workflows. Stable-release status should wait for user review, visual/accessibility review and production-security architecture if public deployment is intended.

## References

See `quality_assurance/`, `compliance/`, `portfolio/`, `docs/`, `requirements.txt`, and the official source links retained in the existing reference documents.

## Appendices

- `reports/generated/final_validation.json`
- `reports/generated/security_assessment.json`
- `reports/generated/integration_test_results.json`
- `reports/generated/project_statistics.json`
- `reports/generated/performance_results.json`
- `reports/generated/release_manifest.json`
