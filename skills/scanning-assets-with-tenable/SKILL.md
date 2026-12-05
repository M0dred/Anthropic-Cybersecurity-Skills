---
name: scanning-assets-with-tenable
description: >-
  Launches an existing Tenable.sc scan by scan ID and waits for the scan to finish by polling its status in pre-defined intervals. Covers 4 vendor variants: Cortex Attack Surface Management, RiskIQ Digital Footprint, Tenable Vulnerability Management (formerly Tenable.io), Tenable.sc. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: scanning, assets, with, tenable, vulnerability management. Do not use for the vendor-neutral procedure - use the matching generic skill.
domain: cybersecurity
subdomain: vulnerability-management
tags:
- vulnerability-management
- cve
- remediation
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- PR.IP-12
- RS.MI-02
mitre_attack:
- T1190
- T1203
- T1068
---

# Scanning Assets with Tenable

## When to Use

- The environment uses one of: Cortex Attack Surface Management, RiskIQ Digital Footprint, Tenable Vulnerability Management (formerly Tenable.io), Tenable.sc.
- scanning assets with tenable must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Tenable.io.

### Step 1: Launch scan
Start scan.

```bash
curl -X POST "https://cloud.tenable.com/scans" -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" -H "Content-Type: application/json" -d '{"uuid":"<template>","settings":{"name":"INC-1234","text_targets":"203.0.113.10"}}'
```

### Step 2: Poll
Wait for completion.

```bash
curl -sS "https://cloud.tenable.com/scans/<scan_id>" -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" | jq '.status'
```

### Step 3: Fetch
Download results.

```bash
curl -sS "https://cloud.tenable.com/scans/<scan_id>/export" -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" -o export.csv
```
Platform Commands

```bash
# Tenable.io: launch a scan
curl -sS -X POST "https://cloud.tenable.com/scans" \
  -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" \
  -H "Content-Type: application/json" \
  -d '{"uuid":"<template-uuid>","settings":{"name":"INC-1234","text_targets":"203.0.113.10"}}'

# Get scan status
curl -sS "https://cloud.tenable.com/scans/<scan_id>" \
  -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" | jq '.status'
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not polling for completion.
- Not checking coverage.
- Ignoring scan credentials.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
