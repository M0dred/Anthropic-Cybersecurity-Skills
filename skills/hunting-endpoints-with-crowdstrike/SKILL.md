---
name: hunting-endpoints-with-crowdstrike
description: >-
  Uses Falcon Search Endpoints by hash, IP, or domain. Use when activity related to endpoints through CrowdStrike Falcon is suspected elsewhere in the estate, or when a hunt needs queries for endpoints through CrowdStrike Falcon. Keywords: hunting, endpoints, with, crowdstrike, detection, endpoint security. Do not use for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.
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

# Hunting Endpoints with CrowdStrike

## When to Use

- A threat report or incident suggests endpoints through CrowdStrike Falcon may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for isolating endpoints with crowdstrike - use `isolating-endpoints-with-crowdstrike`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to CrowdStrike Falcon.

### Step 1: Build search
By hash, IP, domain.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 2: Get device details
For each hit.

```bash
curl "https://api.crowdstrike.com/devices/entities/devices/v2?ids=<id>" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0]'
```

### Step 3: Check detections
Related alerts.

```bash
curl "https://api.crowdstrike.com/detect/queries/detects/v1?filter=device.device_id:'<id>'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 4: Contain if malicious
Isolate confirmed devices.
Platform Commands

```bash
# Search fleet by hash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" \
  -H "Authorization: Bearer $CS_TOKEN"
# Get device details
curl "https://api.crowdstrike.com/devices/entities/devices/v2?ids=<device_id>" \
  -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0] | {hostname, status, os_version}'
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- One indicator type only.
- Ignoring offline devices.
- False positives from security tools.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
