---
name: verifying-containment-actions-with-crowdstrike
description: >-
  Confirms containment status and telemetry heartbeat. Use when containment actions in CrowdStrike Falcon must be parsed for evidence, or when an alert needs confirmation from containment actions in CrowdStrike Falcon. Keywords: verifying, containment, actions, with, crowdstrike, analysis, parsing, endpoint security. Do not use for blocking files with crowdstrike - use `blocking-files-with-crowdstrike`.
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

# Verifying Containment Actions with CrowdStrike

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for blocking files with crowdstrike - use `blocking-files-with-crowdstrike`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to CrowdStrike Falcon.

### Step 1: Check status
Verify contained.

```bash
curl "https://api.crowdstrike.com/devices/entities/devices/v2?ids=<device_id>" -H "Authorization: Bearer $CS_TOKEN" | jq '{status: .resources[0].status}'
```

### Step 2: Verify telemetry
Confirm data flows.

```bash
curl "https://api.crowdstrike.com/detect/queries/detects/v1?filter=device.device_id:'<id>'&limit=1" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0].timestamp'
```

### Step 3: Check re-compromise
Look for new indicators.

```bash
curl "https://api.crowdstrike.com/detect/queries/detects/v1?filter=device.device_id:'<id>'" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources | length'
```
Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Only checking status.
- Not verifying re-compromise.
- Ignoring last_seen.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
