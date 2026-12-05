---
name: searching-endpoints-by-hash
description: >-
  Hunt using available tools. Searches the EDR fleet by hash. Use when activity related to endpoints by hash is suspected elsewhere in the estate, or when a hunt needs queries for endpoints by hash. Keywords: searching, endpoints, hash, hunting, detection, endpoint security. Do not use for searching endpoints by cve - use `searching-endpoints-by-cve`.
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

# Searching Endpoints by Hash

## When to Use

- A threat report or incident suggests endpoints by hash may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for searching endpoints by cve - use `searching-endpoints-by-cve`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to EDR platforms.

### Step 1: Search by hash
Query the fleet for endpoints with the file.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 2: Get device details
For each hit, pull device info.

```bash
curl "https://api.crowdstrike.com/devices/entities/devices/v2?ids=<id>" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0] | {hostname, status, last_seen}'
```

### Step 3: Check for detections
Look for related alerts.

```bash
curl "https://api.crowdstrike.com/detect/queries/detects/v1?filter=device.device_id:'<id>'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 4: Contain if malicious
Isolate confirmed devices.
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# CrowdStrike: search the fleet by hash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" \
  -H "Authorization: Bearer $CS_TOKEN"
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Searching only one EDR - multiple agents may exist.
- Ignoring offline devices.
- Not checking for false positives from security tools.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
