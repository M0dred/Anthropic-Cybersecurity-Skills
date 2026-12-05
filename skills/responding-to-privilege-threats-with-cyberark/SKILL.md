---
name: responding-to-privilege-threats-with-cyberark
description: >-
  Deactivates a specific CyberArk EPM SOC risk plan for a specific endpoint. This reverts all security settings to the baseline EPM policies active prior to the SOC response action. Covers 2 vendor variants: CyberArk Endpoint Privilege Manager. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: responding, to, privilege, threats, with, cyberark, identity access management. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Responding To Privilege Threats with Cyberark

## When to Use

- The environment uses one of: CyberArk Endpoint Privilege Manager.
- responding to privilege threats with cyberark must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to CyberArk EPM.

### Step 1: Get agent status
Check endpoint state.

```bash
curl -sS "https://<epm>/api/agents?filter=computerName:WEB-01" -H "Authorization: Bearer $EPM_TOKEN" | jq '.agents[] | {id, name, status}'
```

### Step 2: List policy violations
Find privilege abuse.

```bash
curl -sS "https://<epm>/api/policyviolations?severity=high" -H "Authorization: Bearer $EPM_TOKEN"
```

### Step 3: Check session recording
Review recorded privileged sessions.

```bash
curl -sS "https://<epm>/api/sessions?user=$USER" -H "Authorization: Bearer $EPM_TOKEN" | jq '.sessions[] | {startTime, commands}'
```
Vendor Variants

### CyberArk Deactivate EPM SOC Response

Source pack: CyberArk Endpoint Privilege Manager

Deactivates a specific CyberArk EPM SOC risk plan for a specific endpoint. This reverts all security settings to the baseline EPM policies active prior to the SOC response action.

Inputs:

- `endpoint_name`: The Hostname of the target endpoint.
- `logged_in_user`: The logged-in user of the target endpoint.
- `risk_plan`: The name of the risk plan to remove (i.e. Medium_Risk_Endpoint or High_Risk_Endpoint).

### CyberArk EPM SOC Response

Source pack: CyberArk Endpoint Privilege Manager

Activates a CyberArk EPM SOC risk plan for a specified endpoint, based on the incident severity. Endpoint name and external IP are taken from the incident to uniquely identify the on EPM.

Inputs:

- `endpoint_name`: Hostname of target endpoint.
- `logged_in_user`: Logged in user name of target endpoint.

## Platform Commands

```bash
# CyberArk EPM: get agent status
curl -sS "https://<epm>/api/agents?filter=computerName:WEB-01" \
  -H "Authorization: Bearer $EPM_TOKEN" | jq '.agents[] | {id, name, status}'

# List policy violations
curl -sS "https://<epm>/api/policyviolations?severity=high" \
  -H "Authorization: Bearer $EPM_TOKEN"
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Not checking session recordings.
- Not correlating with SIEM data.
- Ignoring policy violation context.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
