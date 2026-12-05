---
name: hunting-indicators-with-rapid7-insightidr
description: >-
  Facilitates threat hunting and detection of IOCs within Rapid7 InsightIDR SIEM logs utilizing four . The query Rapid7 InsightIDR SIEM for different indicators including files, traffic, HTTP requests, and execution flows indicators. Note that multiple. Uses InsightIDR LEQL queries. Use when activity related to indicators through Rapid7 InsightIDR is suspected elsewhere in the estate, or when a hunt needs queries for indicators through Rapid7 InsightIDR. Keywords: hunting, indicators, with, rapid7, insightidr, detection, endpoint security. Do not use for hunting indicators with fireeye hx - use `hunting-indicators-with-fireeye-hx`.
domain: cybersecurity
subdomain: endpoint-security
tags:
- endpoint-security
- edr
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
- PR.AC-05
- DE.CM-01
mitre_attack:
- T1059
- T1021
- T1562
---

# Hunting Indicators with Rapid7 Insightidr

## When to Use

- A threat report or incident suggests indicators through Rapid7 InsightIDR may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for hunting indicators with fireeye hx - use `hunting-indicators-with-fireeye-hx`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Rapid7 InsightIDR.

### Step 1: Build LEQL query
Search for indicators across log sources.

```bash
curl -sS "https://<insightidr>/api/v1/log_events/search" \
  -H "x-api-key: $R7_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"SELECT * FROM log_events WHERE message LIKE '%203.0.113.10%'","start":"now-7d","end":"now"}'
```

### Step 2: Review matched events
Rank by severity and asset criticality.

```bash
| stats count by r7_message, r7_device_name | sort -count
```

### Step 3: Pivot on confirmed hits
For each hit, search for related activity on the same host.

### Step 4: Document coverage
Record queries, hit counts, and gaps.
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```spl
index=windows EventCode=4625
| stats count by src_ip, user
| where count > 10
```

```kql
SecurityEvent
| where EventID == 4625
| summarize FailedLogons = count() by IpAddress, Account
| where FailedLogons > 10
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Querying only one log source.
- Not checking retention limits.
- Reporting raw alerts without triage.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
