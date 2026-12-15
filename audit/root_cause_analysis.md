# Simulated Root Cause Analysis

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-AUD-006 |
| Version | 0.1 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |

> **Simulation notice:** These analyses were produced from documentation gaps without interviews or operating evidence. Each root cause is a hypothesis requiring owner and evidence validation. It is not an actual audit conclusion.

## Method

The analysis separates immediate correction from systemic corrective action. Each case uses 5 Whys and a People, Process, Technology, Governance review. Contributors are not treated as proven causes until independently verified.

## FND-SIM-001 - Information Security Policy Remains Draft

### 5 Whys

1. Why is no approved policy evidenced? The policy hierarchy was created only in Phase 7.
2. Why has it not moved beyond Draft? No approval record, controlled publication, or acknowledgement process is available.
3. Why is approval unrecorded? Phase 1-7 focused on design artifacts, not management authorization.
4. Why was design prioritized without activation? The roadmap advanced framework content before operating governance and evidence.
5. Why was this not surfaced as a release condition? Policy activation and evidence readiness were not represented by a controlled implementation gate.

### People / Process / Technology / Governance

- **People:** Intended approvers and owners are defined, but role acceptance is not evidenced.
- **Process:** Technical/legal/management approval, publication, acknowledgement, and effective-date flow are absent from operation.
- **Technology:** Controlled repository/version/workflow capability and evidence extraction are not verified.
- **Governance:** Draft content lacks an executive decision and implementation commitment.

**Hypothesized root cause:** Policy production was decoupled from a documented approval, communication, and activation gate.

**Corrective recommendation:** Approve the hierarchy through the Policy Review Procedure, link implementation and evidence plans, publish controlled versions, and verify workforce communication.

**Recurrence prevention:** Require an explicit approval, publication, acknowledgement, and implementation status gate before a policy can be reported beyond Draft.

## FND-SIM-005 - Missing Backup Restoration Evidence

### 5 Whys

1. Why is restoration evidence unavailable? The project defines backup assets and policy targets but contains no test record.
2. Why is no record available? Recovery exercises were planned for future implementation.
3. Why were tests not performed? Operating ownership, scheduling, application dependencies, and test environment readiness are not evidenced.
4. Why were these not converted to scheduled activities? Backup governance lacks a controlled RTO/RPO exercise calendar tied to service owners.
5. Why can the gap persist? Management reporting does not yet measure completed restoration tests and failed objectives.

### People / Process / Technology / Governance

- **People:** Asset and business-owner participation is defined but unconfirmed.
- **Process:** Test planning, approval, isolation, integrity validation, and failure escalation are not operating.
- **Technology:** Backup tooling is modeled; actual coverage, keys, immutability, and restoration are untested.
- **Governance:** Proposed RTO/RPO values do not have evidence or acceptance records.

**Hypothesized root cause:** Recovery requirements were documented without a mandatory, evidenced, business-owner-led testing cycle.

**Corrective recommendation:** Schedule isolated restoration by service criticality, validate integrity and dependency order, record RTO/RPO results, and remediate failures.

**Recurrence prevention:** Quarterly Critical-asset restore coverage, executive escalation for missed tests, and automated due-date reporting.

## FND-SIM-007 - Incident Response and Regulatory Reporting Not Exercised

### 5 Whys

1. Why is there no exercise evidence? Incident policy and legal analysis exist but no completed scenario record.
2. Why is no scenario completed? Phase 10 operational incident work is later in the roadmap.
3. Why is regulatory readiness affected now? CERT-In six-hour requirements are already in force for covered scenarios.
4. Why was response not exercised earlier? Regulatory mapping and policy drafting were separated from a cross-functional operational exercise gate.
5. Why could the gap remain unnoticed? KPI reporting does not measure response decision time or exercise completion.

### People / Process / Technology / Governance

- **People:** SOC, IT, Information Security, Vendor, HR, and executive roles are described without exercised handoffs.
- **Process:** Severity, eligibility, evidence, decision, communication, follow-up, and closure are not timed in a scenario.
- **Technology:** Incident tooling is modeled; alert-to-report chronology and export evidence are not validated.
- **Governance:** Regulatory clocks and approval authority are described but not integrated into a tabletop and management review.

**Hypothesized root cause:** Incident documentation was treated as later-phase implementation rather than an in-force readiness dependency.

**Corrective recommendation:** Conduct a ransomware exercise with a simulated six-hour CERT-In decision and deferred DPDP branch, recording facts, assumptions, approvals, and timing.

**Recurrence prevention:** Annual and material-change exercises, measured decision time, regulatory-contact review, and lessons converted to CAPA and risk updates.

## FND-SIM-010 - CERT-In 180-Day Log Coverage Not Evidenced

### 5 Whys

1. Why is 180-day coverage unknown? No source-level retention, location, and integrity export exists.
2. Why is no export available? The logging policy describes expected sources and retention but is Draft.
3. Why is the requirement not reconciled? Source inventory, cloud/SaaS retention, India location, and ownership are not consolidated.
4. Why is consolidation missing? Logging governance lacks an approved log catalog and recurring source-health report.
5. Why was this not escalated? The NIST and Phase 6 gap analyses identify the issue, but CAPA and metrics were not yet operating.

### People / Process / Technology / Governance

- **People:** SOC and IT responsibilities exist, but evidence ownership per source is not established.
- **Process:** Onboarding, health, retention, exception, export, and integrity review are incomplete.
- **Technology:** SIEM, logs, clocks, cloud services, and storage exist as fictional assets only.
- **Governance:** An in-force retention requirement is documented but not translated into source-level acceptance criteria.

**Hypothesized root cause:** Legal and security requirements were mapped at a conceptual level without a controlled, reconciled log-source register.

**Corrective recommendation:** Build the catalog, validate location/retention/integrity, remediate gaps, and perform controlled regulatory export.

**Recurrence prevention:** Monthly source-health report, quarterly retention/location verification, and blocked deployment without log-plan approval for Critical assets.

## FND-SIM-012 - Residual Risk Scores Lack Operating Evidence

### 5 Whys

1. Why are residual scores not evidenced? Risks rely on simulated control-effectiveness assumptions.
2. Why are assumptions not validated? The methodology correctly allows assumptions, but evidence collection is deferred.
3. Why is evidence deferred? Risk assessments were built before control implementation and testing.
4. Why can uncertain scores persist? Risk review and target treatment exist, but no owner confirmation and evidence quality metric operates.
5. Why was uncertainty not converted into a formal limitation? The register records effectiveness assumptions but lacks an evidence-confidence field and escalation outcome.

### People / Process / Technology / Governance

- **People:** Risk owners have not accepted scenarios or operating evidence.
- **Process:** Residual scoring is not consistently tied to verification samples.
- **Technology:** Risk calculator correctly computes values but cannot determine control effectiveness.
- **Governance:** Evidence uncertainty has not been integrated into confidence, escalation, and reporting thresholds.

**Hypothesized root cause:** The risk register was populated before an evidence-confidence and validation workflow was operating.

**Corrective recommendation:** Require owner and evidence review for each assumption, preserve prior/current score rationale, and escalate unsupported High/Critical uncertainty.

**Recurrence prevention:** Make risk reassessment contingent on current evidence status, confidence, and treatment verification rather than score calculation alone.

## Use in CAPA

These root-cause hypotheses inform simulated CAPA design but do not replace owner validation. CAPA effectiveness review must show that the hypothesized systemic cause was corrected.
