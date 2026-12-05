---
name: isolating-endpoints-with-cybereason
description: >-
  Isolates a machine based on the hostname provided. Uses Cybereason isolate with machine names. Use when an active incident requires endpoints through Cybereason to be cut off, or when a detection names endpoints through Cybereason and containment is authorized. Keywords: isolating, endpoints, with, cybereason, containment, response, endpoint security. Do not use for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.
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

# Isolating Endpoints with Cybereason

## When to Use

- An intrusion is active and endpoints through Cybereason must be cut off now.
- A detection or analyst decision requires endpoints through Cybereason to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Cybereason.

### Step 1: Confirm machine is online
Check Cybereason can reach the machine.

```bash
curl -X POST "https://<cybereason>/visualsearch/query/simple" \
  -H "Content-Type: application/json" \
  -d '{"queryPath":[{"requestedType":"Machine","filters":[{"filters":[{"fieldName":"name","values":["WEB-01"]}]}]}]}'
```

### Step 2: Collect process tree
Get running processes and connections before isolation.

```bash
curl -X POST "https://<cybereason>/visualsearch/query/simple" \
  -H "Content-Type: application/json" \
  -d '{"queryPath":[{"requestedType":"Process","filters":[{"filters":[{"fieldName":"machine.name","values":["WEB-01"]}]}]}]}'
```

### Step 3: Isolate machine
Cybereason isolation blocks network except management.

```bash
curl -X POST "https://<cybereason>/api/v1/machine/isolate" \
  -H "Authorization: Bearer $CYBEREASON_TOKEN" -H "Content-Type: application/json" \
  -d '{"machineId":"<id>"}'
```

### Step 4: Verify
Check machine status.

```bash
curl "https://<cybereason>/api/v1/machine/<id>" \
  -H "Authorization: Bearer $CYBEREASON_TOKEN" | jq '.isolation'
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Cybereason
curl -X POST "https://<tenant>.cybereason.net/rest/visualsearch/query/simple" \
  -H "Content-Type: application/json" \
  -d '{"queryPath":[{"requestedType":"Machine","filters":[{"filters":[{"fieldName":"name","values":["WEB-01"]}]}]}]}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Not collecting process tree first.
- Isolating without confirming machine is online.
- Not scheduling unisolation.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
