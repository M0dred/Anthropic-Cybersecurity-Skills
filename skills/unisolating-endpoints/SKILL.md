---
name: unisolating-endpoints
description: >-
  Unisolates endpoints according to the endpoint ID or host name provided in the . It currently supports the following integrations. Lifts isolation only after remediation is verified. Use when an active incident requires endpoints from isolation to be cut off, or when a detection names endpoints from isolation and containment is authorized. Keywords: unisolating, endpoints, containment, response, endpoint security. Do not use for isolating compromised endpoints - use `isolating-compromised-endpoints`.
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

# Unisolating Endpoints

## When to Use

- An intrusion is active and endpoints from isolation must be cut off now.
- A detection or analyst decision requires endpoints from isolation to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for isolating compromised endpoints - use `isolating-compromised-endpoints`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to EDR platforms.

### Step 1: Confirm remediation
Verify threat removed.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources | length'
```

### Step 2: Lift containment
Remove isolation.

```bash
curl -X POST "https://api.crowdstrike.com/devices/entities/devices-actions/v2?action_name=lift_containment" -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" -d '{"ids":["<device_id>"]}'
```

### Step 3: Verify connectivity
Confirm access restored.

```bash
curl -sS "https://api.crowdstrike.com/devices/entities/devices/v2?ids=<device_id>" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0].status'
```
Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Unisolating before remediation verified.
- Not checking re-compromise.
- Forgetting to notify owner.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
