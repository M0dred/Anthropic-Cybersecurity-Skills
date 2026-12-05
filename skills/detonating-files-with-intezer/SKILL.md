---
name: detonating-files-with-intezer
description: >-
  Analyzes the given file hash on Intezer Analyze and enriches the file reputation. Supports SHA256, SHA1, and MD5 hashes. Covers 2 vendor variants: Intezer. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: detonating, files, with, intezer, malware analysis. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Detonating Files with Intezer

## When to Use

- The environment uses one of: Intezer.
- detonating files with intezer must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Intezer.

### Step 1: Submit file
Upload for analysis.

```bash
curl -X POST "https://api.intezer.com/v2/files/analysis" -H "Authorization: Api-Key $INTEZER_KEY" -H "Content-Type: application/json" -d '{"sha256":"<hash>"}'
```

### Step 2: Poll for results
Wait for analysis.

```bash
curl "https://api.intezer.com/v2/files/analysis/results/<token>" -H "Authorization: Api-Key $INTEZER_KEY" | jq '.verdict'
```

### Step 3: Extract IOCs
Pull families and indicators.

```bash
curl "https://api.intezer.com/v2/files/analysis/results/<token>" -H "Authorization: Api-Key $INTEZER_KEY" | jq '.families'
```
Vendor Variants

### Intezer - Analyze by hash

Source pack: Intezer

Analyzes the given file hash on Intezer Analyze and enriches the file reputation. Supports SHA256, SHA1, and MD5 hashes.

Inputs:

- `Interval`: How often the polling command should run (in minutes).
- `Timeout`: The amount of time to wait before a timeout occurs (in minutes).
- `hash`: The file hash of the file.

### Intezer - Analyze File and URL

Source pack: Intezer

Analyze Files and URLs on Intezer Analyze.

Inputs:

- `File`: A file object that represents an email attachment.
- `URL`: The URL object.
- `Interval`: How often the polling command should run (in minutes).
- `Timeout`: The amount of time to wait before a timeout occurs (in minutes).

## Platform Commands

```bash
# Intezer: analyze file by hash
curl -X POST "https://api.intezer.com/v2/files/analysis" \
  -H "Authorization: Api-Key $INTEZER_KEY" -H "Content-Type: application/json" \
  -d '{"sha256":"<hash>"}' | jq '.result_token'
# Poll for results
curl "https://api.intezer.com/v2/files/analysis/results/<token>" \
  -H "Authorization: Api-Key $INTEZER_KEY" | jq '.verdict'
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
