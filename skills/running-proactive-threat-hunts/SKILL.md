---
name: running-proactive-threat-hunts
description: >-
  Is the main of the 'Proactive Threat Hunting' pack. It automatically runs during a new hunting session and guides the threat hunter through the session based on the selected hunting method. The available hunting methods are. Runs on a scheduled cadence with a hypothesis per hunt. Use when an incident reaches the proactive threat hunts phase, or when a response plan needs a proactive threat hunts step. Keywords: running, proactive, threat, hunts, incident-response, playbook, threat hunting. Do not use for parsing stix threat intelligence - use `parsing-stix-threat-intelligence`.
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

# Running Proactive Threat Hunts

## When to Use

- An incident has reached the proactive threat hunts phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for parsing stix threat intelligence - use `parsing-stix-threat-intelligence`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to SIEM platforms.

### Step 1: Select a hypothesis
Choose a falsifiable hypothesis from the hunt backlog.

```yaml
id: H-0042
tactic: TA0003
statement: >
  If an adversary establishes persistence via Run keys, we will see
  reg add commands writing to HKCU\\Software\\...\\Run
```

### Step 2: Build queries
Translate hypothesis into platform-specific queries.

```bash
# Splunk
event.code=13 registry.path:*CurrentVersion\\Run* | stats count by host, user

# Sentinel
DeviceRegistryEvents | where RegistryValueData has "Run" | project Timestamp,DeviceName,RegistryKey
```

### Step 3: Execute and collect
Run queries, collect results, and document.

```bash
index=* event.code=13 registry.path:*Run* | stats count by host | sort -count
```

### Step 4: Triage hits
Rank by confidence and asset criticality.

### Step 5: Document coverage and gaps
Record queries, hit counts, FPs, and what was NOT searched.
Platform Commands

```spl
index=* earliest=-24h
  (EventCode=4688 OR EventCode=4104)
  (CommandLine="*powershell*encoded*" OR CommandLine="*frombase64*")
| stats count by host, user, CommandLine
| where count > 5
| sort -count
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Hunting without a falsifiable hypothesis.
- Querying only one telemetry source.
- Ignoring retention limits.
- Reporting hits without triage.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
