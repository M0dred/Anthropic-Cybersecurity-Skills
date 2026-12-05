---
name: isolating-endpoints-with-microsoft-defender
description: >-
  Accepts an endpoint ID, IP, or host name and isolates it using the Microsoft Defender For Endpoint integration. Uses MDE isolate with machine IDs and full or selective isolation. Use when an active incident requires endpoints through Microsoft Defender for Endpoint to be cut off, or when a detection names endpoints through Microsoft Defender for Endpoint and containment is authorized. Keywords: isolating, endpoints, with, microsoft, defender, containment, response, endpoint security. Do not use for hunting endpoints with microsoft defender - use `hunting-endpoints-with-microsoft-defender`.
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

# Isolating Endpoints with Microsoft Defender

## When to Use

- An intrusion is active and endpoints through Microsoft Defender for Endpoint must be cut off now.
- A detection or analyst decision requires endpoints through Microsoft Defender for Endpoint to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for hunting endpoints with microsoft defender - use `hunting-endpoints-with-microsoft-defender`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Microsoft Defender for Endpoint.

### Step 1: Confirm active
Machine reporting.

```bash
curl "https://api.securitycenter.microsoft.com/api/machines?$filter=computerDnsName eq 'WEB-01'" -H "Authorization: Bearer $MDE_TOKEN" | jq '.value[] | {id, lastSeen}'
```

### Step 2: Collect package
Pull investigation package first.

```bash
curl -X POST "https://api.securitycenter.microsoft.com/api/machines/<id>/collectInvestigationPackage" -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" -d '{"Comment":"INC-1234"}'
```

### Step 3: Isolate
Full or Selective.

```bash
curl -X POST "https://api.securitycenter.microsoft.com/api/machines/<id>/isolate" -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" -d '{"Comment":"INC-1234","IsolationType":"Full"}'
```

### Step 4: Verify
Status check.

```bash
curl "https://api.securitycenter.microsoft.com/api/machines/<id>" -H "Authorization: Bearer $MDE_TOKEN" | jq '{status, healthStatus}'
```
Platform Commands

```bash
curl -X POST "https://api.securitycenter.microsoft.com/api/machines/<id>/isolate" \
  -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" \
  -d '{"Comment":"INC-1234","IsolationType":"Full"}'
curl "https://api.securitycenter.microsoft.com/api/machines/<id>" \
  -H "Authorization: Bearer $MDE_TOKEN" | jq '{status: .status, lastSeen: .lastSeen}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Selective when Full needed.
- Not collecting package first.
- Not unisolating after remediation.
- Isolating critical server without deps check.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
