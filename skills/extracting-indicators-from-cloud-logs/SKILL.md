---
name: extracting-indicators-from-cloud-logs
description: >-
  Extract indicators from a given AWS CloudTrail or GCP Logging event. Extracts IOCs from CloudTrail and GCP audit logs. Use when indicators from cloud logs must be parsed for evidence, or when an alert needs confirmation from indicators from cloud logs. Keywords: extracting, indicators, from, cloud, logs, analysis, parsing, cloud security. Do not use for extracting indicators from files - use `extracting-indicators-from-files`.
domain: cybersecurity
subdomain: cloud-security
tags:
- cloud-security
- aws
- azure
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AC-05
- DE.CM-01
- RS.MI-01
mitre_attack:
- T1078.004
- T1530
- T1562.008
---

# Extracting Indicators From Cloud Logs

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for extracting indicators from files - use `extracting-indicators-from-files`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to CloudTrail/GCP logs.

### Step 1: Parse CloudTrail JSON
Extract indicators.

```bash
cat cloudtrail.json | jq -r '.Events[].CloudTrailEvent' | grep -oE "([0-9]{1,3}\.){3}[0-9]{1,3}" | sort -u
```

### Step 2: Extract from GuardDuty
Pull finding indicators.

```bash
aws guardduty list-findings --detector-id $DET --query 'FindingIds' --output text
```

### Step 3: Extract from GCP audit
Parse GCP logs.

```bash
gcloud logging read "protoPayload.authenticationInfo.principalEmail:user@example.com" --limit=50 --format=json | jq -r '.[].protoPayload.authenticationInfo.principalEmail'
```

### Step 4: Normalize and deduplicate
Clean and dedupe.

```bash
grep -oE "([0-9]{1,3}\.){3}[0-9]{1,3}" cloudtrail.json | sort -u > ips.txt
```
Platform Commands

```bash
# Extract IPs from CloudTrail JSON
cat cloudtrail.json | jq -r '.Events[].CloudTrailEvent' | \
  grep -oE '\b([0-9]{1,3}\.){3}[0-9]{1,3}\b' | sort -u | head -20
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all log sources.
- Ignoring API call patterns.
- Not extracting user identity from logs.
- Not normalizing case.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
