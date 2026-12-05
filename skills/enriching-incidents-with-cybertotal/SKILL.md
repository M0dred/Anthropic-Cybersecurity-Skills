---
name: enriching-incidents-with-cybertotal
description: >-
  Automatically enriches indicators (including IPs, URLs, domains; MD5, SHA-1, and SHA-256 file hashes). Playbook input: the indicators you want to enrich. Playbook output: detection engine results, positive detections, detection ratios; as well as severity, confidence, and threat scores. Covers 1 vendor variants: CyberTotal. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: enriching, incidents, with, cybertotal, threat intelligence. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Enriching Incidents with Cybertotal

## When to Use

- The environment uses one of: CyberTotal.
- enriching incidents with cybertotal must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to CyberTotal.

### Step 1: Enrich IP
Query reputation for IP addresses.

```bash
curl -sS "https://api.cybertotal.com/v1/ip/203.0.113.10" \
  -H "Authorization: Bearer $CYBERTOTAL_TOKEN" | jq '{reputation, asn, country, threats}'
```

### Step 2: Enrich domain
Query reputation for domains.

```bash
curl -sS "https://api.cybertotal.com/v1/domain/evil.example" \
  -H "Authorization: Bearer $CYBERTOTAL_TOKEN" | jq '{reputation, registrar, created, threats}'
```

### Step 3: Enrich hash
Query reputation for file hashes.

```bash
curl -sS "https://api.cybertotal.com/v1/file/<sha256>" \
  -H "Authorization: Bearer $CYBERTOTAL_TOKEN" | jq '{reputation, malware_family, size}'
```
Vendor Variants

### CyberTotal Auto Enrichment - CyCraft

Source pack: CyberTotal

Automatically enriches indicators (including IPs, URLs, domains; MD5, SHA-1, and SHA-256 file hashes). Playbook input: the indicators you want to enrich. Playbook output: detection engine results, positive detections, detection ratios; as well as severity, confidence, and threat scores.

Inputs:

- `Domain`: The input domain will be searched automatically on CyberTotal to retrieve reputation data.
- `IP`: The input IP will be searched automatically on CyberTotal and to retrieve reputation data.
- `URL`: The input URL will be searched automatically on CyberTotal to retrieve reputation data.
- `MD5`: The input MD5 will be searched automatically on CyberTotal to retrieve reputation data.
- `SHA1`: The input SHA1 will be searched automatically on CyberTotal to retrieve reputation data.
- `SHA256`: The input SHA256 will be searched automatically on CyberTotal to retrieve reputation data.
- `threshold`: Threshold for reputation commands. default is 10.

## Platform Commands

```bash
# CyberTotal: enrich an IP
curl -sS "https://api.cybertotal.com/v1/ip/203.0.113.10" \
  -H "Authorization: Bearer $CYBERTOTAL_TOKEN" | jq '{reputation, asn, country, threats}'

# Enrich a domain
curl -sS "https://api.cybertotal.com/v1/domain/evil.example" \
  -H "Authorization: Bearer $CYBERTOTAL_TOKEN"
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Trusting a single source.
- Not checking all entity types - IP, domain, and hash.
- Not recording lookup time.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
