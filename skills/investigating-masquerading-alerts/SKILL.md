---
name: investigating-masquerading-alerts
description: >-
  Handles masquerading alerts based on the MITRE T1036 technique. An attacker might leverage Microsoft Windows well-known image names to run malicious processes without being caught. Attacker's Goals: An attacker is attempting to masquerade as standard. Focuses on T1036 name, path, and signature mismatches. Use when an alert names masquerading alerts and the scope is unknown, or when a timeline is needed for masquerading alerts. Keywords: investigating, masquerading, alerts, investigation, triage, endpoint security. Do not use for investigating identity analytics alerts - use `investigating-identity-analytics-alerts`.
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

# Investigating Masquerading Alerts

## When to Use

- An alert names masquerading alerts and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating identity analytics alerts - use `investigating-identity-analytics-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Windows events.

### Step 1: Detect name mismatch
Find name vs path.

```powershell
Get-CimInstance Win32_Process | Where-Object { $_.Name -notmatch '\.exe$' -or $_.ExecutablePath -notmatch "\\$($_.Name)" } | Select ProcessId, Name, ExecutablePath
```

### Step 2: Check signatures
Verify signature.

```powershell
Get-AuthenticodeSignature -FilePath $path | Select Status, SignerCertificate
```

### Step 3: Check parent
Find launcher.

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4688} -MaxEvents 100 | Where-Object { $_.Properties[5].Value -match "suspicious" }
```
Platform Commands

```powershell
# Detect process masquerading (name vs path mismatch)
Get-CimInstance Win32_Process |
  Where-Object { $_.Name -notmatch '\.exe$' -or $_.ExecutablePath -notmatch "\$($_.Name)" } |
  Select ProcessId, Name, ExecutablePath |
  Format-Table -AutoSize
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Only checking name mismatch.
- Not checking parent process.
- Ignoring LOLBINS.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
