---
name: detecting-beaconing-from-timestamp-intervals
description: >-
  Analyze a list of Unix timestamps in milliseconds, to detect simple patterns of consistency or high frequency. The script can aid in the investigation of multi-event alerts that contain a list of timestamps. Uses connection timestamps and coefficient of variation. Use when activity related to beaconing from timestamp intervals is suspected elsewhere in the estate, or when a hunt needs queries for beaconing from timestamp intervals. Keywords: detecting, beaconing, from, timestamp, intervals, hunting, detection, threat hunting. Do not use for extracting indicators from files - use `extracting-indicators-from-files`.
domain: cybersecurity
subdomain: threat-hunting
tags:
- threat-hunting
- siem
- detection
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- DE.AE-02
- DE.AE-07
mitre_attack:
- T1071
- T1059
- T1021
---

# Detecting Beaconing From Timestamp Intervals

## When to Use

- A threat report or incident suggests beaconing from timestamp intervals may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for extracting indicators from files - use `extracting-indicators-from-files`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Network analysis.

### Step 1: Extract timestamps
Pull SYN times.

```bash
tshark -r capture.pcapng -Y "tcp.flags.syn==1 && tcp.flags.ack==0" -T fields -e frame.time_epoch -e ip.src -e ip.dst | sort -k2
```

### Step 2: Calculate intervals
Compute inter-arrival.

```python
intervals = [b - a for a, b in zip(times, times[1:])]
mean = sum(intervals) / len(intervals)
cv = (sum((x - mean)**2 for x in intervals) / (len(intervals)-1)) ** 0.5 / mean
```

### Step 3: Classify
CV < 0.2 = beacon.

```python
if cv < 0.2: print("beacon")
elif cv < 0.5: print("scheduled")
else: print("human")
```
Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Not extracting timestamps correctly.
- Ignoring jitter.
- Not classifying CV properly.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
