---
name: hunting-threat-indicators-across-siem
description: >-
  Enables threat hunting for IOCs in your enterprise. It currently supports the following integrations. Covers Splunk, Sentinel, and QRadar. Use when activity related to threat indicators across SIEM data is suspected elsewhere in the estate, or when a hunt needs queries for threat indicators across SIEM data. Keywords: hunting, threat, indicators, across, siem, detection, threat hunting. Do not use for hunting phishing indicators - use `hunting-phishing-indicators`.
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

# Hunting Threat Indicators Across Siem

## When to Use

- A threat report or incident suggests threat indicators across SIEM data may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for hunting phishing indicators - use `hunting-phishing-indicators`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Splunk / Sentinel / QRadar.

### Step 1: State hypothesis
Falsifiable expectation.

### Step 2: Build query
Platform-specific.

```bash
index=* ("203.0.113.10") earliest=-30d | stats count by host | sort -count
```

### Step 3: Run and triage
Execute, dedup, rank.

### Step 4: Pivot on hits
Entity, technique, infrastructure.

### Step 5: Document coverage
Queries, counts, FPs, gaps.
Platform Commands

```spl
index=* ("203.0.113.10" OR "evil.example" OR "<sha256>")
| stats count by index, sourcetype, host
| sort -count
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- No hypothesis.
- One source only.
- Retention limits.
- Raw alerts are not findings.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
- `references/integration-catalog-soc-operations.md` - integration and automation catalog for this domain
- `references/integration-catalog-threat-hunting.md` - integration and automation catalog for this domain
