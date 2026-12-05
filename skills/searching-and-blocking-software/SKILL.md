---
name: searching-and-blocking-software
description: >-
  Search a file or process activity of a software by a given image file name. The analyst can then choose the files to block. The following integrations are supported. Finds the software by image name and blocks it. Use when activity related to and blocking software is suspected elsewhere in the estate, or when a hunt needs queries for and blocking software. Keywords: searching, and, blocking, software, hunting, detection, endpoint security. Do not use for blocking compromised accounts - use `blocking-compromised-accounts`.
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

# Searching and Blocking Software

## When to Use

- A threat report or incident suggests and blocking software may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for blocking compromised accounts - use `blocking-compromised-accounts`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to EDR and application control.

### Step 1: Search for the software
Find endpoints running the target software.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=hostname:'WEB-01'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 2: Verify it is malicious
Confirm the software is actually malicious before blocking.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>" -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```

### Step 3: Block the software
Add to application control blocklist.

```powershell
New-CIPolicyRule -DriverFilePath "C:\\path\\to\\software.exe" -Level FileName
```

### Step 4: Verify block
Test on a canary endpoint.

```bash
curl "https://api.crowdstrike.com/policy/queries/rules/v1?filter=name:'INC-1234'" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0].enabled'
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```powershell
# Windows Defender Application Control: block by image name
New-CIPolicyRule -DriverFilePath "C:\Windows\System32\cmd.exe" -Level FileName
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Blocking without confirming malicious.
- Blocking legitimate software - breaks operations.
- No canary test before fleet deployment.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
