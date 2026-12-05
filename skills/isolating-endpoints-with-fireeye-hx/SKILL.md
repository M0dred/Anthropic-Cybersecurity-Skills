---
name: isolating-endpoints-with-fireeye-hx
description: >-
  Uses HX containment with host IDs. Use when an active incident requires endpoints through FireEye HX to be cut off, or when a detection names endpoints through FireEye HX and containment is authorized. Keywords: isolating, endpoints, with, fireeye, containment, response, endpoint security. Do not use for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.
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

# Isolating Endpoints with FireEye Hx

## When to Use

- An intrusion is active and endpoints through FireEye HX must be cut off now.
- A detection or analyst decision requires endpoints through FireEye HX to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to FireEye HX.

### Step 1: Confirm host is enrolled
Check HX agent is connected before containment.

```bash
curl "https://<hx>/hx/api/v3/hosts?hostname=WEB-01" \
  -H "Authorization: Bearer $HX_TOKEN" | jq '.[].{id, hostname, containment_state}'
```

### Step 2: Collect triage data
Pull forensic data before isolation for analysis.

```bash
curl -X POST "https://<hx>/hx/api/v3/hosts/<host_id>/triage" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"modules":["basictriage","triage"}]'
```

### Step 3: Contain the host
HX containment blocks all traffic except HX communication.

```bash
curl -X POST "https://<hx>/hx/api/v3/hosts/<host_id>/containment" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"action":"contain"}'
```

### Step 4: Verify containment
Confirm containment state is active.

```bash
curl "https://<hx>/hx/api/v3/hosts/<host_id>" \
  -H "Authorization: Bearer $HX_TOKEN" | jq '.containment_state'
```
Platform Commands

```bash
# HX: contain endpoint
curl -X POST "https://<hx>/hx/api/v3/hosts/<host_id>/containment" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"action":"contain"}'
# Verify
curl "https://<hx>/hx/api/v3/hosts/<host_id>" \
  -H "Authorization: Bearer $HX_TOKEN" | jq '.containment_state'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Isolating before triage - evidence may be lost.
- Not checking if host is critical server.
- Forgetting to unisolate after remediation.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
