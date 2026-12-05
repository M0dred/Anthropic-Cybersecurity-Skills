---
name: detonating-files-with-crowdstrike-sandbox
description: >-
  Uploads, detonates, and analyzes files for the CrowdStrike Falcon Intelligence Sandbox. Covers 1 vendor variants: CrowdStrike Falcon Intelligence Sandbox. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: detonating, files, with, crowdstrike, sandbox, malware analysis. Do not use for the vendor-neutral procedure - use the matching generic skill.
domain: cybersecurity
subdomain: malware-analysis
tags:
- malware-analysis
- sandbox
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
mitre_attack:
- T1078
---

# Detonating Files with CrowdStrike Sandbox

## When to Use

- The environment uses one of: CrowdStrike Falcon Intelligence Sandbox.
- detonating files with crowdstrike sandbox must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to CrowdStrike Sandbox.

### Step 1: Submit sample
Upload for analysis.

```bash
curl -X POST "https://falcon.crowdstrike.com/samples/submit" -H "Authorization: Bearer $CS_TOKEN" -F "file=@sample.bin"
```

### Step 2: Get verdict
Fetch analysis results.

```bash
curl "https://falcon.crowdstrike.com/samples/relations/<sha256>" -H "Authorization: Bearer $CS_TOKEN" | jq '.submissions[0].verdict_str'
```

### Step 3: Extract IOCs
Pull indicators from report.

```bash
curl "https://falcon.crowdstrike.com/samples/relations/<sha256>" -H "Authorization: Bearer $CS_TOKEN" | jq '.submissions[0].domains'
```
Vendor Variants

### CrowdStrike Falcon Intelligence Sandbox Detonate and Analyze File

Source pack: CrowdStrike Falcon Intelligence Sandbox

Uploads, detonates, and analyzes files for the CrowdStrike Falcon Intelligence Sandbox.

Inputs:

- `File`: The details of the file to detonate.
- `AlertOS`: The operating system for which the alert was raised.Possible values: Windows Linux* Android

## Platform Commands

```bash
# Falcon Sandbox: submit sample
curl -X POST "https://falcon.crowdstrike.com/samples/submit" \
  -H "Authorization: Bearer $CS_TOKEN" -F "file=@sample.bin"
# Get verdict
curl "https://falcon.crowdstrike.com/samples/relations/<sha256>" \
  -H "Authorization: Bearer $CS_TOKEN" | jq '.submissions[0].verdict_str'
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not waiting for full analysis.
- Not extracting IOCs.
- Ignoring verdict confidence.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
