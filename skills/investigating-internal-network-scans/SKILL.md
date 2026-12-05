---
name: investigating-internal-network-scans
description: >-
  Investigates a scan where the source is an internal IP address. An attacker might initiate an internal scan for discovery, lateral movement and more. Attacker's Goals: An attacker can leverage a scan for open ports and vulnerable systems on remote. Focuses on internal scan sources and lateral intent. Use when an alert names internal network scans and the scope is unknown, or when a timeline is needed for internal network scans. Keywords: investigating, internal, network, scans, investigation, triage, network security. Do not use for investigating network scan alerts - use `investigating-network-scan-alerts`.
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

# Investigating Internal Network Scans

## When to Use

- An alert names internal network scans and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating network scan alerts - use `investigating-network-scan-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Network monitoring.

### Step 1: Identify internal source
Find scanning host.

```bash
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' -T fields -e ip.src | awk '$1 ~ /^10\./ || $1 ~ /^192\.168\./ {print $1}' | sort | uniq -c | sort -rn
```

### Step 2: Check authorization
Determine if legitimate.

```bash
index=* src_ip="10.0.1.50" | stats count by user, action | sort -count
```

### Step 3: Identify targets
Find what is scanned.

```bash
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' -T fields -e ip.src -e ip.dst | sort | uniq -c | sort -rn
```

### Step 4: Contain if unauthorized
Isolate and investigate.
Platform Commands

```bash
# Find internal hosts scanning
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' \
  -T fields -e ip.src -e ip.dst | \
  awk '$1 ~ /^10\./ || $1 ~ /^192\.168\./ {print $1}' | sort | uniq -c | sort -rn
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Not checking authorization.
- Not identifying tool.
- Ignoring targets.
- Not correlating auth.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
