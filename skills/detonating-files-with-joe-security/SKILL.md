---
name: detonating-files-with-joe-security
description: >-
  Detonates one or more files using the Joe Security - Joe Sandbox integration. Returns relevant reports to the War Room and file reputations to the context data. All file types are supported. Covers 1 vendor variants: Joe Security. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: detonating, files, with, joe, security, malware analysis. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Detonating Files with Joe Security

## When to Use

- The environment uses one of: Joe Security.
- detonating files with joe security must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Joe Sandbox.

### Step 1: Submit file
Upload.

```bash
curl -X POST "https://jbxcloud.joesecurity.org/api/v2/analysis/submit" -H "API-KEY: $JOE_KEY" -F "sample=@sample.bin"
```

### Step 2: Get verdict
Fetch results.

```bash
curl "https://jbxcloud.joesecurity.org/api/v2/analysis/info?webid=<id>" -H "API-KEY: $JOE_KEY" | jq '.data[0].verdict'
```

### Step 3: Extract IOCs
Pull indicators.

```bash
curl "https://jbxcloud.joesecurity.org/api/v2/analysis/info?webid=<id>" -H "API-KEY: $JOE_KEY" | jq '.data[0].iocs'
```
Platform Commands

```bash
# Joe Sandbox: submit file
curl -X POST "https://jbxcloud.joesecurity.org/api/v2/analysis/submit" \
  -H "API-KEY: $JOE_KEY" -F "sample=@sample.bin"
# Get verdict
curl "https://jbxcloud.joesecurity.org/api/v2/analysis/info?webid=<id>" \
  -H "API-KEY: $JOE_KEY" | jq '.data[0].verdict'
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
