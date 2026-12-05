---
name: hunting-sunburst-backdoor
description: >-
  Sources. Uses the SUNBURST backdoor indicators. Use when activity related to the SUNBURST backdoor is suspected elsewhere in the estate, or when a hunt needs queries for the SUNBURST backdoor. Keywords: hunting, sunburst, backdoor, detection, threat hunting. Do not use for hunting cloud persistence - use `hunting-cloud-persistence`.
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

# Hunting SUNBURST Backdoor

## When to Use

- A threat report or incident suggests the SUNBURST backdoor may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for hunting cloud persistence - use `hunting-cloud-persistence`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to SIEM and EDR.

### Step 1: Load SUNBURST indicators
Get known C2 IPs and hashes from public sources.

```bash
curl -sS "https://raw.githubusercontent.com/fireeye/sunburst_countermeasures/master/indicators.json" | jq '.[]'
```

### Step 2: Search for C2 traffic
Look for connections to known C2 infrastructure.

```bash
index=* (dest_ip="13.64.190.132" OR dest_ip="18.220.85.42") | stats count by host, user, dest_ip | sort -count
```

### Step 3: Search for backdoor artifacts
Look for known file paths and registry keys.

```bash
# File paths
index=* file_path:"*SolarWinds*" OR file_path:"*Orion*" | stats count by host, file_path

# Registry
index=* registry_path:"*SolarWinds*" | stats count by host
```

### Step 4: Check for lateral movement
Look for subsequent activity from infected hosts.

```bash
index=* (host="infected-host") earliest=-24h | stats count by action, destination | sort -count
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```spl
index=* (SUNBURST OR "SolarWinds.Orion.Core.BusinessLayer.dll")
| stats count by host, user, dest
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Only checking current indicators - SUNBURST evolved.
- Not checking for living-off-the-land techniques.
- Ignoring encrypted C2 traffic - metadata may be enough.
- Not correlating with patch status.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
