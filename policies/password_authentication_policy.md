# Password and Authentication Policy

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-POL-003 |
| Version | 0.1 |
| Owner | IT Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material authentication threat or technology change |

> **Draft simulation notice:** This policy is fictional, unapproved, and not evidence of implemented authentication controls.

## Purpose

This policy establishes modern authentication requirements intended to reduce unauthorized access, credential theft, phishing, and session compromise.

## Scope

It applies to workforce, privileged, service, application, supplier, customer-administrator, cloud, remote-access, and emergency authentication in the XYZ Technologies scope.

## Password Requirements

- Password-only authentication is not acceptable for privileged, remote, internet-facing, or Restricted-data access where MFA is available.
- User-chosen passwords must be long and hard to guess, screened against known compromised or commonly used passwords, and never reused across company and personal services.
- Arbitrary mandatory rotation is not required. Password change is required after suspected compromise, exposure, reset, administrator recovery, or a material control event.
- Passwords must not be shared, embedded in code, written in accessible locations, sent by normal email, or disclosed to support staff.
- Exact length and platform controls may be defined in a technical standard based on current authoritative guidance and service capability.

## Multi-Factor Authentication

MFA is required for:

- Privileged and administrative access.
- Remote and cloud access.
- Access to Confidential or Restricted services, subject to technical risk review.
- Supplier and external administrative access.
- Access to security, identity, backup, HR, finance, and customer-management platforms where supported.

Fallback factors must not create a materially weaker path. Phishing-resistant MFA using appropriate hardware-backed or public-key-based methods is preferred for high-risk roles.

## Authentication Mechanisms

XYZ may use managed identity, certificate, hardware-backed, biometric-with-device-unlock, token, or approved single sign-on mechanisms. Biometric data is processed by the approved platform and must not be copied into unmanaged systems. Identity proofing strength is proportionate to privilege and business impact.

## Account Lockout and Risk Controls

Systems use risk-based lockout, throttling, and monitoring to reduce brute-force attempts without creating avoidable denial of service. Recovery factors are not sent through channels under the attacker's likely control.

## Password Reset

Reset is performed through an approved self-service or support process that validates identity proportionately. Support staff must not request the user's password. Temporary reset credentials are time-limited, unique, and must be changed before continued access. High-risk resets are flagged for review.

## Credential Storage

Passwords are never stored in clear text in source, tickets, shared documents, or configuration. Business systems use approved password hashing and protections. Secrets, certificates, tokens, and API credentials are stored in an approved vault or managed identity service and restricted to authorized applications and administrators.

## Privileged Authentication

Privileged accounts use MFA, separate identities, protected administration paths, session or action logging, prompt revocation, and periodic recertification. Break-glass access is protected, monitored, and reviewed after use.

## Service Account Credentials

Service accounts:

- Prefer managed or certificate-based identities.
- Use non-interactive controls, minimum permissions, and secret vaulting.
- Have an owner, purpose, dependency, expiry/rotation trigger, and monitoring.
- Are not reused across unrelated systems.
- Must be included in secret-change and application-continuity procedures.

## Password Manager Usage

Employees may use an approved company password manager for permitted credentials. Personal password managers must not be used to store company secrets unless explicitly approved. Master credentials must be protected with MFA and an approved recovery process.

## Authentication Logging

Authentication success, failure, MFA challenge, token or secret change, privileged access, reset, lockout, and anomalous sign-in events must be logged for authorized monitoring according to retention and privacy requirements.

## Phishing-Resistant Authentication

XYZ intends to prioritize phishing-resistant factors for executive, administrator, cloud, backup, identity, security, and other high-risk access. SMS, voice, or push-based factors may remain interim controls only where risk and exposure are documented and a migration target exists.

## Compromised Credential Response

Suspected compromise is reported immediately. IT may disable accounts, revoke sessions and tokens, reset credentials, review activity, preserve logs, and isolate affected endpoints. The Information Security Manager determines incident escalation, evidence preservation, and privacy or regulatory review.

## Exceptions

Exceptions require technical justification, risk, compensating controls, target date, and expiry. The IT Manager and Information Security Manager review technical exceptions. High or Critical residual risk requires CEO approval.
