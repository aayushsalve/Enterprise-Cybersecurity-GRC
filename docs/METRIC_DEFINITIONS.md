# GRC Metric Definitions

Every dashboard metric is derived from the current loaded records. No overall security/compliance score is generated.

| Metric | Data source | Calculation | Missing-data behavior |
| --- | --- | --- | --- |
| Total registered assets | Asset inventory | Count rows | 0 only when dataset is valid and empty; N/A for unavailable source |
| Critical assets | Asset inventory | Count `Business Criticality=Critical` | Unknown/blank excluded |
| High/Critical enterprise risks | Risk register | Count residual `High` or `Critical` | Not Assessed is not classified |
| Heatmap count | Risk register | Count rows in each likelihood/impact cell | Invalid/non-numeric values excluded |
| ISO assessment coverage | Annex A register | 100 × assessed / total controls | 0.0 for valid empty set; no 100% when records absent |
| NIST profile coverage | NIST Current Profile | 100 × status not `Not Assessed` / function rows | Function omitted when no rows |
| Open audit findings | Audit findings | Status not `Closed` | Missing status remains open/unknown for review |
| Vendor critical/high count | Vendor risk register | Distinct vendor IDs with residual High/Critical | Duplicates reduced to distinct vendor count |
| Evidence verification rate | Evidence registers | Verified / all requirements × 100 | 0.0 for empty or no verified evidence |
| MTTD | Incident register | Estimated occurrence → detection | Missing/inverted/timezone-less pairs excluded |
| MTTA | Incident register | Reported → acknowledged | Same |
| Mean Time to Respond | Incident register | Reported → investigation start | Same |
| Mean Time to Contain | Incident register | Acknowledged → containment | Same |
| Mean Time to Recover | Incident register | Containment → recovery | Same |
| Mean Time to Resolve | Incident register | Detection → closure | Same; no fabricated closure |
| Incident response breaches | Incident register | Acknowledgement duration > P1 15m, P2 30m, P3 4h, P4 24h | Only complete valid pairs counted |
| BIA coverage | BIA register | Processes with RTO/RPO/MTPD / all processes | 0.0 for valid empty |
| Backup requirement coverage | Recovery objectives + backups | Objectives with backup record / objective assets | Unknown asset references excluded by validation |
| DR test coverage | Recovery objectives + tests | Assets with any conducted test / objective assets | Not Conducted is excluded from conducted |
| RTO/RPO achievement | DR tests | Tests meeting observed target / conducted tests with both values | No rate when denominator is zero |

## Reporting Period

Metrics default to the currently loaded dataset unless a date filter is applied. Date windows and valid sample counts are shown with time-based metrics.

## Limitations

- Counts are source-record counts, not assurance conclusions.
- Draft, simulated, self-reported, unassessed, uncollected, unexecuted, and pending records are not treated as positive implementation.
- Filtered metrics depend on the selected source and active filters.
- Cross-framework mappings do not prove equivalence or compliance.
