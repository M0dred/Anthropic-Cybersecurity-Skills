---
name: hunting-endpoints-with-microsoft-defender
description: >-
  Uses MDE advanced hunting KQL. Use when activity related to endpoints through Microsoft Defender for Endpoint is suspected elsewhere in the estate, or when a hunt needs queries for endpoints through Microsoft Defender for Endpoint. Keywords: hunting, endpoints, with, microsoft, defender, detection, endpoint security. Do not use for isolating endpoints with microsoft defender - use `isolating-endpoints-with-microsoft-defender`.
domain: cybersecurity
subdomain: endpoint-security
tags:
- endpoint-security
- edr
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
- PR.AC-05
- DE.CM-01
mitre_attack:
- T1059
- T1021
- T1562
---

# Hunting Endpoints with Microsoft Defender

## When to Use

- A threat report or incident suggests endpoints through Microsoft Defender for Endpoint may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for isolating endpoints with microsoft defender - use `isolating-endpoints-with-microsoft-defender`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Microsoft Defender.

### Step 1: Build KQL query
Search fleet.

```kql
DeviceProcessEvents | where Timestamp > ago(24h) | where FileName has_any ("powershell.exe","cmd.exe") | summarize Count=count() by DeviceName, FileName, AccountName | where Count > 10
```

### Step 2: Get device details
For each hit.

```kql
DeviceInfo | where DeviceName == "WEB-01" | project DeviceName, OSVersion, HealthStatus, LastSeen
```

### Step 3: Check detections
Related alerts.

```kql
DeviceAlertInfo | where DeviceName == "WEB-01" | project Timestamp, AlertTitle, Severity
```

### Step 4: Contain if malicious
Isolate confirmed devices.
Platform Commands

```kql
DeviceProcessEvents
| where Timestamp > ago(24h)
| where FileName has_any ("powershell.exe","cmd.exe","wscript.exe")
| summarize Count=count() by DeviceName, FileName, AccountName
| where Count > 10
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Searching only one KQL source.
- Ignoring offline devices.
- Not checking false positives.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
