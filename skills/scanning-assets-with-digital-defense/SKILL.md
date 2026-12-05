---
name: scanning-assets-with-digital-defense
description: >-
  Pulls IP addresses from the detail value of an incident and check if that asset has been scanned within the past 60 days. If not then it will then prompt the user to perform a scan on the asset. Covers 1 vendor variants: Digital Defense Frontline VM. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: scanning, assets, with, digital, defense, vulnerability management. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Scanning Assets with Digital Defense

## When to Use

- The environment uses one of: Digital Defense Frontline VM.
- scanning assets with digital defense must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Digital Defense Frontline.

### Step 1: List assets
Get asset inventory.

```bash
curl -sS "https://api.digitaldefense.com/v1/assets?ip=203.0.113.10" -H "Authorization: Bearer $DD_TOKEN" | jq '.assets[] | {id, hostname, vulnerabilities}'
```

### Step 2: Trigger scan
Start vulnerability scan.

```bash
curl -X POST "https://api.digitaldefense.com/v1/scans" -H "Authorization: Bearer $DD_TOKEN" -H "Content-Type: application/json" -d '{"targets":["203.0.113.10"],"profile":"standard"}'
```

### Step 3: Get results
Fetch scan findings.

```bash
curl -sS "https://api.digitaldefense.com/v1/scans/$SCAN_ID" -H "Authorization: Bearer $DD_TOKEN" | jq '.results[]'
```
Vendor Variants

### Digital Defense FrontlineVM - Scan Asset Not Recently Scanned

Source pack: Digital Defense Frontline VM

Pulls IP addresses from the detail value of an incident and check if that asset has been scanned within the past 60 days. If not then it will then prompt the user to perform a scan on the asset.

## Platform Commands

```bash
# Digital Defense Frontline VM: list assets
curl -sS "https://api.digitaldefense.com/v1/assets?ip=203.0.113.10" \
  -H "Authorization: Bearer $DD_TOKEN" | jq '.assets[] | {id, hostname, vulnerabilities}'

# Trigger a scan
curl -sS -X POST "https://api.digitaldefense.com/v1/scans" \
  -H "Authorization: Bearer $DD_TOKEN" -H "Content-Type: application/json" \
  -d '{"targets":["203.0.113.10"],"profile":"standard"}'
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not waiting for scan completion.
- Not checking scan coverage.
- Ignoring scan credentials security.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
