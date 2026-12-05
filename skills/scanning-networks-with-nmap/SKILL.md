---
name: scanning-networks-with-nmap
description: >-
  That conducts a single port NMAP scan and returns results to the parent playbook. Covers 1 vendor variants: Nmap. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: scanning, networks, with, nmap, network security. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Scanning Networks with Nmap

## When to Use

- The environment uses one of: Nmap.
- scanning networks with nmap must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Nmap.

### Step 1: Full port scan
Scan all ports.

```bash
nmap -Pn -sS -p- --min-rate 1000 -oA scan-203.0.113.10 203.0.113.10
```

### Step 2: Service detection
Identify services and versions.

```bash
nmap -Pn -sV -p 22,80,443 -oA scan-services 203.0.113.10
```

### Step 3: Vulnerability scan
Run NSE scripts.

```bash
nmap --script vuln -p 80,443 203.0.113.10
```

### Step 4: Parse results
Extract findings.

```bash
grep -E "open|filtered" scan-203.0.113.10.nmap
```
Vendor Variants

### NMAP - Single Port Scan

Source pack: Nmap

That conducts a single port NMAP scan and returns results to the parent playbook.

Inputs:

- `RemoteIP`: Remote IP address in an incident/alert.
- `RemotePort`: Remote port number in an incident/alert.
- `NMAPOptions`: Options to be used for an Nmap scan. (We do "-p\<RemotePort>" by default and recommend using "-Pn" to skip a ping check.)

## Platform Commands

```bash
# Nmap: full port scan
nmap -Pn -sS -p- --min-rate 1000 -oA scan-203.0.113.10 203.0.113.10

# Service version detection
nmap -Pn -sV -p 22,80,443 -oA scan-services 203.0.113.10

# Vulnerability scan with NSE
nmap --script vuln -p 80,443 203.0.113.10
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not scanning all ports - services hide on unusual ports.
- Ignoring UDP - many services run on UDP.
- Not running vuln scripts - open port is not enough.
- Not scanning from multiple vantage points.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
