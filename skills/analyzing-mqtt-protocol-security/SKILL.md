---
name: analyzing-mqtt-protocol-security
description: >-
  Analyzes MQTT protocol security for IoT messaging: intercept MQTT traffic, test broker authentication, detect unauthorized topic subscription, and assess TLS implementation. Use when MQTT brokers are deployed, when IoT messaging security is assessed, when unauthorized devices subscribe to topics, or when building secure IoT messaging. Keywords: MQTT security, IoT messaging, broker security, topic security, IoT protocol.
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

# Analyzing MQTT Protocol Security

## When to Use

- MQTT protocol security needs assessment or monitoring
- An analyst needs a repeatable procedure with verification steps.
- The task involves network security and requires documented evidence.

**Do not use** for tasks outside network security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to MQTT protocol.

### Step 1: Discover brokers
Find MQTT brokers on the network.

```bash
nmap -p 1883,8883 --open 10.0.0.0/24
```

### Step 2: Test authentication
Check if anonymous connections are allowed.

```bash
mosquitto_sub -h broker.example.com -t "#" -v -C 5
```

### Step 3: Capture and inspect
Monitor topic subscriptions.

```bash
tshark -i eth0 -f "tcp port 1883" -Y mqtt -T fields -e mqtt.topic -e mqtt.msg
```

### Step 4: Check TLS
Verify encrypted transport.

```bash
openssl s_client -connect broker.example.com:8883 -showcerts </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not testing for anonymous access.
- Ignoring unencrypted topics.
- Not checking for command injection in payloads.
- Not verifying TLS is required.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
