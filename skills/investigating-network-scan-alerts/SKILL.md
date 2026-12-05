---
name: investigating-network-scan-alerts
description: >-
  Handles external and internal scanning alerts. Attacker's Goals: Adversaries may attempt to get a listing of services running on remote hosts, including those that may be vulnerable to remote software exploitation. Methods to acquire this information. Focuses on external scan sources and targeted ports. Use when an alert names network-scan alerts and the scope is unknown, or when a timeline is needed for network-scan alerts. Keywords: investigating, network, scan, alerts, investigation, triage, network security. Do not use for investigating port scan alerts - use `investigating-port-scan-alerts`.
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

# Investigating Network Scan Alerts

## When to Use

- An alert names network-scan alerts and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating port scan alerts - use `investigating-port-scan-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Firewall and IDS.

### Step 1: Identify source and target
Find scanning source and ports.

```bash
tcpdump -r capture.pcapng -nn 'tcp[tcpflags] & tcp-syn != 0' | awk '{print $3, $5}' | sort | uniq -c | sort -rn | head -20
```

### Step 2: Determine scan type
SYN, ACK, or full.

```bash
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' -T fields -e ip.src -e tcp.dstport | sort | uniq -c | sort -rn
```

### Step 3: Enrich source
Check if malicious.

```bash
python3 scripts/agent.py --type ip --value 203.0.113.10
```

### Step 4: Block if malicious
Add to firewall blocklist.
Platform Commands

```bash
# Identify scan source and targeted ports
tcpdump -r capture.pcapng -nn 'tcp[tcpflags] & tcp-syn != 0' | \
  awk '{print $3, $5}' | sort | uniq -c | sort -rn | head -20
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Not checking scan type.
- Not enriching before blocking.
- Ignoring internal scans.
- Not correlating exploitation.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
