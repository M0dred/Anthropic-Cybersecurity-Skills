---
name: implementing-identity-threat-detection-response
description: >-
  Implements Identity Threat Detection and Response (ITDR): detect identity-based attacks in real time, correlate identity events across IdP and SaaS, respond to credential compromise, and integrate ITDR with SIEM/SOAR. Use when identity attacks bypass EDR, when IdP logs show anomalies, when implementing a Zero Trust identity layer, or when building ITDR capabilities. Keywords: ITDR, identity threat, IdP security, identity detection, credential attack response.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: identity-access-management
tags:
- identityaccessmanagement
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Implementing Identity Threat Detection and Response

## When to Use

- identity-based attacks need detection and response capabilities
- An analyst needs a repeatable procedure with verification steps.
- The task involves identity access management and requires documented evidence.

**Do not use** for tasks outside identity access management; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to ITDR.

### Step 1: Detect anomalies
Monitor IdP.

```kql
AADSignInEventsBeta | where RiskLevelDuringSignIn in ("high","medium") | project Timestamp, AccountUpn, IPAddress
```

### Step 2: Correlate sources
Combine IdP with SaaS and endpoint.

```kql
SigninLogs | join kind=inner DeviceNetworkEvents on IPAddress
```

### Step 3: Respond
Disable account, revoke sessions.

```bash
az ad user update --id user@example.com --account-enabled false
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```
Common Pitfalls
- Only checking IdP - misses SaaS activity.
- Not correlating with endpoint data.
- Ignoring service accounts.
- Not monitoring for account creation abuse.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
