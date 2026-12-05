---
name: hunting-nobelium-spearphishing
description: >-
  On May 27, 2021, Microsoft reported a wide scale spear phishing campaign attributed to APT29, the same threat actor responsible for the SolarWinds campaign named SolarStorm. This attack had a wide range of targets for an APT spear phishing campaign with. Uses the NOBELIUM campaign indicators. Use when activity related to NOBELIUM spearphishing is suspected elsewhere in the estate, or when a hunt needs queries for NOBELIUM spearphishing. Keywords: hunting, nobelium, spearphishing, detection, phishing defense. Do not use for hunting cloud persistence - use `hunting-cloud-persistence`.
domain: cybersecurity
subdomain: phishing-defense
tags:
- phishing-defense
- email-security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.AE-02
- RS.AN-03
- PR.AT-01
mitre_attack:
- T1566.001
- T1566.002
- T1204.002
---

# Hunting NOBELIUM Spearphishing

## When to Use

- A threat report or incident suggests NOBELIUM spearphishing may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for hunting cloud persistence - use `hunting-cloud-persistence`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Email and endpoint.

### Step 1: Load NOBELIUM indicators
Get known C2 IPs and TTPs.

```bash
curl -sS "https://raw.githubusercontent.com/microsoft/mstic/master/indicators/nobelium.csv"
```

### Step 2: Search for C2 traffic
Look for connections to known infrastructure.

```bash
index=* (dest_ip="13.64.190.132" OR dest_ip="18.220.85.42") | stats count by host, dest_ip
```

### Step 3: Search for spearphishing
Look for emails with known lures.

```bash
index=email (subject="*invoice*" OR subject="*password*") sender="*solarwinds*" | stats count by sender, subject
```

### Step 4: Check for lateral movement
Look for subsequent activity from infected hosts.

```bash
index=* (host="infected-host") earliest=-24h | stats count by action, destination
```
Platform Commands

```kql
// Hunt for NOBELIUM spearphishing indicators
EmailEvents
| where Timestamp > ago(30d)
| where SenderFromAddress has_any ("solarwinds","microsoft.com") or
        Subject has_any ("invoice","password","update")
| project Timestamp, SenderFromAddress, Subject, RecipientEmailAddress
| join kind=inner (DeviceNetworkEvents | where RemoteIP in ("13.64.190.132","18.220.85.42")) on RemoteIP
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Only checking current indicators.
- Not checking for living-off-the-land techniques.
- Ignoring encrypted C2 traffic.
- Not correlating with patch status.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
