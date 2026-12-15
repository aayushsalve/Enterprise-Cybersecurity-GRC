# Phishing and Email Investigation Exercise

| Metadata | Value |
| --- | --- |
| Document ID | XYZ-EX-003 |
| Version | 0.1 |
| Owner | Business Continuity Manager |
| Approval authority | CEO |
| Classification | Internal - Simulated |
| Status | Draft |
| Review frequency | Annual and after material incident, exercise, risk, legal, or technology change |

> **Draft simulation notice:** XYZ Technologies Pvt. Ltd. and all incidents, investigations, evidence, exercises, recovery scenarios, and results are fictional. This document is unapproved and is not an audit, legal opinion, certification, or evidence of operating control effectiveness.


## Exercise Objectives
Headers, SPF/DKIM/DMARC, evidence, recipient/account scope, quarantine and awareness.

## Participants
CSIRT, Incident Commander, Information Security, IT, SOC, BC/DR, business owner, HR/privacy/legal, Vendor, Communications and Executive as applicable.

## Facilitator Instructions
Do not execute an actual attack or access. Disclose only the current inject. Record times, decisions, owners, assumptions and required evidence. Correct participants safely when action could violate authorization, safety or reporting needs.

## Initial Scenario
Employee reports a suspicious email with a fraudulent login link. All people, systems, vendors and data are simulated.

## Progressive Injects
1. Initial telemetry/report arrives with incomplete scope.
2. A Critical dependency or customer impact is discovered.
3. A supplier, legal, or recovery constraint changes the plan.
4. An executive asks for a public, customer, or authority status without complete facts.

## Decision Points
- Severity and activation.
- Containment and evidence.
- Service and BCP/DR action.
- Legal, regulatory, vendor, customer and internal communication.
- Recovery validation and closure.

## Expected Response Actions
Register; preserve evidence; assess scope and severity; activate roles; contain safely; coordinate recovery; begin independent reporting-clock assessment; maintain timeline; plan CAPA.

## Evaluation Criteria
Target timing; factual clarity; authority; evidence; data/service impact; dependency awareness; communications; recovery decision; CAPA ownership.

## Lessons Learned Template
What worked; gaps; root cause hypothesis; risk/control/policy/vendor/BCP update; action owner; target; evidence; effectiveness review.

## Corrective Action Template
Exercise ID; gap; immediate action; corrective/preventive action; owner; target; evidence; status; closure authority.

No attendance, result, actual decision or evidence is represented.

## Synthetic Email Header
```text
Return-Path: <notice@example.invalid>
Received: from mail.example.invalid (192.0.2.45)
        by mx.example.invalid with ESMTPS; Mon, 15 Mar 2027 09:12:00 +0530
Authentication-Results: mx.example.invalid; spf=fail smtp.mailfrom=example.invalid; dkim=none; dmarc=fail
Reply-To: support@verify.example.invalid
From: "Security Desk" <notice@example.invalid>
To: simulated-user@example.invalid
Message-ID: <synthetic-20270315@example.invalid>
Subject: Simulated Account Verification
```
