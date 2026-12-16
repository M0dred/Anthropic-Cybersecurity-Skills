---
name: isolating-endpoints-with-crowdstrike
description: >-
  Uses Falcon contain and lift_containment with device IDs. Use when an active incident requires endpoints through CrowdStrike Falcon to be cut off, or when a detection names endpoints through CrowdStrike Falcon and containment is authorized. Keywords: isolating, endpoints, with, crowdstrike, containment, response, endpoint security. Do not use for hunting endpoints with crowdstrike - use `hunting-endpoints-with-crowdstrike`.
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

# Isolating Endpoints with CrowdStrike

## When to Use

- An intrusion is active and endpoints through CrowdStrike Falcon must be cut off now.
- A detection or analyst decision requires endpoints through CrowdStrike Falcon to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for hunting endpoints with crowdstrike - use `hunting-endpoints-with-crowdstrike`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to CrowdStrike Falcon.

### Step 1: Confirm the device is online and healthy
Query the device status before isolating. An offline device cannot be contained.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=hostname:'WEB-01'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 2: Capture volatile evidence
Collect process list, network connections, and recent detections.

```bash
curl "https://api.crowdstrike.com/processes/entities/processes/v1?filter=device_id:'<id>'" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[] | {filename, command_line, parent}'
```

### Step 3: Isolate the endpoint
Use contain. Blocks all network except Falcon control channel.

```bash
curl -X POST "https://api.crowdstrike.com/devices/entities/devices-actions/v2?action_name=contain" -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" -d '{"ids":["<device_id>"]}'
```

### Step 4: Verify containment
Confirm status changed to contained and telemetry flows.

```bash
curl "https://api.crowdstrike.com/devices/entities/devices/v2?ids=<device_id>" -H "Authorization: Bearer $CS_TOKEN" | jq '{status: .resources[0].status}'
```

### Step 5: Record and schedule unisolation
Document containment time, reason, rollback. Schedule unisolation after remediation.
Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Verifying only API response without checking telemetry.
- Not capturing evidence before isolation.
- Not scheduling unisolation.
- Isolating an offline device.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
