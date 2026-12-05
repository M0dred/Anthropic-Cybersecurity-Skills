---
name: hunting-indicators-with-fireeye-hx
description: >-
  Facilitates threat hunting and detection of IOCs within FireEye Endpoint Security (HX) utilizing three . The query FireEye HX for different indicators including files, traffic, and execution flows indicators. Note that multiple search values should be. Uses HX IOC sweeps across host sets. Use when activity related to indicators through FireEye HX is suspected elsewhere in the estate, or when a hunt needs queries for indicators through FireEye HX. Keywords: hunting, indicators, with, fireeye, detection, endpoint security. Do not use for isolating endpoints with fireeye hx - use `isolating-endpoints-with-fireeye-hx`.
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

# Hunting Indicators with FireEye Hx

## When to Use

- A threat report or incident suggests indicators through FireEye HX may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for isolating endpoints with fireeye hx - use `isolating-endpoints-with-fireeye-hx`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to FireEye HX.

### Step 1: Search for IOC across endpoints
Use HX IOC sweep to find indicators on all managed endpoints.

```bash
curl -X POST "https://<hx>/hx/api/v3/searches" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"type":"ioc","ioc_type":"sha256","ioc_value":"<hash>","limit":100}'
```

### Step 2: Review matched hosts
For each hit, get host details and recent activity.

```bash
curl "https://<hx>/hx/api/v3/hosts/<host_id>" \
  -H "Authorization: Bearer $HX_TOKEN" | jq '{hostname, ip, last_checkin}'
```

### Step 3: Collect triage data
Pull forensic artifacts from matched hosts.

```bash
curl -X POST "https://<hx>/hx/api/v3/hosts/<host_id>/triage" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"modules":["basictriage"]}'
```

### Step 4: Contain if malicious
Isolate hosts with confirmed malicious activity.
Platform Commands

```bash
# HX: search for IOC across endpoints
curl -X POST "https://<hx>/hx/api/v3/searches" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"type":"ioc","ioc_type":"hostname","ioc_value":"<hash>","limit":100}'
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Searching only one IOC type - pivot across hash, IP, and domain.
- Not checking offline hosts.
- Ignoring false positives from security tools.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
