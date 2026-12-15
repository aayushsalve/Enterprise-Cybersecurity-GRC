# Interview Preparation Guide

Answers are aligned to the actual local project and explicitly avoid claiming real enterprise experience.

## Section 1 — Project Overview

### 1. What problem does your project solve?

It demonstrates how governance, assets, risk, compliance, assurance, incidents and resilience can be connected in a traceable, locally testable GRC system instead of isolated documents.

### 2. Why a GRC project?

It exercises cybersecurity, risk, compliance, audit, technical implementation, reporting and communication together, which reflects cross-functional enterprise security work.

### 3. What is the project scope?

Phases 1-12 cover fictional governance, 40 assets, 32 risks, ISO/NIST/regulatory mappings, policies, audit, vendors, incidents, resilience and a 17-module dashboard. Production multi-user controls are out of scope.

### 4. What makes it more than documentation?

It includes structured CSV/YAML, reusable Python validators and metric engines, 17 interactive pages, exports, AppTest, security tools and end-to-end validation.

### 5. Who is XYZ Technologies?

A fictional 250-employee Mumbai IT services/cloud company used only for educational portfolio scenarios.

### 6. What did you actually execute?

I executed local data validators, Ruff, 184 tests, report generation, all 17 AppTest page renders, a live HTTP smoke test, Bandit, pip-audit and detect-secrets.

### 7. What was not executed?

No live cybersecurity response, real audit, evidence acquisition, regulatory submission, external production scan or vendor assessment. GitHub CI and security workflows were executed remotely.

## Section 2 — Governance

### 8. What is cybersecurity governance?

The direction, authority, accountability, policy, oversight and performance model for managing cybersecurity risk.

### 9. What is a RACI matrix?

A role-assignment tool distinguishing Responsible, Accountable, Consulted and Informed; the project maintains the existing governance RACI.

### 10. What is risk appetite?

The amount and type of risk an organization is willing to retain; Phase 2 defines low appetite for critical data/service compromise and low appetite for unknown risk.

### 11. What is an ISMS?

A documented management system for establishing, operating, monitoring and improving information-security practices. The project maps it to ISO 27001 clauses 4-10.

### 12. How are leadership and operations separated?

The CEO owns direction and high/critical acceptance; the Information Security Manager coordinates; IT/SOC/HR/Vendor and business owners execute.

### 13. How are conflicts or exceptions handled?

Exceptions require scope, risk, owner, compensating controls, expiry and authority; High/Critical residual risk requires CEO approval.

## Section 3 — Risk Management

### 14. What is inherent risk?

Likelihood × impact before considering existing controls.

### 15. What is residual risk?

Likelihood × impact remaining after independently justified existing-control effectiveness.

### 16. How does the matrix work?

5x5 scores: 1-4 Low, 5-9 Medium, 10-16 High, 17-25 Critical.

### 17. How is treatment selected?

Choose Avoid, Mitigate, Transfer or Accept based on business need, control options, cost, residual risk and authority.

### 18. Why independently assess residual risk?

A written policy, questionnaire or tool is not proof of operating effectiveness; the dashboard does not auto-reduce scores.

### 19. What links risks to assets?

Each Phase 4 risk has Related Asset ID; the registry validates asset foreign keys.

### 20. How is a risk heatmap different from score?

A heatmap cell displays the number of risks at a likelihood/impact pair; the cell's product is the score classification.

### 21. What happens to invalid risk values?

Validators flag out-of-range values and incorrect score products; the risk engine rejects invalid calculator inputs.

## Section 4 — Compliance

### 22. What is ISO 27001?

An information-security management system standard based on risk management, requirements and management-system improvement.

### 23. What is a Statement of Applicability?

A record of Annex A control applicability, justification, implementation status, evidence, ownership and exclusions.

### 24. What are the NIST CSF 2.0 functions?

Govern, Identify, Protect, Detect, Respond and Recover.

### 25. Applicability versus implementation?

Applicability asks whether a control is relevant; implementation asks whether it actually exists/operates with evidence.

### 26. How were Indian requirements assessed?

Official CERT-In and DPDP sources were used, with in-force, not-yet-in-force, conditional and guidance statuses separated.

### 27. What is the CERT-In reporting timing?

The project prepares a six-hour assessment for applicable Annexure I incidents from the applicable notice/awareness trigger.

### 28. Why is DPDP not all treated as current?

The project preserves the verified phased commencement; substantive provisions on the 18-month track are prepared but not incorrectly stated as already enforceable.

### 29. How many Annex A controls?

93, validated at 37 organizational, 8 people, 14 physical and 34 technological.

## Section 5 — Internal Audit

### 30. What is a major nonconformity?

A serious failure to meet an applicable criterion, often systemic or materially compromising the management/control objective.

### 31. What is a minor nonconformity?

A limited failure or isolated lapse that does not invalidate the whole process.

### 32. How is audit evidence managed?

Evidence ID, source, collection method, date, integrity, owner, confidentiality, verification and retention are tracked.

### 33. What is CAPA?

Corrective and preventive actions: address immediate issue, root cause, recurrence, evidence and effectiveness.

### 34. How is closure verified?

Independent evidence review and retest; owner-reported completion alone is insufficient.

### 35. Why are all audit checks Not Assessed?

The project performed documentation and application validation, not a real audit of operating controls.

### 36. How is auditor independence handled?

Auditor assignment, conflict and mitigation records; auditors cannot review their own operation.

## Section 6 — Vendor Risk Management

### 37. What is TPRM?

The lifecycle for identifying, classifying, assessing, contracting, monitoring, treating, incident-managing and offboarding third parties.

### 38. How are vendors classified?

Tier 1 Critical through Tier 4 Low based on criticality, data, access, regulation, availability, substitutability and supply chain.

### 39. What is due diligence?

Legitimacy, financial, security, privacy, technical, continuity, incident, contract and fourth-party review proportionate to tier.

### 40. What is fourth-party risk?

Risk from a supplier's subcontractor or shared dependency that is not directly visible or controlled.

### 41. How is vendor risk calculated?

The same 5x5 method; questionnaire scores support triage but do not automatically reduce residual risk.

### 42. Why distinguish self-reported and verified?

Self-attestation is a statement by the vendor; verification needs independent suitable evidence and review.

### 43. How are vendor incidents handled?

Preserve the contractual clock and XYZ's independent legal/reporting assessment; restrict access, collect evidence, recover and reassess risk.

## Section 7 — Incident Response

### 44. Explain the lifecycle.

Prepare, detect, report, register, triage, classify, activate, preserve, investigate, contain, eradicate, assess reporting, recover, validate, root-cause, CAPA, review and close.

### 45. How is severity classified?

P1 Critical, P2 High, P3 Medium, P4 Low using CIA, users, critical assets, data, financial, disruption, regulation and reputation.

### 46. What is chain of custody?

Chronological control of evidence transfers, purpose, authorization, location, hash-before/after and integrity.

### 47. Why hash evidence?

To support integrity comparison and detect change, while recognizing a hash alone does not prove provenance or authorization.

### 48. How investigate phishing?

Preserve the message/header; inspect envelope, Received, Reply-To, SPF/DKIM/DMARC, URL/attachment; identify recipients and authentication impact; quarantine safely.

### 49. What are MTTD and MTTA?

MTTD is occurrence→detection; MTTA is reported→acknowledged. Incomplete/invalid pairs are excluded and sample counts shown.

### 50. What is MTTR in this project?

Mean time to respond uses reported→investigation start; mean time to recover uses containment→recovery; mean time to resolve uses detection→closure.

### 51. Can a missing timestamp be zero?

No. Missing pairs are excluded and sample counts are shown.

## Section 8 — Continuity and Recovery

### 52. What is BIA?

Analysis of process impact and dependencies to derive MTPD, RTO, RPO, MBCO, resources and recovery priority.

### 53. What is RTO?

Target maximum time to restore service to the minimum acceptable state.

### 54. What is RPO?

Target maximum age of data loss acceptable after recovery.

### 55. BCP versus DRP?

BCP maintains priority business capability; DRP restores technology/data. They are coordinated but not interchangeable.

### 56. What is a tabletop?

A facilitated discussion exercise that tests decisions, roles, dependencies and timing without live technical action.

### 57. What backup strategy is proposed?

3-2-1-1-0: three copies, two media types, one offsite, one offline/immutable, zero unresolved verification errors.

### 58. How is a DR test counted?

Only conducted evidence-supported tests can pass/fail; Not Conducted is excluded from success rates.

## Section 9 — Technical Implementation

### 59. Why Streamlit?

It enabled a fast local interactive application with Python-native data, charts and reports while keeping production complexity out of scope.

### 60. How does the loader work?

A registry records path/schema/ID/relationships; CSV caching keys on source mtime/size; YAML uses safe loading and missing data remains visible.

### 61. How is the dashboard secure?

Workspace path containment, filename sanitization, formula escaping, safe YAML, controlled report directory, no user-controlled shell, eval or exec, and rotating logs.

### 62. How are metrics calculated?

Domain engines consume loaded records and return counts/rates with explicit denominators, exclusions and limitations.

### 63. How are reports generated?

A shared engine produces PDF, XLSX, CSV, JSON and Markdown from current records; the CLI uses the same engine.

### 64. How is path traversal blocked?

Resolved paths must remain under the project root.

### 65. How is formula injection mitigated?

CSV/XLSX strings beginning with =, +, - or @ are prefixed with an apostrophe.

### 66. How is testing structured?

Focused tests cover loading, calculations, mapping, security, reports, AppTest, release and end-to-end workflows.

### 67. Why no authentication?

The app is local educational software. Production authentication/RBAC would require a different architecture and was explicitly not claimed.

## Section 10 — Scenarios

### 68. Missing audit evidence appears. What do you do?

Record Not Collected/Pending Review, identify criterion and owner, avoid classifying conforming, assess risk, request evidence, and escalate overdue material gaps.

### 69. Critical vendor breach?

Register incident, restrict integration, preserve evidence, coordinate vendor, start independent CERT-In/DPDP/contract decisions, recover and reassess vendor risk.

### 70. Ransomware is detected?

Activate P1, preserve safely, isolate, revoke, assess scope, protect backups, start regulatory review, rebuild from clean validated sources and run CAPA.

### 71. Overdue corrective action?

Reassess risk, owner, blocker and evidence; escalate Critical/High immediately; retain status until independent verification.

### 72. Failed backup restoration?

Treat as open recovery/control risk, protect the last known-good state, investigate, restore alternatives, update BIA/RTO evidence and retest.

### 73. Unassessed ISO control?

Keep Not Assessed; it is not conforming or nonconforming until evidence and criterion are tested.

### 74. Risk is High but no treatment?

Escalate to owner and CEO as appropriate, document containment and decision; do not silently accept.

### 75. Policy is Draft but used operationally?

Keep Draft status, record gap/risk, obtain approval and evidence rather than converting status based on use.

## Section 11 — Limitations and Handover

### 76. Why fictional?

To create a realistic portfolio without claiming a real employer, client, organization, incident or protected evidence.

### 77. What is actually implemented?

Documentation, structured data, validators, metrics, Streamlit dashboard, exports, tests, CI definitions and local security/release tooling.

### 78. What is actually tested?

Local source files, calculations, cross-references, page rendering, report generation, path/formula security, and tool execution.

### 79. What is not tested?

Real network infrastructure, production vendor controls, live forensics, legal decisions and enterprise-scale load. GitHub remote CI has been executed and passed.

### 80. How would production extend it?

Authentication/RBAC, database, migrations, encryption, TLS, central logging, secret manager, secure hosting, observability and formal testing.

### 81. How did GitHub Copilot assist?

It accelerated code/document generation and iteration; I still validated results, corrected defects, reviewed outputs and documented limitations.

### 82. What is the release recommendation?

1.0.0-rc.1, because local and remote CI quality is strong but production controls and formal human accessibility review are not verified.
