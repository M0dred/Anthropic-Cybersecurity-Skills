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

### Step 1: Preserve the artifact

Hash it before analysis and work on a copy.

### Step 2: Parse

Use the artifact-specific parser; record the tool and version.

### Step 3: Extract

Pull the fields that matter for the investigation, keeping context for each.

### Step 4: Normalize

Map to the shared schema, de-duplicate, and mark confidence.

### Step 5: Report

Write findings with the evidence path, the commands used, and the limits of the analysis.

## Vendor Variants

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

- Analyzing the original instead of a copy.
- Claiming content that is encrypted or truncated.
- Dropping context when de-duplicating.
- No tool version, so the result is not reproducible.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
