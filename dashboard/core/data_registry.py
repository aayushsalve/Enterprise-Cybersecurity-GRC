"""Registry of project datasets and relationships."""

from __future__ import annotations

from dataclasses import dataclass

from dashboard.core.configuration import PROJECT_ROOT


@dataclass(frozen=True)
class DatasetSpec:
    name: str
    path: str
    module: str
    primary_key: str
    required_columns: tuple[str, ...] = ()
    foreign_keys: tuple[tuple[str, str, str], ...] = ()


SPECS: dict[str, DatasetSpec] = {}


def register(
    name: str,
    path: str,
    module: str,
    primary_key: str,
    required_columns: tuple[str, ...] = (),
    foreign_keys: tuple[tuple[str, str, str], ...] = (),
) -> None:
    SPECS[name] = DatasetSpec(name, path, module, primary_key, required_columns, foreign_keys)


register("organization", "config/organization.yaml", "governance", "")
register(
    "stakeholders",
    "governance/stakeholder_register.csv",
    "governance",
    "Stakeholder ID",
    ("Stakeholder ID", "Stakeholder Name or Role", "Department"),
)
register(
    "raci",
    "governance/raci_matrix.csv",
    "governance",
    "Activity",
    ("Activity", "CEO", "Information Security Manager"),
)
register(
    "assets",
    "asset_management/asset_inventory.csv",
    "asset_management",
    "Asset ID",
    ("Asset ID", "Asset Name", "Asset Owner", "Data Classification", "Business Criticality"),
)
register(
    "asset_ownership",
    "asset_management/asset_ownership_matrix.csv",
    "asset_management",
    "Asset ID",
    ("Asset ID", "Business Owner", "Technical Custodian"),
    (("Asset ID", "assets", "Asset ID"),),
)
register(
    "risks",
    "risk_management/risk_register.csv",
    "risk_management",
    "Risk ID",
    (
        "Risk ID",
        "Risk Title",
        "Inherent Likelihood",
        "Inherent Impact",
        "Residual Likelihood",
        "Residual Impact",
        "Risk Status",
    ),
    (("Related Asset ID", "assets", "Asset ID"),),
)
register(
    "iso_controls",
    "compliance/iso27001/annex_a_control_register.csv",
    "iso27001",
    "Control ID",
    ("Control ID", "Official Control Name", "Applicability", "Implementation Status"),
)
register(
    "iso_clauses",
    "compliance/iso27001/iso27001_clause_assessment.csv",
    "iso27001",
    "Requirement Reference",
    ("Requirement Reference", "Assessment Status"),
)
register(
    "iso_evidence",
    "compliance/iso27001/isms_evidence_register.csv",
    "iso27001",
    "Evidence ID",
    ("Evidence ID", "Evidence Status"),
)
register(
    "nist_current",
    "compliance/nist_csf/nist_current_profile.csv",
    "nist",
    "Subcategory ID",
    ("Subcategory ID", "Function", "Current Implementation Status"),
)
register(
    "nist_target",
    "compliance/nist_csf/nist_target_profile.csv",
    "nist",
    "Subcategory ID",
    ("Subcategory ID", "Function", "Desired Implementation Status"),
)
register(
    "nist_iso_mapping",
    "compliance/nist_csf/nist_iso27001_mapping.csv",
    "nist",
    "NIST Subcategory ID",
    ("NIST Subcategory ID", "ISO Annex A Control ID"),
)
register(
    "regulations",
    "compliance/india_regulatory/regulatory_obligation_register.csv",
    "regulatory",
    "Obligation ID",
    ("Obligation ID", "Legal Status", "Assessment Status", "Official Source URL"),
)
register(
    "policies",
    "policies/policy_register.csv",
    "policy",
    "Policy ID",
    ("Policy ID", "Policy Name", "Policy Status", "Policy Owner", "Approval Authority"),
)
register(
    "policy_exceptions",
    "policies/policy_exception_register.csv",
    "policy",
    "Exception ID",
    ("Exception ID", "Related Policy ID", "Approval Status"),
    (("Related Policy ID", "policies", "Policy ID"),),
)
register(
    "policy_acknowledgements",
    "policies/policy_acknowledgement_register.csv",
    "policy",
    "Acknowledgement ID",
    ("Acknowledgement ID", "Policy ID", "Acknowledgement Status"),
    (("Policy ID", "policies", "Policy ID"),),
)
register(
    "policy_mapping",
    "policies/policy_control_mapping.csv",
    "policy",
    "",
    ("Policy ID", "ISO Annex A Control ID", "NIST Category ID"),
)
register(
    "audit_checks",
    "audit/audit_checklist.csv",
    "audit",
    "Audit_Check_ID",
    ("Audit_Check_ID", "Assessment_Status", "Evidence_ID"),
)
register(
    "audit_evidence",
    "audit/audit_evidence_register.csv",
    "evidence",
    "Evidence_ID",
    ("Evidence_ID", "Verification_Status"),
)
register(
    "audit_findings",
    "audit/audit_findings_register.csv",
    "audit",
    "Finding_ID",
    ("Finding_ID", "Finding_Status", "Severity", "Responsible_Owner"),
)
register(
    "audit_capa",
    "audit/corrective_action_plan.csv",
    "corrective_actions",
    "CAPA_ID",
    ("CAPA_ID", "Finding_ID", "Action_Status", "Target_Date"),
    (("Finding_ID", "audit_findings", "Finding_ID"),),
)
register(
    "vendors",
    "vendor_management/vendor_inventory.csv",
    "vendor",
    "Vendor_ID",
    ("Vendor_ID", "Vendor_Name", "Vendor_Tier", "Vendor_Status"),
)
register(
    "vendor_risks",
    "vendor_management/vendor_risk_register.csv",
    "vendor",
    "Vendor_Risk_ID",
    ("Vendor_Risk_ID", "Vendor_ID", "Residual_Risk_Level"),
    (("Vendor_ID", "vendors", "Vendor_ID"),),
)
register(
    "vendor_responses",
    "vendor_management/vendor_questionnaire_responses.csv",
    "vendor",
    "Response_ID",
    ("Response_ID", "Vendor_ID", "Question_ID", "Vendor_Response"),
    (("Vendor_ID", "vendors", "Vendor_ID"),),
)
register(
    "vendor_sla",
    "vendor_management/vendor_sla_register.csv",
    "vendor",
    "SLA_ID",
    ("SLA_ID", "Vendor_ID", "SLA_Status"),
    (("Vendor_ID", "vendors", "Vendor_ID"),),
)
register(
    "vendor_evidence",
    "vendor_management/vendor_evidence_register.csv",
    "evidence",
    "Evidence_ID",
    ("Evidence_ID", "Vendor_ID", "Verification_Status"),
    (("Vendor_ID", "vendors", "Vendor_ID"),),
)
register(
    "vendor_capa",
    "vendor_management/vendor_corrective_action_plan.csv",
    "corrective_actions",
    "Vendor_CAPA_ID",
    ("Vendor_CAPA_ID", "Vendor_ID", "Action_Status"),
    (("Vendor_ID", "vendors", "Vendor_ID"),),
)
register(
    "fourth_party",
    "vendor_management/fourth_party_risk_register.csv",
    "vendor",
    "Fourth_Party_Risk_ID",
    ("Fourth_Party_Risk_ID", "Primary_Vendor_ID"),
    (("Primary_Vendor_ID", "vendors", "Vendor_ID"),),
)
register(
    "incidents",
    "incident_response/incident_register.csv",
    "incident",
    "Incident_ID",
    ("Incident_ID", "Severity", "Incident_Status", "Reported_DateTime"),
)
register(
    "incident_timeline",
    "incident_response/incident_timeline.csv",
    "incident",
    "Timeline_Event_ID",
    ("Timeline_Event_ID", "Incident_ID", "Event_DateTime"),
    (("Incident_ID", "incidents", "Incident_ID"),),
)
register(
    "incident_evidence",
    "incident_response/digital_evidence_register.csv",
    "evidence",
    "Evidence_ID",
    ("Evidence_ID", "Incident_ID", "Verification_Status"),
    (("Incident_ID", "incidents", "Incident_ID"),),
)
register(
    "incident_notifications",
    "incident_response/incident_notification_register.csv",
    "incident",
    "Notification_ID",
    ("Notification_ID", "Incident_ID", "Notification_Status"),
    (("Incident_ID", "incidents", "Incident_ID"),),
)
register(
    "incident_capa",
    "incident_response/incident_corrective_action_register.csv",
    "corrective_actions",
    "Incident_CAPA_ID",
    ("Incident_CAPA_ID", "Incident_ID", "Action_Status"),
    (("Incident_ID", "incidents", "Incident_ID"),),
)
register(
    "bia",
    "business_continuity/business_impact_register.csv",
    "continuity",
    "BIA_ID",
    (
        "BIA_ID",
        "Business_Process_ID",
        "Criticality",
        "Recovery_Time_Objective",
        "Recovery_Point_Objective",
    ),
)
register(
    "business_processes",
    "business_continuity/critical_business_processes.csv",
    "continuity",
    "Business_Process_ID",
    ("Business_Process_ID", "Process_Criticality", "Supporting_Asset_ID", "Supporting_Vendor_ID"),
)
register(
    "dependencies",
    "business_continuity/business_dependency_register.csv",
    "continuity",
    "Dependency_ID",
    ("Dependency_ID", "Business_Process_ID"),
    (("Business_Process_ID", "business_processes", "Business_Process_ID"),),
)
register(
    "bc_exercises",
    "business_continuity/business_continuity_exercise_register.csv",
    "continuity",
    "BC_Exercise_ID",
    ("BC_Exercise_ID", "Business_Process_ID", "Planned_Date"),
    (("Business_Process_ID", "business_processes", "Business_Process_ID"),),
)
register(
    "recovery_objectives",
    "disaster_recovery/recovery_objectives_register.csv",
    "recovery",
    "Recovery_Objective_ID",
    ("Recovery_Objective_ID", "Asset_ID", "RTO_Hours", "RPO_Hours"),
    (("Asset_ID", "assets", "Asset ID"),),
)
register(
    "backups",
    "disaster_recovery/backup_register.csv",
    "recovery",
    "Backup_ID",
    ("Backup_ID", "Asset_ID", "Backup_Status"),
    (("Asset_ID", "assets", "Asset ID"),),
)
register(
    "dr_tests",
    "disaster_recovery/disaster_recovery_test_register.csv",
    "recovery",
    "DR_Test_ID",
    ("DR_Test_ID", "Asset_ID", "Test_Result"),
    (("Asset_ID", "assets", "Asset ID"),),
)
register(
    "recovery_checks",
    "disaster_recovery/recovery_validation_checklist.csv",
    "recovery",
    "Validation_Check_ID",
    ("Validation_Check_ID", "Asset_ID", "Validation_Status"),
    (("Asset_ID", "assets", "Asset ID"),),
)


def discover_datasets() -> dict[str, DatasetSpec]:
    """Return registered plus automatically discovered unregistered CSVs."""
    discovered = dict(SPECS)
    for path in PROJECT_ROOT.rglob("*.csv"):
        if any(part in {".git", ".venv", "__pycache__", "reports"} for part in path.parts):
            continue
        relative = path.relative_to(PROJECT_ROOT).as_posix()
        if any(spec.path == relative for spec in discovered.values()):
            continue
        name = relative.replace("/", "__").removesuffix(".csv").replace("-", "_")
        discovered[name] = DatasetSpec(name, relative, "data", "")
    return discovered
