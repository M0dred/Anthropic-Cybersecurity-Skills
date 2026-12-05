---
name: enriching-endpoints-during-investigation
description: >-
  Enrich an endpoint by hostname using one or more integrations. Adds EDR inventory, risk score, and last-seen. Use when an alert names endpoints during an investigation and context is needed before a decision, or when a block or escalation depends on endpoints during an investigation reputation. Keywords: enriching, endpoints, during, investigation, enrichment, reputation, threat intelligence. Do not use for enriching user accounts during investigation - use `enriching-user-accounts-during-investigation`.
domain: cybersecurity
subdomain: threat-intelligence
tags:
- threat-intelligence
- ioc
- enrichment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- DE.AE-02
- RS.AN-03
mitre_attack:
- T1588.001
- T1071
- T1595
---

# Enriching Endpoints During Investigation

## When to Use

- A detection names endpoints during an investigation and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching user accounts during investigation - use `enriching-user-accounts-during-investigation`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to EDR platforms.

### Step 1: Get endpoint details
Pull device info from EDR.

```bash
# CrowdStrike
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=hostname:'WEB-01'" -H "Authorization: Bearer $CS_TOKEN"

# Defender
curl "https://api.securitycenter.microsoft.com/api/machines?$filter=computerDnsName eq 'WEB-01'" -H "Authorization: Bearer $MDE_TOKEN"
```

### Step 2: Check recent detections
Look for alerts on this endpoint.

```bash
curl "https://api.crowdstrike.com/detect/queries/detects/v1?filter=device.device_id:'<id>'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 3: Get process tree
Review running processes.

```bash
curl "https://api.crowdstrike.com/processes/entities/processes/v1?filter=device_id:'<id>'" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[] | {filename, command_line}'
```

### Step 4: Check network connections
Review active connections.

```bash
curl "https://api.crowdstrike.com/devices/entities/device-network/v1?filter=device_id:'<id>'" -H "Authorization: Bearer $CS_TOKEN"
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# CrowdStrike: device details for a host
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=hostname:'WEB-01'" \
  -H "Authorization: Bearer $CS_TOKEN"
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Only checking current state - missing historical activity.
- Not checking for lateral movement from this endpoint.
- Ignoring process tree anomalies.
- Not correlating with authentication logs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
