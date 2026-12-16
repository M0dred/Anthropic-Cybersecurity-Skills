---
name: discovering-iot-devices-on-network
description: >-
  Discovers and inventories IoT devices on the network: passive fingerprinting by MAC OUI and protocol behavior, active scanning of IoT VLANs, device classification, and shadow IoT detection. Use when building an IoT inventory, when unknown devices appear on the network, when segmenting IoT traffic, or when assessing IoT attack surface. Keywords: IoT discovery, device fingerprinting, shadow IoT, IoT inventory, MAC OUI.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: network-security
tags:
- networksecurity
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Discovering IoT Devices on Network

## When to Use

- IoT devices need discovery, inventory, or classification
- An analyst needs a repeatable procedure with verification steps.
- The task involves network security and requires documented evidence.

**Do not use** for tasks outside network security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Network discovery.

### Step 1: Passive discovery
DHCP, ARP, mDNS.

```bash
cat /var/lib/dhcp/dhcpd.leases | grep -E "lease|hardware ethernet|hostname"
ip neigh show
avahi-browse -a -t
```

### Step 2: Active discovery
Scan IoT protocols.

```bash
nmap -sn 192.168.1.0/24 -oG hosts.gnmap
nmap -sV -p 23,80,443,554,1883,8883,5683 192.168.1.0/24
```

### Step 3: Classify devices
Identify device types.

```bash
curl -sS "https://api.macvendors.com/$MAC"
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not scanning all protocols - IoT uses many ports.
- Ignoring mDNS/SSDP - they reveal device names.
- Not classifying by OUI - vendor reveals device type.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
