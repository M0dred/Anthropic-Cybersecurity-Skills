---
name: isolating-endpoints-with-cortex-xdr
description: >-
  Accepts an XDR endpoint ID and isolates it using the ' XDR - Investigation and Response' integration. Uses XDR endpoints/isolate with endpoint IDs. Use when an active incident requires endpoints through Cortex XDR to be cut off, or when a detection names endpoints through Cortex XDR and containment is authorized. Keywords: isolating, endpoints, with, cortex, xdr, containment, response, endpoint security. Do not use for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.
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

# Isolating Endpoints with Cortex XDR

## When to Use

- An intrusion is active and endpoints through Cortex XDR must be cut off now.
- A detection or analyst decision requires endpoints through Cortex XDR to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Cortex XDR.

### Step 1: Confirm connected
Endpoint reporting.

```bash
curl -X POST "https://api-<tenant>.xdr.us.paloaltonetworks.com/public_api/v1/endpoints/get_endpoint" -H "Authorization: $XDR_TOKEN" -H "Content-Type: application/json" -d '{"request_data":{"filters":[{"field":"endpoint_name","operator":"contains","value":"WEB-01"}]}}'
```

### Step 2: Collect alert context
Alerts and causality.

```bash
curl -X POST "https://api-<tenant>.xdr.us.paloaltonetworks.com/public_api/v1/alerts/get_alerts" -H "Authorization: $XDR_TOKEN" -H "Content-Type: application/json" -d '{"request_data":{"filters":[{"field":"endpoint_id","operator":"in","value":["<id>"]}]}}'
```

### Step 3: Isolate
Blocks all except XDR channel.

```bash
curl -X POST "https://api-<tenant>.xdr.us.paloaltonetworks.com/public_api/v1/endpoints/isolate" -H "Authorization: $XDR_TOKEN" -H "Content-Type: application/json" -d '{"request_data":{"endpoint_id":"<id>"}}'
```

### Step 4: Verify
Status check.

```bash
curl -X POST "https://api-<tenant>.xdr.us.paloaltonetworks.com/public_api/v1/endpoints/get_endpoint" -H "Authorization: $XDR_TOKEN" -H "Content-Type: application/json" -d '{"request_data":{"filters":[{"field":"endpoint_id","operator":"in","value":["<id>"]}]}}'
```
Platform Commands

```bash
# XDR: isolate
curl -X POST "https://api-<tenant>.xdr.us.paloaltonetworks.com/public_api/v1/endpoints/isolate" \
  -H "Authorization: $XDR_TOKEN" -H "Content-Type: application/json" \
  -d '{"request_data":{"endpoint_id":"<id>"}}'
# Verify
curl -X POST "https://api-<tenant>.xdr.us.paloaltonetworks.com/public_api/v1/endpoints/get_endpoint" \
  -H "Authorization: $XDR_TOKEN" -H "Content-Type: application/json" \
  -d '{"request_data":{"filters":[{"field":"endpoint_id","operator":"in","value":["<id>"]}]}}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Isolating before collecting context.
- Not checking critical server.
- Not verifying telemetry.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
