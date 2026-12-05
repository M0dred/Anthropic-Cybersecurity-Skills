---
name: investigating-port-scan-alerts
description: >-
  Investigates a port scan incident. The incident may originate from outside or within the network. Focuses on port-scan patterns and follow-on exploitation. Use when an alert names port-scan alerts and the scope is unknown, or when a timeline is needed for port-scan alerts. Keywords: investigating, port, scan, alerts, investigation, triage, network security. Do not use for investigating network scan alerts - use `investigating-network-scan-alerts`.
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

# Investigating Port Scan Alerts

## When to Use

- An alert names port-scan alerts and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating network scan alerts - use `investigating-network-scan-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Firewall and IDS.

### Step 1: Identify scan pattern
Determine type and scope.

```bash
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' -T fields -e ip.src -e tcp.dstport | sort | uniq -c | sort -rn | head -20
```

### Step 2: Check follow-up
Look for exploitation.

```bash
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==1' -T fields -e ip.src -e ip.dst | head -20
```

### Step 3: Enrich source
Check if malicious.

```bash
python3 scripts/agent.py --type ip --value 203.0.113.10
```

### Step 4: Block if malicious
Add to firewall blocklist.
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Top talkers by SYN count
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' \
  -T fields -e ip.src -e tcp.dstport | sort | uniq -c | sort -rn | head -20
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Not checking follow-up.
- Not enriching before blocking.
- Ignoring internal scans.
- Not correlating vulns.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
