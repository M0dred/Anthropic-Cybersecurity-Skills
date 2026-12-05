---
name: containing-incident-by-quarantining-files
description: >-
  Quarantines the file and records its hash. Use when an active incident requires malicious files to be cut off, or when a detection names malicious files and containment is authorized. Keywords: containing, incident, quarantining, files, containment, response, incident response. Do not use for containing incident by disabling accounts - use `containing-incident-by-disabling-accounts`.
domain: cybersecurity
subdomain: incident-response
tags:
- incident-response
- containment
- soc-operations
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MA-01
- RS.MI-01
- RS.AN-03
mitre_attack:
- T1486
- T1566
- T1078
---

# Containing Incident by Quarantining Files

## When to Use

- An intrusion is active and malicious files must be cut off now.
- A detection or analyst decision requires malicious files to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for containing incident by disabling accounts - use `containing-incident-by-disabling-accounts`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Endpoint EDR.

### Step 1: Identify the malicious file
Get the file hash and all locations.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" \
  -H "Authorization: Bearer $CS_TOKEN"
```

### Step 2: Quarantine the file
Move to quarantine to preserve evidence while blocking execution.

```bash
curl -X POST "https://api.securitycenter.microsoft.com/api/machines/<id>/file" \
  -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" \
  -d '{"Action":"Quarantine","Sha256":"<hash>"}'
```

### Step 3: Verify quarantine
Confirm file is quarantined and cannot execute.

```bash
curl "https://api.securitycenter.microsoft.com/api/machines/<id>/files?$filter=sha256 eq '<hash>'" \
  -H "Authorization: Bearer $MDE_TOKEN" | jq '.value[0] | {sha256, quarantineStatus}'
```

### Step 4: Check for other copies
Find and quarantine all copies across endpoints.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" \
  -H "Authorization: Bearer $CS_TOKEN" | jq '.resources | length'
```
Platform Commands

```bash
# CrowdStrike: quarantine file
curl -X POST "https://api.crowdstrike.com/devices/entities/devices-actions/v2?action_name=contain" \
  -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" \
  -d '{"ids":["<device_id>"]}'
# Defender: mark file as malicious
curl -X POST "https://api.securitycenter.microsoft.com/api/indicators" \
  -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" \
  -d '{"@odata.type":"#microsoft.graph.security.indicator","title":"<sha256>","action":"alert"}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Quarantining only one copy - others remain active.
- Not verifying quarantine status.
- Quarantining a file that is still needed by a critical process.
- Not checking for file recreation.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
