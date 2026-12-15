# Risk Management Control Reference Mapping

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-RM-005 |
| Version | 1.0 |
| Owner | Information Security Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Review frequency | Annual and after framework-version or methodology change |

> **Simulation and interpretation notice:** This is a traceability aid, not an implementation assessment, certification, legal opinion, or claim of conformity. It uses short identifiers and titles only and does not reproduce licensed requirement or guidance text.

## Risk Management Activity Mapping

| Activity | ISO/IEC 27001:2022 reference | NIST CSF 2.0 reference | CIS Controls v8.1 reference | Relevance |
| --- | --- | --- | --- | --- |
| Establish organizational risk context and ownership | ISO clauses 4.1 and 4.2; 5.3 | GV.OC-01; GV.RM-01; GV.RM-03 | Control 1 and Control 2 foundations | Connects business context, interested parties, roles, and risk strategy to managed assets. |
| Establish risk acceptance criteria | ISO clause 6.1.2 | GV.RM-01; GV.RM-02 | Control 3 risk-informed priorities | Gives assessors approved criteria and escalation thresholds. |
| Identify and assess information security risks | ISO clause 6.1.2; 6.1.3 | ID.RA-01; ID.RA-02; ID.RA-03 | Control 7 Continuous Vulnerability Management | Connects threat, vulnerability, likelihood, impact, and treatment planning. |
| Maintain asset and business context | Annex A 5.9 Inventory of information and other associated assets | ID.AM-01; ID.AM-02; ID.AM-05 | Control 1 Inventory and Control of Enterprise Assets; Control 2 Inventory and Control of Software Assets | Ensures risks are traceable to relevant assets and criticality. |
| Assess supplier risk | Annex A 5.19 Information security in supplier relationships; 5.20 Addressing information security within supplier agreements | GV.SC-01; GV.SC-07; GV.SC-10 | Control 15 Service Provider Management | Supports third-party breach, assurance, concentration, and contract risk. |
| Protect classified information | Annex A 5.12 Classification of information; 5.13 Labelling of information | ID.AM-07; PR.DS-01; PR.DS-02 | Control 3 Data Protection | Relates data sensitivity and lifecycle to confidentiality and privacy impact. |
| Plan treatment and resources | ISO clauses 6.1.3 and 7.1 | GV.RM-04; ID.RA-06; PR.PS-01 | Control 4 Secure Configuration of Enterprise Assets and Software | Records actions, resources, owners, timing, and residual-risk decisions. |
| Maintain operational monitoring | ISO clause 9.1; Annex A 8.15 Logging and 8.16 Monitoring activities | DE.CM-01; DE.AE-03 | Control 8 Audit Log Management; Control 13 Network Monitoring and Defense | Supports detection assumptions, event trends, and risk reassessment triggers. |
| Review incidents and lessons | Annex A 5.24 Incident management planning and preparation; 5.27 Learning from information security incidents | ID.IM-01; RS.MA-02; RC.IM-01 | Control 17 Incident Response Management | Feeds real incidents, failures, and lessons into risk updates. |
| Ensure continuing service | Annex A 8.13 Information backup; 8.14 Redundancy of information processing facilities | PR.IR-03; PR.IR-04; RC.RP-01 | Control 11 Data Recovery | Supports continuity, backup, restoration, and outage-impact scenarios. |
| Review leadership and performance | ISO clauses 9.1; 9.3; 10.1 | GV.OV-01; GV.OV-03; GV.RR-01 | Governance metrics across applicable CIS controls | Supports monitoring, executive review, corrective action, and improvement. |

## ISO Risk-Specific References

ISO/IEC 27001:2022 clauses 6.1.1 through 6.1.3 establish the risk and treatment-planning context. Clause 8 addresses operational control, clause 9 addresses monitoring and evaluation, and clause 10 addresses correction and continual improvement. Annex A entries are reference controls to consider; selection and applicability must be justified within a real assessment.

## Assessment Boundary

This mapping does not demonstrate:

- That a control is selected, applicable, designed, or operating.
- That an organization conforms to ISO/IEC 27001:2022.
- That CSF outcomes have been achieved or CIS Safeguards implemented.
- That a registered scenario is complete or an actual observed risk.

## Official Reference Sources

- [ISO/IEC 27001:2022](https://www.iso.org/standard/27001)
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
- [NIST CSWP 29](https://doi.org/10.6028/NIST.CSWP.29)
- [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1)

Real use should be checked against current authorized publications and qualified professional interpretation.
