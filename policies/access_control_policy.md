# Access Control Policy

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-POL-002 |
| Version | 0.1 |
| Owner | IT Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material identity or access change |

> **Draft simulation notice:** This policy has not been approved or implemented. All scenarios and role references are fictional.

## Purpose

This policy defines the intended requirements for granting, changing, reviewing, monitoring, and revoking physical and logical access to XYZ Technologies assets and information.

## Scope

This policy applies to employee, contractor, privileged, supplier, application, service, machine, cloud, remote, and emergency access to in-scope systems, data, facilities, and services.

## Access Control Principles

- Access is uniquely attributable, approved, authenticated, authorized, limited, logged, and reviewable.
- Default access is deny; approved roles and business need define permitted access.
- Access is proportionate to classification, criticality, risk, contractual role, and duration.
- The user, system, service, or supplier must be authenticated before access is granted.
- Shared identities are prohibited except where a documented technical constraint is risk-accepted and controlled.

## Least Privilege and Need-to-Know

Users receive only the minimum permissions needed for assigned duties. Restricted information and Critical services require explicit need-to-know approval. Privilege is separated by role and environment wherever practicable.

## Role-Based Access Control

Department Heads and asset owners define business roles and approve access requirements. Technical custodians map approved roles to groups, profiles, or policies. Role definitions should avoid direct individual permissions except for documented, time-limited exceptions.

## Account Lifecycle

### Account Creation

An authorized business owner or Department Head approves the need, role, start date, and end date. HR supplies employee lifecycle information. IT validates identity, role, system, data classification, and required training before provisioning.

### Modification

Role or department changes require owner approval and removal of permissions no longer required. Access transfer is not permitted without reassessment.

### Revocation

Terminated or expired access must be disabled promptly in accordance with the approved departure and emergency process. Lost devices, compromised credentials, supplier termination, or suspicious use may justify immediate restriction before normal approval.

## Privileged Access Management

Privileged access:

- Requires named accountability, MFA, approved business need, and heightened logging.
- Should use separate administrative identities from routine user activity.
- Should be time-limited or just-in-time where supported.
- Must be reviewed at least quarterly.
- Must not be accepted, expanded, or used by SOC personnel solely because a user can operate a security tool.
- Uses protected emergency access with post-use review.

## Remote Access

Remote access requires approved managed devices, strong authentication, encrypted transport, current endpoint protections, logging, and risk-based conditional access. Direct remote administration of Restricted or Critical systems requires approved privileged pathways and monitoring.

## Third-Party Access

Supplier access requires a named business owner, Vendor Manager coordination, contract or authorization, minimum scope, time-bound account, MFA, logging, reassessment, and automatic expiry where possible. External access must be removed at engagement end or immediately after incident or contract termination.

## Service Accounts

Service and application accounts must have:

- An owner and technical custodian.
- A documented purpose and system dependency.
- Minimum required permission and non-interactive restrictions.
- Protected secrets or managed identity where available.
- Rotation or credential lifecycle controls based on exposure and capability.
- No use for ordinary interactive user activity unless explicitly justified.

## Periodic Access Reviews

- Critical, Restricted, privileged, supplier, and emergency access: at least quarterly.
- Other business access: at least semiannually, or a stricter frequency based on risk.
- Event-driven review after role change, incident, supplier change, critical vulnerability, or ownership change.

Reviewers confirm active business need, role, owner, last use, conflict, and expiry. Unconfirmed or inappropriate access is suspended or removed, subject to safe operational escalation.

## Segregation of Duties

Conflicting duties, such as request and approval, development and production release, payment and reconciliation, or treatment implementation and independent verification, are separated where practicable. Conflicts require documented compensating controls and review.

## Access Logging

Authentication, authorization change, privilege use, administrative action, failed access, and emergency access events are logged for in-scope systems according to the Logging and Monitoring Policy. Logs are restricted, integrity-protected, synchronized, and retained for approved operational, contractual, incident, and regulatory purposes.

## Emergency Access

Emergency access may be used only to prevent or recover from material harm. Use must be notified to the Information Security Manager or designated on-call role, time-limited, uniquely attributed, logged, and reviewed promptly. Emergency use is not a standing exception.

## Access Violations

Suspected unauthorized access, sharing, bypass, excessive privilege, unexplained account activity, or failure to revoke access is reported immediately. IT may restrict access for containment while the Information Security Manager coordinates investigation and risk review.

## Approval Responsibilities

- Department Head or Asset Owner: business need and user/role.
- IT Manager or delegated technical custodian: technical provisioning and removal.
- Information Security Manager: policy, exceptions, high-risk access model, and monitoring requirements.
- Vendor Manager: supplier authorization and lifecycle.
- CEO: High or Critical residual-risk exception approval.

## Exceptions

An exception must document the account, asset, risk, justification, compensating controls, owner, approver, expiry, and review. It may not waive identity, evidence, or revocation requirements without explicit risk acceptance.
