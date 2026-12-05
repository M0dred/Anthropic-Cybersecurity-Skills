---
name: investigating-identity-analytics-alerts
description: >-
  The Identity Analytics - Alert Handling is designed to handle Identity Analytics alerts and executes the following: Verdict: Verdict Handling. Focuses on identity-analytics risk detections. Use when an alert names identity-analytics alerts and the scope is unknown, or when a timeline is needed for identity-analytics alerts. Keywords: investigating, identity, analytics, alerts, investigation, triage, identity access management. Do not use for investigating masquerading alerts - use `investigating-masquerading-alerts`.
domain: cybersecurity
subdomain: identity-access-management
tags:
- identity-access-management
- iam
- containment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AC-01
- PR.AC-04
- RS.MI-01
mitre_attack:
- T1078
- T1098
- T1556
---

# Investigating Identity Analytics Alerts

## When to Use

- An alert names identity-analytics alerts and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating masquerading alerts - use `investigating-masquerading-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to UEBA platform.

### Step 1: Review the alert
Get the UEBA detection details and contributing factors.

```bash
curl "https://<ueba>/api/v1/alerts/$ALERT_ID" \
  -H "Authorization: Bearer $UEBA_TOKEN" | jq '{type, severity, factors, entity}'
```

### Step 2: Check baseline deviation
Compare current behavior against the entity baseline.

```bash
curl "https://<ueba>/api/v1/entities/$ENTITY_ID/baseline" \
  -H "Authorization: Bearer $UEBA_TOKEN" | jq '.behavior[]'
```

### Step 3: Correlate with other logs
Cross-reference with SIEM and EDR data.

```bash
index=* user="$USER" earliest=-7d | stats count by action, source | sort -count
```

### Step 4: Contain if malicious
Disable account, revoke sessions, reset password.
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Microsoft Entra ID: disable the account and revoke sessions
az ad user update --id user@example.com --account-enabled false
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```

```powershell
# Active Directory
Disable-ADAccount -Identity jdoe
Get-ADUser -Identity jdoe -Properties LastLogonDate,MemberOf | Select-Object Name,LastLogonDate,MemberOf
Revoke-AzureADUserAllRefreshToken -ObjectId jdoe@example.com
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Trusting UEBA score without correlation.
- Not checking baseline context - deviation may be legitimate.
- Ignoring the entity type - user vs service account vs device.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
