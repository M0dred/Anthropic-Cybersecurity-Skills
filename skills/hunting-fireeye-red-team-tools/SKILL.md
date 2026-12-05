---
name: hunting-fireeye-red-team-tools
description: >-
  Collect indicators to aid in your threat hunting process. Hunt for the indicators. Uses the published FireEye red-team tool indicators. Use when activity related to FireEye red-team tooling is suspected elsewhere in the estate, or when a hunt needs queries for FireEye red-team tooling. Keywords: hunting, fireeye, red, team, tools, detection, threat hunting. Do not use for hunting indicators with fireeye hx - use `hunting-indicators-with-fireeye-hx`.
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

# Hunting FireEye Red Team Tools

## When to Use

- A threat report or incident suggests FireEye red-team tooling may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for hunting indicators with fireeye hx - use `hunting-indicators-with-fireeye-hx`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to FireEye Red Team.

### Step 1: Load published indicators
Get FireEye red-team tool hashes and C2 indicators.

```bash
curl -sS "https://raw.githubusercontent.com/fireeye/red_team_tool_countermeasures/master/indicators.json" \
  | jq '.indicators[] | {type, value}'
```

### Step 2: Search endpoints
Look for tool artifacts on managed endpoints.

```bash
curl -X POST "https://<hx>/hx/api/v3/searches" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"type":"ioc","ioc_type":"sha256","ioc_value":"<hash>","limit":50}'
```

### Step 3: Check for C2 traffic
Look for known C2 infrastructure in network logs.

```bash
index=* (dest_ip="203.0.113.10" OR dest_ip="198.51.100.7") | stats count by host, user | sort -count
```

### Step 4: Contain if found
Isolate endpoints with tool artifacts.
Platform Commands

```bash
# Search for FireEye red-team tool indicators
curl -X POST "https://<hx>/hx/api/v3/searches" \
  -H "Authorization: Bearer $HX_TOKEN" -H "Content-Type: application/json" \
  -d '{"type":"ioc","ioc_type":"sha256","ioc_value":"<hash>","limit":50}'
# Check for tool artifacts on disk
Get-ChildItem -Path C:\ -Recurse -Include *.exe,*.dll,*.ps1 -ErrorAction SilentlyContinue |
  Where-Object {$_.Name -match 'redteam|cobalt|havoc|sliver'}
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Not loading the latest indicators - tools change.
- Only checking endpoints - C2 traffic may be on the network.
- Not checking for living-off-the-land techniques used alongside tools.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
