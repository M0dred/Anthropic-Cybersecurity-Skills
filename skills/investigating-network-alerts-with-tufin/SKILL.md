---
name: investigating-network-alerts-with-tufin
description: >-
  Example Playbook utilizing the Tufin integration to enrich a network alert and perform containment, if needed. Requires the following incident details: Source IP, Destination IP, Destination Ports. Covers 1 vendor variants: Tufin. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: investigating, network, alerts, with, tufin, network security. Do not use for the vendor-neutral procedure - use the matching generic skill.
domain: cybersecurity
subdomain: network-security
tags:
- network-security
- firewall
- containment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AC-05
- DE.CM-01
- RS.MI-01
mitre_attack:
- T1595
- T1071
- T1105
---

# Investigating Network Alerts with Tufin

## When to Use

- The environment uses one of: Tufin.
- investigating network alerts with tufin must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Tufin SecureTrack.

### Step 1: Check compliance
Verify path.

```bash
curl -sS "https://<tufin>/securetrack/api/network_zones" -H "Authorization: Basic $TUFIN_AUTH"
```

### Step 2: Search rules
Find matching rules.

```bash
curl -sS "https://<tufin>/securetrack/api/rules/search?ip=203.0.113.10" -H "Authorization: Basic $TUFIN_AUTH"
```

### Step 3: Check violations
Identify violations.

```bash
curl -sS "https://<tufin>/securetrack/api/compliance?ip=203.0.113.10" -H "Authorization: Basic $TUFIN_AUTH"
```
Vendor Variants

### Tufin - Investigate Network Alert

Source pack: Tufin

Example Playbook utilizing the Tufin integration to enrich a network alert and perform containment, if needed. Requires the following incident details: Source IP, Destination IP, Destination Ports.

## Platform Commands

```bash
# Tufin: check network path compliance
curl -sS "https://<tufin>/securetrack/api/network_zones" \
  -H "Authorization: Basic $TUFIN_AUTH" | jq '.network_zones[] | {name, id}'

# Search for a rule matching an IP
curl -sS "https://<tufin>/securetrack/api/rules/search?ip=203.0.113.10" \
  -H "Authorization: Basic $TUFIN_AUTH"
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Only checking current rules.
- Not checking violations.
- Ignoring topology.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
